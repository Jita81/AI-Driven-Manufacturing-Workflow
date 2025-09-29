"""MCP server for uncertainty quantification and active learning."""

import asyncio
import time
from typing import Any, Dict, List
from datetime import datetime

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from .uncertainty import UncertaintyQuantifier


# Initialize the MCP server
app = Server("uncertainty-analysis-mcp")

# Global instance
_uncertainty_quantifier: UncertaintyQuantifier | None = None
_analysis_history: List[Dict[str, Any]] = []


def get_uncertainty_quantifier() -> UncertaintyQuantifier:
    """Get or initialize the uncertainty quantifier."""
    global _uncertainty_quantifier
    if _uncertainty_quantifier is None:
        _uncertainty_quantifier = UncertaintyQuantifier(n_ensemble=10)
    return _uncertainty_quantifier


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available MCP tools."""
    return [
        Tool(
            name="calculate_confidence",
            description=(
                "Calculate confidence intervals and uncertainty breakdown for physics predictions. "
                "Returns confidence bounds, total uncertainty, and breakdown by source "
                "(model, data, geometry, physics uncertainties)."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "prediction": {
                        "type": "number",
                        "description": "Physics prediction value (e.g., drag coefficient)"
                    },
                    "geometry_params": {
                        "type": "object",
                        "description": "Geometry and flow parameters",
                        "properties": {
                            "shape": {
                                "type": "string",
                                "enum": ["circle", "rectangle", "triangle", "airfoil"]
                            },
                            "width": {"type": "number"},
                            "height": {"type": "number"},
                            "angle": {"type": "number", "description": "Angle in degrees"},
                            "velocity": {"type": "number", "description": "Velocity in m/s"}
                        },
                        "required": ["shape", "width", "height", "angle", "velocity"]
                    },
                    "confidence_level": {
                        "type": "number",
                        "description": "Confidence level (0.90, 0.95, or 0.99)",
                        "default": 0.95
                    }
                },
                "required": ["prediction", "geometry_params"]
            }
        ),
        Tool(
            name="uncertainty_heatmap",
            description=(
                "Generate uncertainty map across parameter space. Sweeps angle and velocity "
                "ranges to identify regions of high/low confidence. Returns statistics and "
                "highlights areas needing additional simulations."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "baseline_params": {
                        "type": "object",
                        "description": "Baseline geometry and flow parameters",
                        "properties": {
                            "shape": {"type": "string"},
                            "width": {"type": "number"},
                            "height": {"type": "number"},
                            "angle": {"type": "number"},
                            "velocity": {"type": "number"}
                        },
                        "required": ["shape", "width", "height", "angle", "velocity"]
                    },
                    "parameter_ranges": {
                        "type": "object",
                        "description": "Ranges for parameters to sweep",
                        "properties": {
                            "angle": {
                                "type": "array",
                                "items": {"type": "number"},
                                "minItems": 2,
                                "maxItems": 2,
                                "description": "[min_angle, max_angle] in degrees"
                            },
                            "velocity": {
                                "type": "array",
                                "items": {"type": "number"},
                                "minItems": 2,
                                "maxItems": 2,
                                "description": "[min_velocity, max_velocity] in m/s"
                            }
                        }
                    },
                    "n_points": {
                        "type": "integer",
                        "description": "Number of sample points per dimension",
                        "default": 20,
                        "minimum": 5,
                        "maximum": 50
                    }
                },
                "required": ["baseline_params"]
            }
        ),
        Tool(
            name="suggest_simulations",
            description=(
                "Suggest additional simulations to reduce uncertainty. Analyzes uncertainty "
                "heatmap and recommends specific parameter combinations where additional "
                "CFD/validation data would be most valuable. Prioritizes by impact."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "uncertainty_analysis": {
                        "type": "object",
                        "description": "Results from uncertainty_heatmap tool"
                    },
                    "threshold": {
                        "type": "number",
                        "description": "Maximum acceptable uncertainty percentage (if not specified, uses industry default)",
                        "minimum": 0,
                        "maximum": 100
                    },
                    "industry": {
                        "type": "string",
                        "enum": ["aerospace", "automotive", "general", "research"],
                        "description": "Industry for default threshold selection",
                        "default": "general"
                    },
                    "max_suggestions": {
                        "type": "integer",
                        "description": "Maximum number of simulation suggestions to return",
                        "default": 10,
                        "minimum": 1,
                        "maximum": 50
                    }
                },
                "required": ["uncertainty_analysis"]
            }
        ),
        Tool(
            name="update_confidence",
            description=(
                "Show how additional simulation data reduces uncertainty. Demonstrates "
                "active learning by simulating the effect of adding new training data. "
                "Returns before/after uncertainty comparison and improvement metrics."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "baseline_uncertainty": {
                        "type": "object",
                        "description": "Current uncertainty from calculate_confidence"
                    },
                    "n_new_simulations": {
                        "type": "integer",
                        "description": "Number of new simulations to add",
                        "minimum": 1,
                        "maximum": 100
                    }
                },
                "required": ["baseline_uncertainty", "n_new_simulations"]
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool calls."""
    
    if name == "calculate_confidence":
        return await calculate_confidence_tool(arguments)
    elif name == "uncertainty_heatmap":
        return await uncertainty_heatmap_tool(arguments)
    elif name == "suggest_simulations":
        return await suggest_simulations_tool(arguments)
    elif name == "update_confidence":
        return await update_confidence_tool(arguments)
    else:
        raise ValueError(f"Unknown tool: {name}")


