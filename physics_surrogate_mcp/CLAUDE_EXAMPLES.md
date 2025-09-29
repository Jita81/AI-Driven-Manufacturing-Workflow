# Example Claude Prompts

Once your Physics Surrogate MCP is connected to Claude Desktop, try these prompts:

## 🎯 Basic Predictions

### Example 1: Simple Airflow Prediction
```
Predict the airflow around a circular object with 1 meter diameter 
at a velocity of 50 m/s and 15 degrees angle of attack.
```

**Expected:** Claude will use the `predict_airflow` tool and return drag/lift coefficients in <1ms.

---

### Example 2: Rectangle Analysis
```
What are the drag and lift coefficients for a rectangular shape 
that's 2 meters wide, 0.5 meters tall, at 30 degrees, with 75 m/s airflow?
```

**Expected:** Fast ML prediction with performance metrics.

---

### Example 3: Triangle Optimization
```
I'm designing a triangular component. Can you predict the airflow 
for a 1.5m × 1.5m triangle at angles of 0, 15, 30, and 45 degrees 
at 60 m/s? Which angle gives the best lift-to-drag ratio?
```

**Expected:** Multiple predictions and analysis comparing the results.

---

## 📊 Comparisons

### Example 4: ML vs Traditional CFD
```
Compare the ML surrogate model with traditional CFD for analyzing 
a circle (1m diameter) at 20 degrees angle of attack and 40 m/s velocity.
Show me the speed improvement and accuracy difference.
```

**Expected:** Uses `compare_approaches` tool to show dramatic speed improvements.

---

### Example 5: Business Case
```
I need to test 10 different design variations. How much time would this 
take with traditional CFD vs your ML approach? Use a rectangular shape 
with different dimensions for each variation.
```

**Expected:** Claude will run multiple predictions and calculate total time savings.

---

## 🔬 Engineering Analysis

### Example 6: Parametric Study
```
Run a parametric study on circular shapes: test diameters of 0.5m, 1.0m, 
1.5m, and 2.0m at 10, 25, and 40 degrees, all at 50 m/s. Create a summary 
showing how drag coefficient changes with size and angle.
```

**Expected:** 12 predictions + analysis table showing trends.

---

### Example 7: Design Optimization
```
I need to minimize drag while maintaining some lift. Test these three 
designs and recommend the best one:
1. Circle: 1m diameter
2. Rectangle: 1.5m × 0.3m
3. Triangle: 1.2m × 1.2m

All at 20 degrees and 60 m/s velocity.
```

**Expected:** Three predictions + engineering recommendation.

---

## 💡 Value Proposition

### Example 8: Demonstrate Speed
```
Show me the dramatic speed improvement of AI-powered physics simulation. 
Run the same analysis using both the ML model and simulated traditional CFD.
```

**Expected:** Comparison showing 1000x+ speed improvement.

---

### Example 9: Cost Analysis
```
If traditional CFD costs $100 per hour and takes 30 minutes per simulation, 
how much money would I save using your ML surrogate model for 100 simulations?
Use actual timing data from your tools.
```

**Expected:** Real cost calculations based on tool performance data.

---

## 🧪 Advanced Use Cases

### Example 10: Sensitivity Analysis
```
How sensitive is the drag coefficient to angle of attack? Test a 1m × 1m 
rectangle at velocities 30, 50, 70, and 90 m/s, with angles from 0 to 45 
degrees in 5-degree increments.
```

**Expected:** Comprehensive sensitivity matrix with insights.

---

### Example 11: Real-World Scenario
```
I'm designing a car spoiler. Model it as a rectangle 1.8m wide × 0.15m tall. 
The car travels at 30 m/s (108 km/h). Test angles from 5 to 35 degrees to 
find the optimal angle that maximizes downforce (negative lift) while 
minimizing drag increase.
```

**Expected:** Engineering analysis with practical recommendation.

---

### Example 12: Multi-Shape Comparison
```
Which shape is most aerodynamic: circle, rectangle, or triangle? 
Test each at 1m equivalent size, 15 degrees, 50 m/s. Consider both 
drag and lift in your analysis.
```

**Expected:** Comparative analysis across all three shapes.

---

## 🎓 Educational Examples

### Example 13: Explain the Physics
```
Predict airflow for a circle (1m diameter, 15 degrees, 50 m/s) and 
explain what the drag and lift coefficients mean in practical terms.
```

**Expected:** Prediction + educational explanation.

---

### Example 14: Demonstrate Value Proposition
```
Explain why AI-powered physics simulation is revolutionary. Use your 
tools to demonstrate the speed and accuracy advantages with a concrete example.
```

**Expected:** Value proposition with real performance data.

---

## 🚀 Quick Tests

### Example 15: Sanity Check
```
Quick test: predict airflow for a 1m × 1m circle at 0 degrees and 50 m/s. 
This should have high drag and near-zero lift.
```

**Expected:** Physically reasonable results validating the model.

---

### Example 16: Edge Cases
```
Test the extremes of your parameter ranges:
- Smallest: 0.1m circle at 0 degrees, 10 m/s
- Largest: 2m rectangle (2m × 2m) at 45 degrees, 100 m/s
```

**Expected:** Valid predictions across the full parameter space.

---

## 💬 Conversational Examples

### Example 17: Interactive Design
```
I'm working on an aerodynamic design. Let's start with a circle 1m diameter. 
What's the drag at 20 degrees and 60 m/s?

[After response]

Interesting! What if I make it rectangular, 1.2m × 0.8m, same conditions?

[After response]

Can you compare both and recommend which is better for minimal drag?
```

**Expected:** Multi-turn conversation with progressive analysis.

---

### Example 18: Troubleshooting
```
My design has too much drag. I have a rectangle 1.5m × 1m at 30 degrees 
and 70 m/s. What angle should I use to reduce drag by 20%?
```

**Expected:** Multiple angle tests to find the optimal solution.

---

## 📝 Tips for Best Results

1. **Be Specific**: Include all 5 parameters (shape, width, height, angle, velocity)
2. **Ask for Comparisons**: Use `compare_approaches` to see the value proposition
3. **Request Analysis**: Ask Claude to interpret the results, not just show numbers
4. **Batch Requests**: Ask for multiple predictions in one prompt for efficiency
5. **Real-World Context**: Frame questions in engineering scenarios for better responses

---

## 🎯 Expected Performance

| Metric | Value |
|--------|-------|
| Response Time | <100ms per prediction |
| Accuracy | 95-98% vs CFD |
| Speed Improvement | 1000x - 3,500,000x |
| Supported Shapes | Circle, Rectangle, Triangle |
| Parameter Range | Width/Height: 0.1-2.0m, Angle: 0-45°, Velocity: 10-100 m/s |

---

**Have fun exploring AI-powered physics simulation!** 🚀

