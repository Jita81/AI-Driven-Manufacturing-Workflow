# CAD Integration MCP - Requirements

## **Overview**
Build an MCP server that simulates the workflow of integrating AI predictions with CAD geometry, demonstrating AI Platform's engineering workflow integration.

## **Technical Requirements**

### **Core Functionality**
- Process simple geometric shapes as "CAD files"
- Extract geometric parameters automatically
- Run analysis and display results on geometry
- Export workflow for integration

### **Supported Geometry**
- Simple 2D shapes: circles, rectangles, triangles, airfoils
- Parameter extraction: dimensions, orientation, surface area
- Mesh generation simulation (vertex count, element count)

## **MCP Tools to Implement**

### **process_geometry**
```python
async def process_geometry(geometry_data: dict) -> dict
```
- Input: geometry definition (shape type + parameters)
- Extract: dimensions, surface area, perimeter, mesh statistics
- Return: processed geometry metadata

### **run_analysis**
```python
async def run_analysis(geometry_id: str, analysis_type: str, flow_conditions: dict) -> dict
```
- Take processed geometry and flow conditions
- Call physics surrogate MCP for predictions
- Return: analysis results with geometry context

### **visualize_results**
```python
async def visualize_results(geometry_id: str, analysis_results: dict) -> str
```
- Generate ASCII art visualization of geometry
- Show pressure/velocity field as text representation
- Return: formatted visualization string

### **export_workflow**
```python
async def export_workflow(analysis_chain: list) -> dict
```
- Document the analysis steps taken
- Return: workflow summary, timing, parameters used

## **Data Structures**

### **Geometry Format**
```python
{
    "type": "circle|rectangle|triangle|airfoil",
    "parameters": {"width": float, "height": float, "angle": float},
    "mesh": {"vertices": int, "elements": int},
    "id": "unique_geometry_id"
}
```

### **Analysis Results Format**
```python
{
    "geometry_id": str,
    "flow_conditions": {"velocity": float, "angle": float},
    "results": {"drag": float, "lift": float, "pressure_field": list},
    "compute_time": float,
    "accuracy": float
}
```

## **Dependencies**
```
numpy>=1.21.0
matplotlib>=3.5.0
mcp-python>=1.0.0
```

## **Success Criteria**
- Process all geometry types correctly
- Extract parameters accurately
- Generate readable ASCII visualizations
- Export complete workflow documentation
- Integration with physics surrogate MCP works seamlessly