async def calculate_confidence_tool(args: Dict[str, Any]) -> list[TextContent]:
    """Calculate confidence intervals for a prediction."""
    start_time = time.perf_counter()
    
    prediction = args["prediction"]
    geometry_params = args["geometry_params"]
    confidence_level = args.get("confidence_level", 0.95)
    
    uq = get_uncertainty_quantifier()
    
    try:
        result = uq.calculate_confidence(
            prediction,
            geometry_params,
            confidence_level
        )
        
        processing_time = (time.perf_counter() - start_time) * 1000
        
        # Add to history
        _analysis_history.append({
            "tool": "calculate_confidence",
            "timestamp": datetime.now().isoformat(),
            "processing_time_ms": processing_time,
            "result": result
        })
        
        # Format output
        output = (
            f"✅ Confidence Interval Calculated\n\n"
            f"Prediction: {result['prediction']:.4f}\n"
            f"Confidence Level: {result['confidence_level']*100:.0f}%\n\n"
            f"Confidence Interval:\n"
            f"  Lower Bound: {result['lower_bound']:.4f}\n"
            f"  Upper Bound: {result['upper_bound']:.4f}\n"
            f"  Margin: ±{result['margin']:.4f}\n\n"
            f"Total Uncertainty:\n"
            f"  Absolute: ±{result['total_uncertainty']:.4f}\n"
            f"  Relative: {result['relative_uncertainty_pct']:.2f}%\n\n"
            f"Uncertainty Sources:\n"
        )
        
        for source, value in result['sources'].items():
            pct = result['uncertainty_breakdown'].get(f'{source}_uncertainty_pct', 0)
            output += f"  {source.capitalize()}: ±{value:.4f} ({pct:.1f}%)\n"
        
        # Add quality assessment
        uncertainty_pct = result['relative_uncertainty_pct']
        if uncertainty_pct < 5:
            quality = "⭐ Excellent - Production Ready"
        elif uncertainty_pct < 10:
            quality = "✓ Good - High Confidence"
        elif uncertainty_pct < 15:
            quality = "○ Acceptable - Design Phase"
        else:
            quality = "⚠ High - Needs Validation"
        
        output += f"\nConfidence Assessment: {quality}\n"
        output += f"\n⚡ Processing Time: {processing_time:.2f} ms"
        
        return [TextContent(type="text", text=output)]
        
    except Exception as e:
        return [TextContent(type="text", text=f"❌ Error calculating confidence: {str(e)}")]


