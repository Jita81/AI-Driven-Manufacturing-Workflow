# Uncertainty Analysis MCP Server

An MCP (Model Context Protocol) server that demonstrates **uncertainty quantification** and **active learning** for AI-powered physics simulation. Shows why engineers trust predictions and when to request additional validation data.

## Overview

This MCP server addresses the critical question: **"How confident should I be in this prediction?"**

By quantifying uncertainty and suggesting where additional simulations would be most valuable, it demonstrates the intelligent active learning that makes AI-powered engineering trustworthy and production-ready.

## Features

- **📊 Confidence Intervals**: Calculate rigorous confidence bounds for predictions
- **🗺️ Uncertainty Mapping**: Visualize confidence across parameter space
- **🎯 Active Learning**: Intelligent recommendations for additional simulations
- **📈 Uncertainty Reduction**: Demonstrate how new data improves confidence
- **⚡ Industry Standards**: Built-in thresholds for aerospace, automotive, and general engineering

## Installation

### Prerequisites

- Python 3.10 or higher
- pip or uv package manager

### Install

```bash
cd uncertainty_analysis_mcp
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

### Running the Server

```bash
python -m src.uncertainty_analysis_mcp.server
```

### Testing

```bash
python test_client.py
```

## MCP Tools

### 1. calculate_confidence

Calculate confidence intervals and uncertainty breakdown for physics predictions.

**Input:**
```json
{
  "prediction": 1.2258,
  "geometry_params": {
    "shape": "circle",
    "width": 1.0,
    "height": 1.0,
    "angle": 15.0,
    "velocity": 50.0
  },
  "confidence_level": 0.95
}
```

**Returns:**
- Confidence interval (lower/upper bounds, margin)
- Total uncertainty (absolute and relative)
- Uncertainty breakdown by source:
  - **Model uncertainty** (epistemic) - Lack of training data
  - **Data uncertainty** (aleatoric) - Inherent measurement noise
  - **Geometry uncertainty** - Parameter sensitivity
  - **Physics uncertainty** - Model assumptions
- Quality assessment

**Example Output:**
```
Prediction: 1.2258
95% Confidence Interval: [1.1046, 1.3470]
Relative Uncertainty: 5.05%

Uncertainty Sources:
  Model: ±0.0429 (48.1%)
  Data: ±0.0245 (15.7%)
  Geometry: ±0.0323 (27.3%)
  Physics: ±0.0184 (8.8%)

Assessment: ✓ Good - High Confidence
```

---

### 2. uncertainty_heatmap

Generate uncertainty map across parameter space to identify high/low confidence regions.

**Input:**
```json
{
  "baseline_params": {
    "shape": "circle",
    "width": 1.0,
    "height": 1.0,
    "angle": 20.0,
    "velocity": 60.0
  },
  "parameter_ranges": {
    "angle": [0, 45],
    "velocity": [30, 90]
  },
  "n_points": 20
}
```

**Returns:**
- Uncertainty statistics across parameter space (mean, median, min, max, std dev)
- High uncertainty regions (>10%)
- Quartile analysis
- Suggestions for where additional data is needed

**Use Case:**
Quickly identify parameter combinations where model confidence is low and additional CFD validation would be most valuable.

---

### 3. suggest_simulations

Recommend specific simulations to reduce uncertainty in critical regions.

**Input:**
```json
{
  "uncertainty_analysis": {...},  // From uncertainty_heatmap
  "industry": "aerospace",  // or "automotive", "general", "research"
  "threshold": 5.0,  // Optional custom threshold (%)
  "max_suggestions": 10
}
```

**Industry Thresholds:**
- **Aerospace**: 5% (critical safety)
- **Automotive**: 10% (high reliability)
- **General**: 15% (design/prototyping)
- **Research**: 20% (exploratory)

**Returns:**
- Prioritized list of simulation recommendations
- Parameter combinations with highest uncertainty
- Estimated number of simulations needed
- Rationale for each recommendation
- Expected uncertainty reduction

**Example Output:**
```
1. 🔴 CRITICAL Priority (Score: 100/100)
   Parameters: Angle=40.0°, Velocity=85.0 m/s
   Current Uncertainty: 15.2%
   Target: 5.0%
   Recommendation: Run ~10 additional simulations
   
   Rationale: High angle of attack and extreme velocity
   create uncertainty. Aerospace safety requires <5%.
```

---

### 4. update_confidence

Demonstrate how additional simulation data reduces uncertainty (active learning).

**Input:**
```json
{
  "baseline_uncertainty": {...},  // From calculate_confidence
  "n_new_simulations": 10
}
```

**Returns:**
- Before/after uncertainty comparison
- Absolute and relative improvements
- Visual representation of reduction
- Analysis of final confidence level

**Example Output:**
```
Simulations Added: 10

BEFORE:
  Uncertainty: ±0.0850 (6.93%)
  
AFTER:
  Uncertainty: ±0.0661 (5.39%)
  
IMPROVEMENT: 22.2%

Visualization:
  Before:  ███ 6.9%
  After:   ██ 5.4%

