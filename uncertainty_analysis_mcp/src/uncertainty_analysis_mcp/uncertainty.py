"""Uncertainty quantification methods."""

import math
from typing import Dict, Any, List, Tuple
import numpy as np
from scipy import stats


class UncertaintyQuantifier:
    """Calculate confidence intervals and uncertainty metrics."""
    
    # Industry-specific uncertainty thresholds
    UNCERTAINTY_THRESHOLDS = {
        "aerospace": 0.05,    # 5% max - critical safety
        "automotive": 0.10,   # 10% - high reliability
        "general": 0.15,      # 15% - prototyping/design
        "research": 0.20      # 20% - exploratory
    }
    
    def __init__(self, n_ensemble: int = 10):
        """
        Initialize uncertainty quantifier.
        
        Args:
            n_ensemble: Number of ensemble predictions for uncertainty estimation
        """
        self.n_ensemble = n_ensemble
        self.random_state = np.random.RandomState(42)
    
    def calculate_confidence(
        self,
        prediction: float,
        geometry_params: Dict[str, Any],
        confidence_level: float = 0.95
    ) -> Dict[str, Any]:
        """
        Calculate confidence intervals for a prediction.
        
        Args:
            prediction: Base prediction value
            geometry_params: Geometry parameters for sensitivity analysis
            confidence_level: Desired confidence level (0.95 or 0.99)
            
        Returns:
            Dictionary with confidence bounds and uncertainty breakdown
        """
        # Calculate different uncertainty sources
        model_uncertainty = self._estimate_model_uncertainty(prediction, geometry_params)
        data_uncertainty = self._estimate_data_uncertainty(prediction)
        geometry_uncertainty = self._estimate_geometry_uncertainty(prediction, geometry_params)
        physics_uncertainty = self._estimate_physics_uncertainty(prediction, geometry_params)
        
        # Total uncertainty (assuming independence for simplicity)
        total_uncertainty = math.sqrt(
            model_uncertainty**2 +
            data_uncertainty**2 +
            geometry_uncertainty**2 +
            physics_uncertainty**2
        )
        
        # Calculate confidence interval
        z_score = stats.norm.ppf((1 + confidence_level) / 2)
        margin = z_score * total_uncertainty
        
        lower_bound = prediction - margin
        upper_bound = prediction + margin
        
        # Uncertainty breakdown (percentage contribution)
        total_variance = (
            model_uncertainty**2 +
            data_uncertainty**2 +
            geometry_uncertainty**2 +
            physics_uncertainty**2
        )
        
        uncertainty_breakdown = {
            "model_uncertainty_pct": (model_uncertainty**2 / total_variance * 100) if total_variance > 0 else 0,
            "data_uncertainty_pct": (data_uncertainty**2 / total_variance * 100) if total_variance > 0 else 0,
            "geometry_uncertainty_pct": (geometry_uncertainty**2 / total_variance * 100) if total_variance > 0 else 0,
            "physics_uncertainty_pct": (physics_uncertainty**2 / total_variance * 100) if total_variance > 0 else 0
        }
        
        return {
            "prediction": prediction,
            "confidence_level": confidence_level,
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
            "margin": margin,
            "total_uncertainty": total_uncertainty,
            "relative_uncertainty_pct": (total_uncertainty / abs(prediction) * 100) if prediction != 0 else 0,
            "uncertainty_breakdown": uncertainty_breakdown,
            "sources": {
                "model": model_uncertainty,
                "data": data_uncertainty,
                "geometry": geometry_uncertainty,
                "physics": physics_uncertainty
            }
        }
    
    def _estimate_model_uncertainty(
        self,
        prediction: float,
        geometry_params: Dict[str, Any]
    ) -> float:
        """
        Estimate epistemic uncertainty from lack of training data.
        
        Higher uncertainty for:
        - Extreme parameter values
        - Unusual geometry combinations
        - Regions with sparse training data
        """
        shape = geometry_params.get("shape", "circle")
        width = geometry_params.get("width", 1.0)
        height = geometry_params.get("height", 1.0)
        angle = geometry_params.get("angle", 0.0)
        
        # Base model uncertainty (ML model has inherent uncertainty)
        base_uncertainty = abs(prediction) * 0.03  # 3% base
        
        # Increase for extreme angles
        angle_factor = 1.0 + (angle / 45.0) * 0.5  # Up to 50% more at 45°
        
        # Increase for extreme sizes
        size_factor = 1.0
        if width > 1.5 or height > 1.5:
            size_factor = 1.3  # 30% more for large geometries
        elif width < 0.3 or height < 0.3:
            size_factor = 1.4  # 40% more for small geometries
        
        # Airfoils have higher model uncertainty (more complex)
        shape_factor = 1.5 if shape == "airfoil" else 1.0
        
        return base_uncertainty * angle_factor * size_factor * shape_factor
    
    def _estimate_data_uncertainty(self, prediction: float) -> float:
        """
        Estimate aleatoric uncertainty from inherent noise.
        
        This represents measurement noise and physical variability
        that cannot be reduced with more training data.
        """
        # Assume ~2% inherent uncertainty in physics measurements
        return abs(prediction) * 0.02
    
    def _estimate_geometry_uncertainty(
        self,
        prediction: float,
        geometry_params: Dict[str, Any]
    ) -> float:
        """
        Estimate uncertainty from geometry parameter sensitivity.
        
        Higher uncertainty when prediction is sensitive to small
        parameter changes.
        """
        angle = geometry_params.get("angle", 0.0)
        
        # Predictions are more sensitive to angle changes at high angles
        # (nonlinear aerodynamics)
        sensitivity_factor = 1.0 + (angle / 45.0) ** 2 * 0.5
        
        # Base geometry uncertainty
        base_uncertainty = abs(prediction) * 0.025  # 2.5% base
        
        return base_uncertainty * sensitivity_factor
    
    def _estimate_physics_uncertainty(
        self,
        prediction: float,
        geometry_params: Dict[str, Any]
    ) -> float:
        """
        Estimate uncertainty from physics model assumptions.
        
        The surrogate model makes simplifying assumptions
        (2D flow, inviscid approximations, etc.)
        """
        velocity = geometry_params.get("velocity", 50.0)
        
        # Higher uncertainty at extreme velocities
        # (Reynolds number effects, compressibility)
        velocity_factor = 1.0
        if velocity > 80:
            velocity_factor = 1.3  # 30% more uncertainty
        elif velocity < 20:
            velocity_factor = 1.2  # 20% more uncertainty
        
        # Base physics uncertainty
        base_uncertainty = abs(prediction) * 0.015  # 1.5% base
        
        return base_uncertainty * velocity_factor
    
    def generate_uncertainty_heatmap(
        self,
        baseline_params: Dict[str, Any],
        parameter_ranges: Dict[str, Tuple[float, float]],
        n_points: int = 20
    ) -> Dict[str, Any]:
        """
        Generate uncertainty map across parameter space.
        
        Args:
            baseline_params: Baseline geometry and flow parameters
            parameter_ranges: Ranges for parameters to sweep
            n_points: Number of points to sample in each dimension
            
        Returns:
            Dictionary with uncertainty map data
        """
        # For simplicity, sweep two key parameters: angle and velocity
        angle_range = parameter_ranges.get("angle", (0, 45))
        velocity_range = parameter_ranges.get("velocity", (10, 100))
        
        angles = np.linspace(angle_range[0], angle_range[1], n_points)
        velocities = np.linspace(velocity_range[0], velocity_range[1], n_points)
        
        # Create meshgrid
        angle_grid, velocity_grid = np.meshgrid(angles, velocities)
        
        # Calculate uncertainty at each point
        uncertainty_grid = np.zeros_like(angle_grid)
        
        for i in range(n_points):
            for j in range(n_points):
                test_params = baseline_params.copy()
                test_params["angle"] = angle_grid[i, j]
                test_params["velocity"] = velocity_grid[i, j]
                
                # Simple prediction for uncertainty calculation
                # In production, would call actual physics model
                test_prediction = self._simple_prediction(test_params)
                
                confidence = self.calculate_confidence(
                    test_prediction,
                    test_params,
                    confidence_level=0.95
                )
                
                uncertainty_grid[i, j] = confidence["relative_uncertainty_pct"]
        
        # Find high uncertainty regions
        high_uncertainty_threshold = 10.0  # 10%
        high_uncertainty_mask = uncertainty_grid > high_uncertainty_threshold
        
        high_uncertainty_regions = []
        for i in range(n_points):
            for j in range(n_points):
                if high_uncertainty_mask[i, j]:
                    high_uncertainty_regions.append({
                        "angle": float(angle_grid[i, j]),
                        "velocity": float(velocity_grid[i, j]),
                        "uncertainty_pct": float(uncertainty_grid[i, j])
                    })
        
        return {
            "angle_range": angle_range,
            "velocity_range": velocity_range,
            "n_points": n_points,
            "mean_uncertainty_pct": float(np.mean(uncertainty_grid)),
            "max_uncertainty_pct": float(np.max(uncertainty_grid)),
            "min_uncertainty_pct": float(np.min(uncertainty_grid)),
            "high_uncertainty_regions": high_uncertainty_regions[:10],  # Top 10
            "uncertainty_statistics": {
                "median": float(np.median(uncertainty_grid)),
                "std": float(np.std(uncertainty_grid)),
                "q25": float(np.percentile(uncertainty_grid, 25)),
                "q75": float(np.percentile(uncertainty_grid, 75))
            }
        }
    
    def _simple_prediction(self, params: Dict[str, Any]) -> float:
        """Simple physics prediction for demonstration."""
        shape = params.get("shape", "circle")
        angle = params.get("angle", 0.0)
        velocity = params.get("velocity", 50.0)
        
        angle_rad = math.radians(angle)
        
        # Simple drag approximation
        if shape == "circle":
            drag = 1.17 * (1.0 + 0.05 * math.sin(angle_rad))
        elif shape == "rectangle":
            drag = 1.4 * (1.0 + 0.3 * abs(math.sin(angle_rad)))
        elif shape == "triangle":
            drag = 0.9 * (1.0 + 0.8 * math.sin(2 * angle_rad))
        elif shape == "airfoil":
            drag = 0.02 + 0.01 * (angle / 10) ** 2
        else:
            drag = 1.0
        
        return drag
    
    def suggest_simulations(
        self,
        uncertainty_analysis: Dict[str, Any],
        threshold: float,
        industry: str = "general"
    ) -> List[Dict[str, Any]]:
        """
        Suggest simulations to reduce uncertainty.
        
        Args:
            uncertainty_analysis: Results from uncertainty_heatmap
            threshold: Custom uncertainty threshold (overrides industry default)
            industry: Industry type for default threshold
            
        Returns:
            Prioritized list of recommended simulations
        """
        # Use custom threshold or industry default
        if threshold is None:
            threshold = self.UNCERTAINTY_THRESHOLDS.get(industry, 0.15) * 100  # Convert to %
        
        suggestions = []
        
        # Get high uncertainty regions
        high_uncertainty_regions = uncertainty_analysis.get("high_uncertainty_regions", [])
        
        for region in high_uncertainty_regions:
            uncertainty = region["uncertainty_pct"]
            
            if uncertainty > threshold:
                priority = self._calculate_priority(uncertainty, threshold)
                
                suggestions.append({
                    "priority": priority,
                    "parameters": {
                        "angle": region["angle"],
                        "velocity": region["velocity"]
                    },
                    "current_uncertainty_pct": uncertainty,
                    "target_uncertainty_pct": threshold,
                    "uncertainty_reduction_needed": uncertainty - threshold,
                    "rationale": self._generate_rationale(region, threshold),
                    "estimated_simulations_needed": self._estimate_simulations_needed(
                        uncertainty, threshold
                    )
                })
        
        # Sort by priority (highest first)
        suggestions.sort(key=lambda x: x["priority"], reverse=True)
        
        return suggestions
    
    def _calculate_priority(self, uncertainty: float, threshold: float) -> float:
        """Calculate priority score for simulation recommendation."""
        # Priority increases with how much uncertainty exceeds threshold
        excess_uncertainty = uncertainty - threshold
        priority = min(excess_uncertainty / threshold * 100, 100)  # Cap at 100
        return round(priority, 2)
    
    def _generate_rationale(self, region: Dict[str, Any], threshold: float) -> str:
        """Generate human-readable rationale for simulation."""
        uncertainty = region["uncertainty_pct"]
        angle = region["angle"]
        velocity = region["velocity"]
        
        rationale = (
            f"High uncertainty ({uncertainty:.1f}%) detected at angle={angle:.1f}° "
            f"and velocity={velocity:.1f} m/s. "
        )
        
        if angle > 30:
            rationale += "High angle of attack increases prediction uncertainty. "
        if velocity > 80 or velocity < 20:
            rationale += "Extreme velocity outside typical training range. "
        
        rationale += f"Additional simulations needed to reduce below {threshold:.1f}% threshold."
        
        return rationale
    
    def _estimate_simulations_needed(
        self,
        current_uncertainty: float,
        target_uncertainty: float
    ) -> int:
        """
        Estimate number of additional simulations needed.
        
        Uncertainty typically reduces as 1/sqrt(N) with more data.
        """
        if current_uncertainty <= target_uncertainty:
            return 0
        
        # Simplified model: uncertainty ~ 1/sqrt(N)
        # N_new = N_current * (U_current / U_target)^2
        ratio = current_uncertainty / target_uncertainty
        simulations_needed = int(math.ceil(ratio ** 2))
        
        # Practical bounds
        return min(max(simulations_needed, 1), 20)
    
    def update_confidence(
        self,
        baseline_uncertainty: Dict[str, Any],
        n_new_simulations: int
    ) -> Dict[str, Any]:
        """
        Simulate how additional data reduces uncertainty.
        
        Args:
            baseline_uncertainty: Current uncertainty analysis
            n_new_simulations: Number of new simulations to add
            
        Returns:
            Updated uncertainty with before/after comparison
        """
        # Get baseline metrics
        baseline_total = baseline_uncertainty["total_uncertainty"]
        baseline_relative = baseline_uncertainty["relative_uncertainty_pct"]
        
        # Model uncertainty reduction with more data
        # Assume uncertainty reduces as 1/sqrt(N)
        # With N_new additional points, uncertainty scales by sqrt(N_baseline / (N_baseline + N_new))
        
        # Assume we had equivalent of 100 training points baseline
        n_baseline = 100
        reduction_factor = math.sqrt(n_baseline / (n_baseline + n_new_simulations))
        
        # Model uncertainty reduces significantly
        model_uncertainty_old = baseline_uncertainty["sources"]["model"]
        model_uncertainty_new = model_uncertainty_old * reduction_factor
        
        # Other uncertainties stay roughly constant (irreducible)
        data_uncertainty = baseline_uncertainty["sources"]["data"]
        geometry_uncertainty = baseline_uncertainty["sources"]["geometry"]
        physics_uncertainty = baseline_uncertainty["sources"]["physics"]
        
        # New total uncertainty
        total_uncertainty_new = math.sqrt(
            model_uncertainty_new**2 +
            data_uncertainty**2 +
            geometry_uncertainty**2 +
            physics_uncertainty**2
        )
        
        prediction = baseline_uncertainty["prediction"]
        relative_uncertainty_new = (total_uncertainty_new / abs(prediction) * 100) if prediction != 0 else 0
        
        # Calculate improvements
        absolute_reduction = baseline_total - total_uncertainty_new
        relative_reduction = baseline_relative - relative_uncertainty_new
        improvement_pct = (absolute_reduction / baseline_total * 100) if baseline_total > 0 else 0
        
        return {
            "baseline": {
                "total_uncertainty": baseline_total,
                "relative_uncertainty_pct": baseline_relative,
                "model_uncertainty": model_uncertainty_old
            },
            "updated": {
                "total_uncertainty": total_uncertainty_new,
                "relative_uncertainty_pct": relative_uncertainty_new,
                "model_uncertainty": model_uncertainty_new
            },
            "improvement": {
                "absolute_reduction": absolute_reduction,
                "relative_reduction_pct": relative_reduction,
                "improvement_pct": improvement_pct,
                "simulations_added": n_new_simulations
            },
            "analysis": self._analyze_improvement(improvement_pct, relative_uncertainty_new)
        }
    
    def _analyze_improvement(
        self,
        improvement_pct: float,
        final_uncertainty: float
    ) -> str:
        """Generate analysis of uncertainty improvement."""
        analysis = []
        
        if improvement_pct > 50:
            analysis.append("Significant uncertainty reduction achieved.")
        elif improvement_pct > 25:
            analysis.append("Moderate uncertainty reduction achieved.")
        else:
            analysis.append("Modest uncertainty reduction. Consider more simulations.")
        
        if final_uncertainty < 5:
            analysis.append("Excellent confidence level - ready for production.")
        elif final_uncertainty < 10:
            analysis.append("Good confidence level - suitable for most applications.")
        elif final_uncertainty < 15:
            analysis.append("Acceptable confidence level - suitable for design exploration.")
        else:
            analysis.append("High uncertainty remains - additional validation recommended.")
        
        return " ".join(analysis)


