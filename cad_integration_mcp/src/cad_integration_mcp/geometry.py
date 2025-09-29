"""Geometry processing and parameter extraction."""

import math
import uuid
from typing import Dict, Any, Tuple
import numpy as np


class GeometryProcessor:
    """Process and extract parameters from geometric shapes."""
    
    def __init__(self):
        self.geometries: Dict[str, Dict[str, Any]] = {}
    
    def process_geometry(self, geometry_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process geometry definition and extract parameters.
        
        Args:
            geometry_data: Dictionary containing:
                - type: "circle", "rectangle", "triangle", or "airfoil"
                - parameters: shape-specific parameters
                
        Returns:
            Processed geometry with metadata and unique ID
        """
        geometry_type = geometry_data.get("type", "").lower()
        parameters = geometry_data.get("parameters", {})
        
        if geometry_type not in ["circle", "rectangle", "triangle", "airfoil"]:
            raise ValueError(f"Unsupported geometry type: {geometry_type}")
        
        # Generate unique ID
        geometry_id = str(uuid.uuid4())[:8]
        
        # Extract dimensions
        dimensions = self._extract_dimensions(geometry_type, parameters)
        
        # Calculate geometric properties
        surface_area = self._calculate_surface_area(geometry_type, dimensions)
        perimeter = self._calculate_perimeter(geometry_type, dimensions)
        centroid = self._calculate_centroid(geometry_type, dimensions)
        
        # Generate mesh statistics
        mesh_stats = self._generate_mesh_stats(geometry_type, dimensions)
        
        # Create processed geometry
        processed_geometry = {
            "id": geometry_id,
            "type": geometry_type,
            "parameters": parameters,
            "dimensions": dimensions,
            "properties": {
                "surface_area": surface_area,
                "perimeter": perimeter,
                "centroid": centroid
            },
            "mesh": mesh_stats
        }
        
        # Store geometry
        self.geometries[geometry_id] = processed_geometry
        
        return processed_geometry
    
    def get_geometry(self, geometry_id: str) -> Dict[str, Any]:
        """Retrieve a processed geometry by ID."""
        if geometry_id not in self.geometries:
            raise ValueError(f"Geometry ID not found: {geometry_id}")
        return self.geometries[geometry_id]
    
    def _extract_dimensions(self, geometry_type: str, parameters: Dict[str, Any]) -> Dict[str, float]:
        """Extract standardized dimensions from parameters."""
        if geometry_type == "circle":
            # Circle: diameter or radius
            diameter = parameters.get("diameter", parameters.get("width", 1.0))
            radius = diameter / 2.0
            return {
                "diameter": diameter,
                "radius": radius,
                "width": diameter,
                "height": diameter
            }
        
        elif geometry_type == "rectangle":
            width = parameters.get("width", 1.0)
            height = parameters.get("height", 1.0)
            return {
                "width": width,
                "height": height
            }
        
        elif geometry_type == "triangle":
            width = parameters.get("width", parameters.get("base", 1.0))
            height = parameters.get("height", 1.0)
            return {
                "width": width,
                "height": height,
                "base": width
            }
        
        elif geometry_type == "airfoil":
            chord = parameters.get("chord", parameters.get("width", 1.0))
            thickness = parameters.get("thickness", chord * 0.12)  # 12% default
            return {
                "chord": chord,
                "thickness": thickness,
                "width": chord,
                "height": thickness
            }
        
        return {}
    
    def _calculate_surface_area(self, geometry_type: str, dimensions: Dict[str, float]) -> float:
        """Calculate surface area (for 2D, this is the planar area)."""
        if geometry_type == "circle":
            radius = dimensions["radius"]
            return math.pi * radius ** 2
        
        elif geometry_type == "rectangle":
            return dimensions["width"] * dimensions["height"]
        
        elif geometry_type == "triangle":
            return 0.5 * dimensions["width"] * dimensions["height"]
        
        elif geometry_type == "airfoil":
            # Approximate airfoil area as ellipse
            chord = dimensions["chord"]
            thickness = dimensions["thickness"]
            return math.pi * chord * thickness / 4.0
        
        return 0.0
    
    def _calculate_perimeter(self, geometry_type: str, dimensions: Dict[str, float]) -> float:
        """Calculate perimeter."""
        if geometry_type == "circle":
            return 2.0 * math.pi * dimensions["radius"]
        
        elif geometry_type == "rectangle":
            return 2.0 * (dimensions["width"] + dimensions["height"])
        
        elif geometry_type == "triangle":
            # Isosceles triangle approximation
            width = dimensions["width"]
            height = dimensions["height"]
            side = math.sqrt((width/2)**2 + height**2)
            return width + 2.0 * side
        
        elif geometry_type == "airfoil":
            # Approximate perimeter
            chord = dimensions["chord"]
            thickness = dimensions["thickness"]
            # Ramanujan's approximation for ellipse perimeter
            a = chord / 2.0
            b = thickness / 2.0
            h = ((a - b) ** 2) / ((a + b) ** 2)
            return math.pi * (a + b) * (1 + 3*h / (10 + math.sqrt(4 - 3*h)))
        
        return 0.0
    
    def _calculate_centroid(self, geometry_type: str, dimensions: Dict[str, float]) -> Tuple[float, float]:
        """Calculate centroid position (assuming origin at leading edge)."""
        if geometry_type == "circle":
            radius = dimensions["radius"]
            return (radius, radius)
        
        elif geometry_type == "rectangle":
            return (dimensions["width"] / 2.0, dimensions["height"] / 2.0)
        
        elif geometry_type == "triangle":
            # Centroid at 1/3 height from base
            return (dimensions["width"] / 2.0, dimensions["height"] / 3.0)
        
        elif geometry_type == "airfoil":
            # Approximate centroid at 40% chord
            return (dimensions["chord"] * 0.4, dimensions["thickness"] / 2.0)
        
        return (0.0, 0.0)
    
    def _generate_mesh_stats(self, geometry_type: str, dimensions: Dict[str, float]) -> Dict[str, Any]:
        """
        Generate mesh statistics.
        
        In a real system, this would be actual mesh generation.
        Here we simulate based on geometry complexity.
        """
        # Base mesh density
        area = self._calculate_surface_area(geometry_type, dimensions)
        perimeter = self._calculate_perimeter(geometry_type, dimensions)
        
        # Complexity factors
        complexity = {
            "circle": 1.0,
            "rectangle": 0.8,
            "triangle": 0.9,
            "airfoil": 1.5  # Airfoils need finer mesh
        }
        
        factor = complexity.get(geometry_type, 1.0)
        
        # Estimate vertices and elements
        # Using typical FEM mesh density: ~100 nodes per unit area
        vertices = int(area * 100 * factor) + int(perimeter * 20)
        elements = int(vertices * 1.8)  # Typical element to vertex ratio
        
        # Mesh quality metrics
        min_angle = 30.0 if geometry_type != "triangle" else 25.0
        max_angle = 120.0
        aspect_ratio = 1.2 + (factor - 1.0) * 0.5
        
        return {
            "vertices": max(50, vertices),  # Minimum 50 vertices
            "elements": max(80, elements),   # Minimum 80 elements
            "quality": {
                "min_angle_degrees": min_angle,
                "max_angle_degrees": max_angle,
                "aspect_ratio": aspect_ratio
            },
            "type": "triangular"
        }


if __name__ == "__main__":
    # Test geometry processing
    processor = GeometryProcessor()
    
    # Test circle
    circle = processor.process_geometry({
        "type": "circle",
        "parameters": {"diameter": 1.0}
    })
    print(f"Circle: {circle['id']}")
    print(f"  Area: {circle['properties']['surface_area']:.4f} m²")
    print(f"  Perimeter: {circle['properties']['perimeter']:.4f} m")
    print(f"  Mesh: {circle['mesh']['vertices']} vertices, {circle['mesh']['elements']} elements")
    
    # Test rectangle
    rectangle = processor.process_geometry({
        "type": "rectangle",
        "parameters": {"width": 2.0, "height": 1.0}
    })
    print(f"\nRectangle: {rectangle['id']}")
    print(f"  Area: {rectangle['properties']['surface_area']:.4f} m²")
    print(f"  Perimeter: {rectangle['properties']['perimeter']:.4f} m")
    
    # Test airfoil
    airfoil = processor.process_geometry({
        "type": "airfoil",
        "parameters": {"chord": 1.5, "thickness": 0.18}
    })
    print(f"\nAirfoil: {airfoil['id']}")
    print(f"  Area: {airfoil['properties']['surface_area']:.4f} m²")
    print(f"  Mesh: {airfoil['mesh']['vertices']} vertices (higher density for complex shape)")