async def uncertainty_heatmap_tool(args: Dict[str, Any]) -> list[TextContent]:
    """Generate uncertainty heatmap across parameter space."""
    start_time = time.perf_counter()
    
    baseline_params = args["baseline_params"]
    parameter_ranges = args.get("parameter_ranges", {
        "angle": [0, 45],
        "velocity": [10, 100]
    })
    n_points = args.get("n_points", 20)
    
    # Convert list ranges to tuples
    if "angle" in parameter_ranges:
        parameter_ranges["angle"] = tuple(parameter_ranges["angle"])
    if "velocity" in parameter_ranges:
        parameter_ranges["velocity"] = tuple(parameter_ranges["velocity"])
    
    uq = get_uncertainty_quantifier()
    
    try:
        result = uq.generate_uncertainty_heatmap(
            baseline_params,
            parameter_ranges,
            n_points
        )
        
        processing_time = (time.perf_counter() - start_time) * 1000
        
        # Add to history
        _analysis_history.append({
            "tool": "uncertainty_heatmap",
            "timestamp": datetime.now().isoformat(),
            "processing_time_ms": processing_time,
            "result": result
        })
        
        # Format output
        output = (
            f"✅ Uncertainty Heatmap Generated\n\n"
            f"Parameter Space:\n"
            f"  Angle: {result['angle_range'][0]:.0f}° to {result['angle_range'][1]:.0f}°\n"
            f"  Velocity: {result['velocity_range'][0]:.0f} to {result['velocity_range'][1]:.0f} m/s\n"
            f"  Sample Points: {result['n_points']}² = {result['n_points']**2} total\n\n"
            f"Uncertainty Statistics:\n"
            f"  Mean: {result['mean_uncertainty_pct']:.2f}%\n"
            f"  Median: {result['uncertainty_statistics']['median']:.2f}%\n"
            f"  Min: {result['min_uncertainty_pct']:.2f}%\n"
            f"  Max: {result['max_uncertainty_pct']:.2f}%\n"
            f"  Std Dev: {result['uncertainty_statistics']['std']:.2f}%\n"
            f"  25th Percentile: {result['uncertainty_statistics']['q25']:.2f}%\n"
            f"  75th Percentile: {result['uncertainty_statistics']['q75']:.2f}%\n\n"
        )
        
        n_high = len(result['high_uncertainty_regions'])
        if n_high > 0:
            output += f"⚠ High Uncertainty Regions Detected: {n_high}\n\n"
            output += "Top High-Uncertainty Regions (>10%):\n"
            for i, region in enumerate(result['high_uncertainty_regions'][:5], 1):
                output += (
                    f"  {i}. Angle={region['angle']:.1f}°, Velocity={region['velocity']:.1f} m/s"
                    f" → {region['uncertainty_pct']:.1f}% uncertainty\n"
                )
            output += "\n💡 Use suggest_simulations tool to get recommendations"
        else:
            output += "✓ All regions within acceptable uncertainty bounds\n"
        
        output += f"\n⚡ Processing Time: {processing_time:.2f} ms"
        
        return [TextContent(type="text", text=output)]
        
    except Exception as e:
        return [TextContent(type="text", text=f"❌ Error generating heatmap: {str(e)}")]


async def suggest_simulations_tool(args: Dict[str, Any]) -> list[TextContent]:
    """Suggest additional simulations to reduce uncertainty."""
    start_time = time.perf_counter()
    
    uncertainty_analysis = args["uncertainty_analysis"]
    threshold = args.get("threshold")
    industry = args.get("industry", "general")
    max_suggestions = args.get("max_suggestions", 10)
    
    uq = get_uncertainty_quantifier()
    
    try:
        suggestions = uq.suggest_simulations(
            uncertainty_analysis,
            threshold,
            industry
        )
        
        processing_time = (time.perf_counter() - start_time) * 1000
        
        # Limit to max_suggestions
        suggestions = suggestions[:max_suggestions]
        
        # Add to history
        _analysis_history.append({
            "tool": "suggest_simulations",
            "timestamp": datetime.now().isoformat(),
            "processing_time_ms": processing_time,
            "n_suggestions": len(suggestions)
        })
        
        # Format output
        if not suggestions:
            output = (
                f"✅ No Additional Simulations Needed\n\n"
                f"All regions are within acceptable uncertainty bounds.\n"
                f"Current predictions are sufficiently confident for {industry} applications."
            )
        else:
            # Determine effective threshold
            if threshold is None:
                threshold = UncertaintyQuantifier.UNCERTAINTY_THRESHOLDS.get(industry, 0.15) * 100
            
            output = (
                f"📋 Simulation Recommendations\n\n"
                f"Industry: {industry.capitalize()}\n"
                f"Uncertainty Threshold: {threshold:.1f}%\n"
                f"Suggestions: {len(suggestions)}\n\n"
                f"{'='*70}\n\n"
            )
            
            for i, suggestion in enumerate(suggestions, 1):
                priority = suggestion['priority']
                params = suggestion['parameters']
                current = suggestion['current_uncertainty_pct']
                target = suggestion['target_uncertainty_pct']
                n_sims = suggestion['estimated_simulations_needed']
                
                # Priority badge
                if priority >= 75:
                    badge = "🔴 CRITICAL"
                elif priority >= 50:
                    badge = "🟠 HIGH"
                elif priority >= 25:
                    badge = "🟡 MEDIUM"
                else:
                    badge = "🟢 LOW"
                
                output += (
                    f"{i}. {badge} Priority (Score: {priority:.0f}/100)\n\n"
                    f"   Parameters:\n"
                    f"     Angle: {params['angle']:.1f}°\n"
                    f"     Velocity: {params['velocity']:.1f} m/s\n\n"
                    f"   Uncertainty:\n"
                    f"     Current: {current:.1f}%\n"
                    f"     Target: {target:.1f}%\n"
                    f"     Reduction Needed: {suggestion['uncertainty_reduction_needed']:.1f}%\n\n"
                    f"   Recommendation:\n"
                    f"     Run ~{n_sims} additional simulation(s) at these parameters\n\n"
                    f"   Rationale:\n"
                    f"     {suggestion['rationale']}\n\n"
                    f"{'-'*70}\n\n"
                )
        
        output += f"⚡ Processing Time: {processing_time:.2f} ms"
        
        return [TextContent(type="text", text=output)]
        
    except Exception as e:
        return [TextContent(type="text", text=f"❌ Error suggesting simulations: {str(e)}")]