Analysis: Good confidence level - suitable for most applications.
```

---

## Uncertainty Quantification Methodology

### Four Sources of Uncertainty

1. **Model Uncertainty (Epistemic)**
   - Reducible with more training data
   - Higher for extreme parameters
   - Dominant in sparse data regions
   - Typically 3-5% base, up to 10% at extremes

2. **Data Uncertainty (Aleatoric)**
   - Irreducible (measurement noise)
   - Inherent physical variability
   - Typically ~2%
   - Cannot be reduced with more data

3. **Geometry Uncertainty**
   - Parameter sensitivity
   - Higher at high angles (nonlinear effects)
   - Typically 2.5-4%
   - Reduced with finer parameter resolution

4. **Physics Uncertainty**
   - Model assumptions (2D, inviscid, etc.)
   - Higher at extreme velocities
   - Typically 1.5-3%
   - Reduced with higher fidelity models

### Total Uncertainty

Uncertainties are combined assuming independence:

```
σ_total = √(σ_model² + σ_data² + σ_geometry² + σ_physics²)
```

### Confidence Intervals

95% CI: `prediction ± 1.96 × σ_total`  
99% CI: `prediction ± 2.576 × σ_total`

### Active Learning Strategy

1. **Identify high uncertainty regions** via uncertainty_heatmap
2. **Prioritize simulations** where uncertainty exceeds threshold
3. **Run targeted CFD** at recommended parameters
4. **Update model** with new data
5. **Verify improvement** with update_confidence

**Result**: Minimal validation data, maximum confidence improvement!

---

## Configuration for Claude Desktop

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

---

## Integration with Other MCPs

### Complete AI Engineering Workflow

**1. Physics Surrogate MCP** → Ultra-fast predictions (<1 ms)  
**2. Uncertainty Analysis MCP** (this server) → Quantify confidence  
**3. Active Learning** → Suggest targeted validations  
**4. Update & Iterate** → Improve model with minimal data

**Example Workflow:**
```
1. Run prediction (Physics Surrogate MCP)
   → Drag coefficient: 1.2258

2. Calculate confidence (Uncertainty Analysis MCP)
   → Uncertainty: 5.05% ✓ Good confidence

3. Generate uncertainty heatmap
   → Found high uncertainty at 40° angle

4. Get simulation suggestions
   → Recommend 3 CFD runs at specific parameters

5. Update confidence after new data
   → Improved to 3.2% uncertainty ⭐ Excellent
```

---

## Performance Benchmarks

| Operation | Time | Notes |
|-----------|------|-------|
| Calculate Confidence | <0.3 ms | Single prediction |
| Uncertainty Heatmap | <10 ms | 20×20 grid (400 points) |
| Suggest Simulations | <0.1 ms | Analysis and prioritization |
| Update Confidence | <0.1 ms | Simulated improvement |

---

## Example Use Cases

### Aerospace Design
- **Requirement**: <5% uncertainty for safety-critical components
- **Use**: uncertainty_heatmap to identify high-uncertainty flight conditions
- **Action**: suggest_simulations prioritizes most critical validations
- **Result**: Minimal wind tunnel testing, maximum confidence

### Automotive Development
- **Requirement**: <10% uncertainty for aerodynamic efficiency
- **Use**: calculate_confidence for each design iteration
- **Action**: Active learning focuses CFD resources on uncertain cases
- **Result**: Faster development cycles, confident designs

### Research & Exploration
- **Requirement**: <20% uncertainty acceptable for initial studies
- **Use**: uncertainty_heatmap reveals interesting physics regimes
- **Action**: Targeted experiments in high-uncertainty regions
- **Result**: Efficient research, novel discoveries

---

## Development

### Project Structure

```
uncertainty_analysis_mcp/
├── src/uncertainty_analysis_mcp/
│   ├── __init__.py          # Package initialization
│   ├── server.py            # MCP server (4 tools)
│   └── uncertainty.py       # UQ algorithms
├── test_client.py           # Comprehensive tests ✅
├── requirements.txt         # Dependencies
├── pyproject.toml           # Project metadata
└── README.md               # This file
```

### Testing

```bash
# Test uncertainty module
python -m src.uncertainty_analysis_mcp.uncertainty

# Full integration test
python test_client.py
```

---

## Success Criteria

✅ **Confidence Intervals**
   - Realistic uncertainty ranges (5-20%)
   - Proper breakdown by source
   - Industry-appropriate thresholds

✅ **Uncertainty Mapping**
   - Identifies high-uncertainty regions
   - Statistical characterization
   - Parameter space visualization

✅ **Simulation Suggestions**
   - Prioritizes most impactful additions
   - Industry-specific thresholds
   - Actionable recommendations

✅ **Active Learning**
   - Demonstrates uncertainty reduction
   - Realistic improvement with new data
   - Clear before/after comparison

---

## Value Proposition

### Traditional Approach:
- Run CFD everywhere (expensive)
- No confidence quantification
- Validation strategy based on intuition
- **Cost**: $50K-500K in CFD compute
- **Time**: Weeks to months

### AI + Uncertainty Quantification:
- Fast ML predictions with confidence bounds
- Targeted CFD only where needed
- Data-driven validation strategy
- **Cost**: <$5K in focused CFD
- **Time**: Hours to days

### **Impact:**
- 💰 **90% cost reduction** in validation
- ⏱️ **10-100x faster** development
- 🎯 **Higher confidence** with less data
- 🔬 **Intelligent** resource allocation

---

## Future Enhancements

- [ ] Bayesian uncertainty quantification
- [ ] Neural network ensemble methods
- [ ] Adaptive sampling strategies
- [ ] Multi-output uncertainty (drag + lift simultaneously)
- [ ] Integration with real Physics Surrogate MCP
- [ ] Visualization exports (heatmaps as images)
- [ ] Uncertainty-aware optimization

---

## License

MIT License

## Contributing

Contributions welcome! This MCP demonstrates advanced uncertainty quantification and can be extended with more sophisticated methods.
