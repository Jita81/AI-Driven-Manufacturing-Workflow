# Claude Example Prompts

## Basic Geometry Processing

### Example 1: Circle Analysis
```
Process a circular component with 1.5 meter diameter and run airflow 
analysis at 60 m/s velocity and 10 degrees angle of attack.
```

**Expected**: Claude processes geometry, runs analysis, shows results

---

### Example 2: Rectangle Panel
```
I have a rectangular panel 2 meters wide and 0.8 meters tall. 
Can you analyze the airflow at 75 m/s and 25 degrees?
```

**Expected**: Complete analysis with drag/lift coefficients

---

### Example 3: Airfoil Design
```
Analyze an airfoil with 1.5m chord length and 0.18m thickness 
at 8 degrees angle of attack and 80 m/s airspeed.
```

**Expected**: Airfoil-specific analysis with low drag, high lift

---

## Visualization Requests

### Example 4: Show Geometry
```
Process a triangle with 1.2m base and 1.0m height, then show me 
an ASCII visualization of the geometry.
```

**Expected**: Geometry processing + ASCII art visualization

---

### Example 5: Complete Visualization
```
For the airfoil we just analyzed, generate a complete visualization 
showing the geometry, flow conditions, and force diagrams.
```

**Expected**: Full results visualization with forces

---

## Workflow Documentation

### Example 6: Export Workflow
```
I've processed several geometries and run analyses. Export the 
complete workflow documentation showing all steps and timing.
```

**Expected**: Comprehensive workflow report

---

### Example 7: Performance Analysis
```
Compare the processing time for analyzing a circle vs an airfoil. 
Export the workflow to see the detailed breakdown.
```

**Expected**: Multiple analyses + timing comparison

---

## Comparative Analysis

### Example 8: Shape Comparison
```
Compare three shapes at the same conditions (50 m/s, 15 degrees):
1. Circle with 1m diameter
2. Rectangle 1.5m × 0.8m  
3. Triangle 1.2m × 1.0m

Which has the lowest drag?
```

**Expected**: Multiple analyses + comparison

---

### Example 9: Angle Study
```
For a rectangular panel (2m × 1m), test angles from 0 to 30 degrees 
in 10-degree increments at 60 m/s. How does lift change with angle?
```

**Expected**: Parametric study with insights

---

## Engineering Scenarios

### Example 10: Wing Section Design
```
I'm designing a wing section. Start with an airfoil (chord=2m, thickness=0.24m).
Analyze it at cruise conditions: 85 m/s, 5 degrees angle of attack.
What's the lift-to-drag ratio?
```

**Expected**: Engineering analysis with L/D calculation

---

### Example 11: Optimize for Drag
```
I need to minimize drag on a component at 70 m/s. Test these options:
- Circle (1m diameter)
- Airfoil (1m chord, 0.12m thick)
- Rectangle (1m × 0.3m)

All at 0 degrees angle. Which is best?
```

**Expected**: Optimization study with recommendation

---

### Example 12: Panel Flutter Analysis
```
Process a rectangular panel (3m × 0.5m). Analyze airflow at:
- 30 m/s at 10 degrees
- 60 m/s at 10 degrees  
- 90 m/s at 10 degrees

How do forces scale with velocity?
```

**Expected**: Multi-condition analysis with velocity scaling

---

## Complex Workflows

### Example 13: Full Design Cycle
```
Let's go through a complete design cycle:
1. Process a circle (1m diameter)
2. Run analysis at 50 m/s, 15 degrees
3. Visualize the results
4. Export the workflow documentation

Walk me through each step.
```

**Expected**: Step-by-step workflow with all tools

---

### Example 14: Design Iteration
```
Start with a rectangle 2m × 1m at 20 degrees and 60 m/s.
If the drag is too high, suggest a different shape or orientation
that would reduce drag by 30%.
```

**Expected**: Iterative design with recommendations

---

## Batch Processing

### Example 15: Multiple Geometries
```
Process and analyze these geometries in batch:
1. Circle: 0.5m diameter
2. Circle: 1.0m diameter
3. Circle: 1.5m diameter

All at 50 m/s and 15 degrees. How does drag scale with size?
```

**Expected**: Batch processing with scaling analysis

---

### Example 16: Airfoil Family
```
Analyze three airfoil thicknesses at the same chord (1.5m):
- 10% thick (0.15m)
- 12% thick (0.18m)
- 15% thick (0.225m)

All at 8 degrees and 75 m/s. Which gives the best lift?
```

**Expected**: Family study with comparison

---

## Advanced Features

### Example 17: Mesh Quality
```
Process an airfoil (1.5m chord, 0.18m thick) and tell me about 
the mesh quality metrics. Why does an airfoil need more vertices 
than a circle?
```

**Expected**: Mesh analysis with engineering explanation

---

### Example 18: Workflow Automation
```
Demonstrate the complete CAD workflow automation by:
1. Processing geometry (your choice of shape)
2. Running analysis
3. Visualizing results
4. Exporting documentation

Show me how fast this workflow executes compared to traditional methods.
```

**Expected**: Complete demonstration with timing comparison

---

## Integration Examples

### Example 19: Use Both MCPs
```
Use the CAD Integration MCP to process a circle (1m diameter), 
then use the Physics Surrogate MCP to get ultra-accurate predictions 
at 50 m/s and 15 degrees. Compare the results.
```

**Expected**: Integration between both MCPs (requires both connected)

---

### Example 20: Complete Pipeline
```
Take me through the complete AI-powered engineering workflow:
- Geometry definition
- Parameter extraction
- Mesh generation
- Physics analysis  
- Result visualization
- Workflow documentation

Show me how long each step takes.
```

**Expected**: End-to-end pipeline demonstration

---

## Tips for Best Results

1. **Be Specific**: Include all parameters (dimensions, velocity, angle)
2. **Ask for Visualizations**: The ASCII art is informative and fun!
3. **Request Comparisons**: Great for design decisions
4. **Export Workflows**: Get complete documentation
5. **Iterate**: Ask Claude to refine designs based on results

## Expected Performance

| Tool | Typical Time | Notes |
|------|--------------|-------|
| process_geometry | <0.1 ms | All shapes |
| run_analysis | <1 ms | Physics simulation |
| visualize_results | <5 ms | ASCII rendering |
| export_workflow | <1 ms | Documentation |

**Total workflow**: < 10 milliseconds! 🚀

---

**Have fun automating your CAD workflow!**
