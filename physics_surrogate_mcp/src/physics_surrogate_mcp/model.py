"""Neural network model for physics prediction."""

import torch
import torch.nn as nn
import numpy as np
from pathlib import Path
from typing import Tuple


class PhysicsSurrogateModel(nn.Module):
    """
    Simple feedforward neural network for predicting airflow coefficients.
    
    Architecture:
        - Input layer: 5 features (shape, width, height, angle, velocity)
        - Hidden layer 1: 64 neurons + ReLU
        - Hidden layer 2: 64 neurons + ReLU
        - Hidden layer 3: 64 neurons + ReLU
        - Output layer: 2 values (drag_coefficient, lift_coefficient)
    """
    
    def __init__(self):
        super(PhysicsSurrogateModel, self).__init__()
        
        self.network = nn.Sequential(
            # Input layer
            nn.Linear(5, 64),
            nn.ReLU(),
            nn.BatchNorm1d(64),
            
            # Hidden layer 1
            nn.Linear(64, 64),
            nn.ReLU(),
            nn.BatchNorm1d(64),
            
            # Hidden layer 2
            nn.Linear(64, 64),
            nn.ReLU(),
            nn.BatchNorm1d(64),
            
            # Output layer
            nn.Linear(64, 2)
        )
        
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Forward pass through the network."""
        return self.network(x)


def train_model(
    X_train: np.ndarray,
    y_train: np.ndarray,
    epochs: int = 100,
    batch_size: int = 32,
    learning_rate: float = 0.001
) -> PhysicsSurrogateModel:
    """
    Train the physics surrogate model.
    
    Args:
        X_train: Training input features
        y_train: Training target outputs
        epochs: Number of training epochs
        batch_size: Batch size for training
        learning_rate: Learning rate for optimizer
        
    Returns:
        Trained model
    """
    # Convert to PyTorch tensors
    X_tensor = torch.FloatTensor(X_train)
    y_tensor = torch.FloatTensor(y_train)
    
    # Create dataset and dataloader
    dataset = torch.utils.data.TensorDataset(X_tensor, y_tensor)
    dataloader = torch.utils.data.DataLoader(dataset, batch_size=batch_size, shuffle=True)
    
    # Initialize model, loss, and optimizer
    model = PhysicsSurrogateModel()
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
    
    # Training loop
    model.train()
    for epoch in range(epochs):
        total_loss = 0.0
        for batch_X, batch_y in dataloader:
            # Forward pass
            predictions = model(batch_X)
            loss = criterion(predictions, batch_y)
            
            # Backward pass
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
        
        # Print progress every 10 epochs
        if (epoch + 1) % 10 == 0:
            avg_loss = total_loss / len(dataloader)
            print(f"Epoch [{epoch + 1}/{epochs}], Loss: {avg_loss:.6f}")
    
    model.eval()
    return model


def save_model(model: PhysicsSurrogateModel, path: Path):
    """Save trained model to disk."""
    torch.save(model.state_dict(), path)
    print(f"Model saved to {path}")


def load_model(path: Path) -> PhysicsSurrogateModel:
    """Load trained model from disk."""
    model = PhysicsSurrogateModel()
    model.load_state_dict(torch.load(path, weights_only=True))
    model.eval()
    return model


def predict(
    model: PhysicsSurrogateModel,
    shape: str,
    width: float,
    height: float,
    angle: float,
    velocity: float
) -> Tuple[float, float]:
    """
    Make a prediction using the trained model.
    
    Args:
        model: Trained physics surrogate model
        shape: Shape type (circle, rectangle, triangle)
        width: Width in meters
        height: Height in meters
        angle: Angle in degrees
        velocity: Flow velocity in m/s
        
    Returns:
        Tuple of (drag_coefficient, lift_coefficient)
    """
    shape_encoding = {"circle": 0, "rectangle": 1, "triangle": 2}
    
    # Prepare input
    x = torch.FloatTensor([[
        shape_encoding.get(shape, 0),
        width,
        height,
        angle,
        velocity
    ]])
    
    # Make prediction
    with torch.no_grad():
        output = model(x)
    
    drag_coef = output[0, 0].item()
    lift_coef = output[0, 1].item()
    
    return drag_coef, lift_coef


if __name__ == "__main__":
    from .data_generator import generate_training_data
    
    print("Generating training data...")
    X, y = generate_training_data(1000)
    
    print("\nTraining model...")
    model = train_model(X, y, epochs=100)
    
    print("\nTesting prediction...")
    drag, lift = predict(model, "circle", 1.0, 1.0, 15.0, 50.0)
    print(f"Predicted drag coefficient: {drag:.4f}")
    print(f"Predicted lift coefficient: {lift:.4f}")
    
    # Save model
    model_path = Path(__file__).parent / "trained_model.pt"
    save_model(model, model_path)