async def update_confidence_tool(args: Dict[str, Any]) -> list[TextContent]:
    """Show how additional data reduces uncertainty."""
    start_time = time.perf_counter()
    
    baseline_uncertainty = args["baseline_uncertainty"]
    n_new_simulations = args["n_new_simulations"]
    
    uq = get_uncertainty_quantifier()
    
    try:
        result = uq.update_confidence(
            baseline_uncertainty,
            n_new_simulations
        )
        
        processing_time = (time.perf_counter() - start_time) * 1000
        
        # Add to history
        _analysis_history.append({
            "tool": "update_confidence",
            "timestamp": datetime.now().isoformat(),
            "processing_time_ms": processing_time,
            "result": result
        })
        
        # Format output
        baseline = result['baseline']
        updated = result['updated']
        improvement = result['improvement']
        
        output = (
            f"✅ Confidence Updated with New Simulations\n\n"
            f"Simulations Added: {improvement['simulations_added']}\n\n"
            f"BEFORE (Baseline):\n"
            f"  Total Uncertainty: ±{baseline['total_uncertainty']:.4f}\n"
            f"  Relative: {baseline['relative_uncertainty_pct']:.2f}%\n"
            f"  Model Uncertainty: ±{baseline['model_uncertainty']:.4f}\n\n"
            f"AFTER (Updated):\n"
            f"  Total Uncertainty: ±{updated['total_uncertainty']:.4f}\n"
            f"  Relative: {updated['relative_uncertainty_pct']:.2f}%\n"
            f"  Model Uncertainty: ±{updated['model_uncertainty']:.4f}\n\n"
            f"{'='*70}\n\n"
            f"IMPROVEMENT:\n"
            f"  Absolute Reduction: {improvement['absolute_reduction']:.4f}\n"
            f"  Relative Reduction: {improvement['relative_reduction_pct']:.2f} percentage points\n"
            f"  Overall Improvement: {improvement['improvement_pct']:.1f}%\n\n"
        )
        
        # Visualization of improvement
        baseline_pct = baseline['relative_uncertainty_pct']
        updated_pct = updated['relative_uncertainty_pct']
        
        baseline_bar = '█' * int(baseline_pct / 2)
        updated_bar = '█' * int(updated_pct / 2)
        
        output += (
            f"Uncertainty Visualization:\n"
            f"  Before:  {baseline_bar} {baseline_pct:.1f}%\n"
            f"  After:   {updated_bar} {updated_pct:.1f}%\n\n"
        )
        
        output += (
            f"Analysis:\n"
            f"  {result['analysis']}\n\n"
        )
        
        output += f"⚡ Processing Time: {processing_time:.2f} ms"
        
        return [TextContent(type="text", text=output)]
        
    except Exception as e:
        return [TextContent(type="text", text=f"❌ Error updating confidence: {str(e)}")]


async def main():
    """Main entry point for the MCP server."""
    print("Initializing Uncertainty Analysis MCP Server...")
    print("Ready to quantify uncertainty and suggest active learning!")
    
    # Run the server
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


def run():
    """Run the server (for script entry point)."""
    asyncio.run(main())


if __name__ == "__main__":
    run()
