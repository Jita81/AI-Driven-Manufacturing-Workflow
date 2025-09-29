# Quick Start Guide

## Setup (3 minutes)

### 1. Create Virtual Environment

```bash
cd uncertainty_analysis_mcp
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

This runs a comprehensive test of all 4 tools with multiple scenarios.

### With Claude Desktop

Add to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "uncertainty-analysis": {
      "command": "/Users/paul.glover/AI Driven Software Manufacturing/uncertainty_analysis_mcp/venv/bin/python",
      "args": ["-m", "src.uncertainty_analysis_mcp.server"],
      "cwd": "/Users/paul.glover/AI Driven Software Manufacturing/uncertainty_analysis_mcp"
    }
  }
}
```

## Example Usage with Claude

### 1. Calculate Confidence

**Prompt:**
```
I have a prediction of drag coefficient = 1.23 for a circle (1m diameter) 
at 15 degrees and 50 m/s. What's the confidence interval?
```

**Claude will:**
- Call `calculate_confidence` tool
- Return 95% confidence interval
- Show uncertainty breakdown by source
- Assess confidence level

### 2. Find High Uncertainty Regions

**Prompt:**
```
Generate an uncertainty heatmap for a circle across angles 0-45° 
and velocities 30-90 m/s. Where is confidence lowest?
```

**Claude will:**
- Call `uncertainty_heatmap` tool
- Analyze 400+ parameter combinations
- Identify high-uncertainty regions
- Show statistics

### 3. Get Simulation Recommendations

**Prompt:**
```
Based on that uncertainty analysis, suggest where I should run 
additional CFD simulations for aerospace applications.
```

**Claude will:**
- Call `suggest_simulations` tool
- Use 5% threshold (aerospace)
- Prioritize by impact
- Recommend specific parameters

### 4. Show Improvement from New Data

**Prompt:**
```
If I run 10 additional simulations, how much will uncertainty reduce?
```

**Claude will:**
- Call `update_confidence` tool
- Show before/after comparison
- Quantify improvement
- Assess final confidence

## Complete Example Session

```
You: "I'm analyzing an airfoil (1.5m chord, 0.18m thick) at 8 degrees 
      and 75 m/s. The prediction is Cd=0.0215. How confident should I be?"

Claude:
[Calculates confidence]
✅ 99% Confidence Interval: [0.0172, 0.0258]
   Relative Uncertainty: 7.73%
   Assessment: ✓ Good - High Confidence

You: "That's higher uncertainty than I'd like for aerospace. Where should 
      I focus additional testing?"

Claude:
[Generates uncertainty heatmap]
⚠ Found 5 high-uncertainty regions

[Suggests simulations]
🔴 CRITICAL Priority:
   Run CFD at 40° angle, 85 m/s velocity
   Estimated 10 simulations needed
   
   Rationale: Extreme conditions create 15.2% uncertainty,
   exceeding 5% aerospace threshold.

You: "If I run those 10 simulations, what improvement can I expect?"

Claude:
[Updates confidence]
📈 Improvement: 28.3%
   Before: 7.73% → After: 5.38%
   ⭐ Excellent confidence level - production ready!
```

## Quick Reference

### Industry Thresholds

| Industry | Max Uncertainty | Use Case |
|----------|----------------|----------|
| Aerospace | 5% | Safety-critical components |
| Automotive | 10% | High-reliability systems |
| General | 15% | Design exploration |
| Research | 20% | Early-stage studies |

### Uncertainty Sources

| Source | Type | Reducible? | Typical Range |
|--------|------|------------|---------------|
| Model | Epistemic | ✅ Yes (more data) | 3-10% |
| Data | Aleatoric | ❌ No (inherent noise) | ~2% |
| Geometry | Epistemic | ✅ Yes (finer resolution) | 2.5-4% |
| Physics | Epistemic | ⚠️ Partial (better models) | 1.5-3% |

### Confidence Levels

- **<5%**: ⭐ Excellent - Production ready
- **5-10%**: ✓ Good - High confidence
- **10-15%**: ○ Acceptable - Design phase
- **>15%**: ⚠ High - Needs validation

## Integration with Other MCPs

Use all three MCPs together for complete workflow:

**1. CAD Integration MCP**: Process geometry  
**2. Physics Surrogate MCP**: Fast predictions  
**3. Uncertainty Analysis MCP**: Quantify confidence  

**Ask Claude:**
```
"Process an airfoil (1.5m chord, 0.18m thick), run airflow analysis 
at 75 m/s and 8 degrees, then calculate confidence intervals. 
If uncertainty is too high, suggest where I need more data."
```

Claude will orchestrate all three MCPs automatically!

## Troubleshooting

### Import errors?
Make sure virtual environment is activated:
```bash
source venv/bin/activate
```

### Claude can't connect?
- Verify absolute paths in config
- Check Python path points to venv
- Restart Claude Desktop

### Results seem wrong?
Run test client to verify:
```bash
python test_client.py
```

## What You Can Do

✅ Calculate confidence intervals with rigorous UQ  
✅ Map uncertainty across parameter space  
✅ Get intelligent simulation recommendations  
✅ Demonstrate active learning effectiveness  
✅ Make data-driven validation decisions  
✅ Optimize testing resources  

**This is intelligent, confidence-aware engineering!** 🎯
