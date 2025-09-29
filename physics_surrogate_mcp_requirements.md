# Physics Surrogate MCP - Requirements

## **Overview**
Build an MCP server that demonstrates AI-powered physics simulation vs traditional CFD, showcasing the core AI Platform value proposition of 1000x speed improvement.

## **Technical Requirements**

### **Core Functionality**
- Simple neural network that predicts airflow around basic 2D shapes
- Comparison with "simulated" traditional CFD timing
- Training on parametric shape data (circles, rectangles, triangles)

### **Input Parameters**
- Shape type: circle, rectangle, triangle
- Width: 0.1 to 2.0 meters
- Height: 0.1 to 2.0 meters (rectangle/triangle only)
- Angle: 0 to 45 degrees
- Flow velocity: 10 to 100 m/s

### **Output Predictions**
- Drag coefficient (dimensionless)
- Lift coefficient (dimensionless) 
- Compute time (milliseconds)
- Accuracy estimate (percentage)

## **MCP Tools to Implement**

### **predict_airflow**
```python
async def predict_airflow(shape: str, width: float, height: float, angle: float, velocity: float) -> dict
```
- Run ML prediction in <50ms
- Return drag/lift coefficients and timing

### **simulate_traditional_cfd**
```python
async def simulate_traditional_cfd(shape: str, width: float, height: float, angle: float, velocity: float) -> dict
```
- Simulate traditional CFD timing (5-60 minutes)
- Return same coefficients but with realistic CFD timing
- Add random variation to simulate real CFD

### **compare_approaches**
```python
async def compare_approaches(shape: str, width: float, height: float, angle: float, velocity: float) -> dict
```
- Run both predictions
- Calculate speed improvement ratio
- Show accuracy difference

## **Data Requirements**

### **Training Data**
- Generate 1000 synthetic data points covering parameter ranges
- Use simple analytical approximations for airflow coefficients
- Add realistic noise to simulate real-world data

### **Model Architecture**
- Simple feedforward neural network (3 layers, 64 neurons each)
- Input: [shape_encoded, width, height, angle, velocity]
- Output: [drag_coefficient, lift_coefficient]
- Use PyTorch or TensorFlow

## **Dependencies**
```
numpy>=1.21.0
torch>=1.9.0
mcp-python>=1.0.0
```

## **Success Criteria**
- Predictions complete in <100ms
- Speed improvement ratios of 1000x+ vs simulated CFD
- Coefficients within reasonable engineering ranges (drag: 0.1-2.0, lift: -1.0 to 1.0)
- MCP tools respond correctly to all parameter combinations