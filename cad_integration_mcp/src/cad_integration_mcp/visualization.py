"""ASCII visualization for geometry and analysis results."""

import math
from typing import Dict, Any, List, Tuple
import numpy as np


class ASCIIVisualizer:
    """Create ASCII art visualizations of geometry and results."""
    
    def __init__(self, width: int = 60, height: int = 20):
        self.width = width
        self.height = height
    
    def visualize_geometry(self, geometry: Dict[str, Any]) -> str:
        """Create ASCII visualization of geometry."""
        geometry_type = geometry["type"]
        dimensions = geometry["dimensions"]
        
        if geometry_type == "circle":
            return self._draw_circle(dimensions)
        elif geometry_type == "rectangle":
            return self._draw_rectangle(dimensions)
        elif geometry_type == "triangle":
            return self._draw_triangle(dimensions)
        elif geometry_type == "airfoil":
            return self._draw_airfoil(dimensions)
        else:
            return "Unsupported geometry type"
    
    def visualize_results(
        self,
        geometry: Dict[str, Any],
        analysis_results: Dict[str, Any]
    ) -> str:
        """Visualize analysis results on geometry."""
        drag = analysis_results["results"]["drag"]
        lift = analysis_results["results"]["lift"]
        velocity = analysis_results["flow_conditions"]["velocity"]
        angle = analysis_results["flow_conditions"].get("angle", 0)
        
        # Create visualization
        lines = []
        lines.append("=" * 70)
        lines.append(f"  ANALYSIS RESULTS VISUALIZATION - {geometry['type'].upper()}")
        lines.append("=" * 70)
        lines.append("")
        
        # Geometry visualization
        geo_viz = self.visualize_geometry(geometry)
        lines.append(geo_viz)
        lines.append("")
        
        # Flow conditions
        lines.append("Flow Conditions:")
        lines.append(f"  Velocity: {velocity:.1f} m/s  →")
        lines.append(f"  Angle of Attack: {angle:.1f}°")
        lines.append("")
        
        # Force diagram
        lines.append("Forces:")
        lines.append(self._draw_force_arrows(drag, lift))
        lines.append("")
        
        # Results summary
        lines.append("Coefficients:")
        lines.append(f"  Drag (Cd):  {drag:.4f}  {'█' * int(min(drag * 20, 50))}")
        lines.append(f"  Lift (Cl):  {lift:.4f}  {'█' * int(min(abs(lift) * 20, 50))}")
        lines.append("")
        
        # Performance metrics
        compute_time = analysis_results.get("compute_time", 0)
        accuracy = analysis_results.get("accuracy", 0)
        lines.append("Performance:")
        lines.append(f"  Compute Time: {compute_time:.2f} ms")
        lines.append(f"  Accuracy: {accuracy:.1f}%")
        lines.append("")
        lines.append("=" * 70)
        
        return "\n".join(lines)
    
    def _draw_circle(self, dimensions: Dict[str, float]) -> str:
        """Draw ASCII circle."""
        radius = dimensions["radius"]
        lines = []
        
        # Scale to fit
        scale_r = min(self.width // 4, self.height // 2)
        
        lines.append(f"  Circle (Diameter: {dimensions['diameter']:.2f}m)")
        lines.append("")
        
        for y in range(self.height):
            line = []
            for x in range(self.width):
                # Center
                cx, cy = self.width // 2, self.height // 2
                
                # Distance from center
                dx = x - cx
                dy = (y - cy) * 2  # Aspect ratio correction
                dist = math.sqrt(dx**2 + dy**2)
                
                if abs(dist - scale_r) < 1.5:
                    line.append('●')
                elif dist < scale_r:
                    line.append('·')
                else:
                    line.append(' ')
            lines.append(''.join(line))
        
        return '\n'.join(lines)
    
    def _draw_rectangle(self, dimensions: Dict[str, float]) -> str:
        """Draw ASCII rectangle."""
        width = dimensions["width"]
        height = dimensions["height"]
        lines = []
        
        lines.append(f"  Rectangle ({width:.2f}m × {height:.2f}m)")
        lines.append("")
        
        # Scale to fit
        aspect = width / height
        if aspect > 2:
            rect_w = self.width - 10
            rect_h = int(rect_w / aspect)
        else:
            rect_h = self.height - 5
            rect_w = int(rect_h * aspect)
        
        rect_h = max(3, rect_h)
        rect_w = max(5, rect_w)
        
        # Center position
        start_y = (self.height - rect_h) // 2
        start_x = (self.width - rect_w) // 2
        
        for y in range(self.height):
            line = []
            for x in range(self.width):
                if (y == start_y or y == start_y + rect_h - 1) and start_x <= x < start_x + rect_w:
                    line.append('█')
                elif (x == start_x or x == start_x + rect_w - 1) and start_y <= y < start_y + rect_h:
                    line.append('█')
                elif start_x < x < start_x + rect_w - 1 and start_y < y < start_y + rect_h - 1:
                    line.append('░')
                else:
                    line.append(' ')
            lines.append(''.join(line))
        
        return '\n'.join(lines)
    
    def _draw_triangle(self, dimensions: Dict[str, float]) -> str:
        """Draw ASCII triangle."""
        base = dimensions["width"]
        height = dimensions["height"]
        lines = []
        
        lines.append(f"  Triangle (Base: {base:.2f}m, Height: {height:.2f}m)")
        lines.append("")
        
        tri_h = self.height - 5
        tri_w = self.width - 10
        
        start_y = 2
        center_x = self.width // 2
        
        for y in range(self.height):
            line = []
            for x in range(self.width):
                rel_y = y - start_y
                
                if 0 <= rel_y < tri_h:
                    # Calculate triangle width at this height
                    progress = rel_y / tri_h
                    half_width = int((1 - progress) * tri_w / 2)
                    
                    if abs(x - center_x) <= half_width:
                        if abs(x - center_x) == half_width or rel_y == tri_h - 1:
                            line.append('▲')
                        else:
                            line.append('△')
                    else:
                        line.append(' ')
                else:
                    line.append(' ')
            lines.append(''.join(line))
        
        return '\n'.join(lines)
    
    def _draw_airfoil(self, dimensions: Dict[str, float]) -> str:
        """Draw ASCII airfoil."""
        chord = dimensions["chord"]
        thickness = dimensions["thickness"]
        lines = []
        
        lines.append(f"  Airfoil (Chord: {chord:.2f}m, Thickness: {thickness:.2f}m)")
        lines.append("")
        
        # NACA 4-digit airfoil approximation
        airfoil_w = self.width - 10
        airfoil_h = self.height - 5
        
        start_y = (self.height - airfoil_h) // 2
        start_x = 5
        
        for y in range(self.height):
            line = []
            for x in range(self.width):
                rel_y = y - start_y
                rel_x = x - start_x
                
                if 0 <= rel_x < airfoil_w and 0 <= rel_y < airfoil_h:
                    # Normalized position along chord
                    x_norm = rel_x / airfoil_w
                    
                    # NACA 0012-like profile
                    thickness_ratio = thickness / chord
                    yt = 5 * thickness_ratio * chord * (
                        0.2969 * math.sqrt(x_norm) -
                        0.1260 * x_norm -
                        0.3516 * x_norm**2 +
                        0.2843 * x_norm**3 -
                        0.1015 * x_norm**4
                    )
                    
                    # Scale to display height
                    y_upper = airfoil_h / 2 - (yt / chord) * airfoil_w / 2
                    y_lower = airfoil_h / 2 + (yt / chord) * airfoil_w / 2
                    
                    if abs(rel_y - y_upper) < 1 or abs(rel_y - y_lower) < 1:
                        line.append('◆')
                    elif y_upper < rel_y < y_lower:
                        line.append('◇')
                    else:
                        line.append(' ')
                else:
                    line.append(' ')
            lines.append(''.join(line))
        
        return '\n'.join(lines)
    
    def _draw_force_arrows(self, drag: float, lift: float) -> str:
        """Draw force arrows showing drag and lift."""
        lines = []
        
        # Scale arrows
        drag_len = int(min(drag * 15, 30))
        lift_len = int(min(abs(lift) * 15, 15))
        lift_dir = "↑" if lift > 0 else "↓"
        
        lines.append("  " + " " * 10 + lift_dir + " Lift")
        lines.append("  " + " " * 10 + "|" * lift_len)
        lines.append("  " + " " * 10 + "●" + "─" * drag_len + "→ Drag")
        
        return "\n".join(lines)


if __name__ == "__main__":
    # Test visualizations
    visualizer = ASCIIVisualizer()
    
    # Test circle
    circle_geo = {
        "type": "circle",
        "dimensions": {"radius": 0.5, "diameter": 1.0}
    }
    print(visualizer.visualize_geometry(circle_geo))
    print("\n" + "="*70 + "\n")
    
    # Test rectangle
    rect_geo = {
        "type": "rectangle",
        "dimensions": {"width": 2.0, "height": 1.0}
    }
    print(visualizer.visualize_geometry(rect_geo))
