# Quick Start Guide

## Setup (3 minutes)

### 1. Create Virtual Environment

```bash
cd cad_integration_mcp
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running

### Standalone Test

```bash
python test_client.py
```

This runs a comprehensive test showing all 4 tools in action with multiple geometry types.

### With Claude Desktop

Add to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "cad-integration": {
      "command": "/Users/paul.glover/AI Driven Software Manufacturing/cad_integration_mcp/venv/bin/python",
      "args": ["-m", "src.cad_integration_mcp.server"],
      "cwd": "/Users/paul.glover/AI Driven Software Manufacturing/cad_integration_mcp"
    }
  }
}
```

## Example Usage with Claude

### 1. Process a Circle

**Prompt:**
```
Process a circular geometry with 1 meter diameter
```

**Claude will:**
- Call `process_geometry` tool
- Extract dimensions (radius, area, perimeter)
- Generate mesh statistics
- Return a geometry ID

### 2. Run Analysis

**Prompt:**
```
Run airflow analysis on geometry [ID] at 50 m/s velocity and 15 degrees angle
```

**Claude will:**
- Call `run_analysis` tool
- Compute drag and lift coefficients
- Return results with timing

### 3. Visualize

**Prompt:**
```
Show me a visualization of these results
```

**Claude will:**
- Call `visualize_results` tool
- Generate ASCII art of geometry
- Show force diagrams
- Display results summary

### 4. Export Workflow

**Prompt:**
```
Export the complete workflow documentation
```

**Claude will:**
- Call `export_workflow` tool
- Document all steps taken
- Show timing breakdown
- Provide complete summary

## Complete Example Session

```
You: "I need to analyze airflow around a rectangular panel that's 2 meters wide 
      and 0.8 meters tall at 60 m/s and 20 degrees angle of attack."

Claude: 
[Processes geometry]
✅ Geometry ID: b87c63d4
   Dimensions: 2.0m × 0.8m
   Surface Area: 1.6 m²
   Mesh: 240 vertices

[Runs analysis]
✅ Analysis Complete
   Drag Coefficient: 1.5432
   Lift Coefficient: 0.4218
   Compute Time: 0.8 ms

[Can visualize and export]

You: "Show me the visualization"

Claude:
[Displays ASCII art with results overlay]

You: "Export the workflow"

Claude:
[Provides complete documentation of all steps]
```

## Quick Reference

### Geometry Types

| Type | Parameters | Example |
|------|------------|---------|
| `circle` | diameter or width | `{"type": "circle", "parameters": {"diameter": 1.0}}` |
| `rectangle` | width, height | `{"type": "rectangle", "parameters": {"width": 2.0, "height": 0.8}}` |
| `triangle` | width, height | `{"type": "triangle", "parameters": {"width": 1.0, "height": 1.2}}` |
| `airfoil` | chord, thickness | `{"type": "airfoil", "parameters": {"chord": 1.5, "thickness": 0.18}}` |

### Analysis Types

- `airflow` - Aerodynamic analysis (drag/lift)
- `thermal` - Heat transfer (planned)
- `structural` - Stress analysis (planned)

### Flow Conditions

```json
{
  "velocity": 50.0,  // m/s (10-100)
  "angle": 15.0      // degrees (0-45)
}
```

## Troubleshooting

### Import errors?
Make sure virtual environment is activated:
```bash
source venv/bin/activate
```

### Claude can't connect?
- Verify file paths in config are absolute
- Check Python path points to venv
- Restart Claude Desktop after config changes

### Tool not working?
Run test client to verify:
```bash
python test_client.py
```

## Integration with Physics Surrogate MCP

For maximum power, use both MCPs together:

1. **CAD Integration MCP**: Processes geometry
2. **Physics Surrogate MCP**: Ultra-fast predictions  
3. **CAD Integration MCP**: Visualizes results

Ask Claude to use both MCPs in sequence for complete automation!

## What You Can Do

✅ Process 4 types of geometry automatically  
✅ Extract all geometric parameters  
✅ Run airflow analyses in <1ms  
✅ Generate ASCII visualizations  
✅ Export complete workflow docs  
✅ Automate CAD-to-analysis pipeline  

**This is the future of engineering workflow automation!** 🚀