if __name__ == "__main__":
    # Test uncertainty quantification
    uq = UncertaintyQuantifier()
    
    # Test confidence calculation
    prediction = 1.25
    params = {
        "shape": "circle",
        "width": 1.0,
        "height": 1.0,
        "angle": 15.0,
        "velocity": 50.0
    }
    
    confidence = uq.calculate_confidence(prediction, params, confidence_level=0.95)
    print(f"Prediction: {prediction:.4f}")
    print(f"95% Confidence Interval: [{confidence['lower_bound']:.4f}, {confidence['upper_bound']:.4f}]")
    print(f"Relative Uncertainty: {confidence['relative_uncertainty_pct']:.2f}%")
    print(f"\nUncertainty Breakdown:")
    for source, value in confidence['sources'].items():
        print(f"  {source}: {value:.4f}")
    
    print("\n" + "="*60)
    print("Testing uncertainty heatmap...")
    
    heatmap = uq.generate_uncertainty_heatmap(
        baseline_params=params,
        parameter_ranges={"angle": (0, 45), "velocity": (30, 90)},
        n_points=10
    )
    
    print(f"Mean Uncertainty: {heatmap['mean_uncertainty_pct']:.2f}%")
    print(f"Max Uncertainty: {heatmap['max_uncertainty_pct']:.2f}%")
    print(f"High Uncertainty Regions: {len(heatmap['high_uncertainty_regions'])}")
