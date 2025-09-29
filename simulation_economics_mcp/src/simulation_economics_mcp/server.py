"""
Simulation Economics MCP Server

Provides economic analysis tools for comparing traditional simulation
with AI-powered simulation platform.
"""

from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
from mcp.types import Resource, Tool, TextContent
import mcp.server.stdio
import logging
from typing import Any
from .economics import SimulationEconomics

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create economics engine
economics_engine = SimulationEconomics()

# Initialize MCP server
server = Server("simulation-economics-mcp")


@server.list_tools()
async def handle_list_tools() -> list[Tool]:
    """List available economic analysis tools."""
    return [
        Tool(
            name="calculate_traditional_costs",
            description="Calculate costs for traditional CFD simulation approach",
            inputSchema={
                "type": "object",
                "properties": {
                    "simulations": {
                        "type": "number",
                        "description": "Number of simulations required"
                    },
                    "timeline_months": {
                        "type": "number",
                        "description": "Project timeline in months"
                    },
                    "engineer_count": {
                        "type": "number",
                        "description": "Number of engineers on project"
                    },
                    "complexity": {
                        "type": "string",
                        "enum": ["low", "medium", "high"],
                        "description": "Simulation complexity level"
                    }
                },
                "required": ["simulations", "timeline_months", "engineer_count", "complexity"]
            }
        ),
        Tool(
            name="calculate_physicsx_costs",
            description="Calculate costs for AI platform simulation approach",
            inputSchema={
                "type": "object",
                "properties": {
                    "simulations": {
                        "type": "number",
                        "description": "Number of simulations required"
                    },
                    "timeline_months": {
                        "type": "number",
                        "description": "Project timeline in months"
                    },
                    "engineer_count": {
                        "type": "number",
                        "description": "Number of engineers on project"
                    },
                    "complexity": {
                        "type": "string",
                        "enum": ["low", "medium", "high"],
                        "description": "Simulation complexity level"
                    },
                    "adoption_phase": {
                        "type": "string",
                        "enum": ["trial", "early", "mature"],
                        "description": "physicsx adoption phase"
                    }
                },
                "required": ["simulations", "timeline_months", "engineer_count", "complexity", "adoption_phase"]
            }
        ),
        Tool(
            name="calculate_roi_analysis",
            description="Perform comprehensive ROI analysis comparing both approaches",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_params": {
                        "type": "object",
                        "properties": {
                            "simulations": {"type": "number"},
                            "timeline_months": {"type": "number"},
                            "engineer_count": {"type": "number"},
                            "complexity": {
                                "type": "string",
                                "enum": ["low", "medium", "high"]
                            },
                            "designs_to_explore": {"type": "number"}
                        },
                        "required": ["simulations", "timeline_months", "engineer_count", "complexity"]
                    },
                    "adoption_phase": {
                        "type": "string",
                        "enum": ["trial", "early", "mature"],
                        "default": "mature"
                    },
                    "discount_rate": {
                        "type": "number",
                        "description": "Annual discount rate for NPV calculation",
                        "default": 0.1
                    }
                },
                "required": ["project_params"]
            }
        ),
        Tool(
            name="sensitivity_analysis",
            description="Analyze how key variables impact ROI",
            inputSchema={
                "type": "object",
                "properties": {
                    "base_params": {
                        "type": "object",
                        "properties": {
                            "simulations": {"type": "number"},
                            "timeline_months": {"type": "number"},
                            "engineer_count": {"type": "number"},
                            "complexity": {
                                "type": "string",
                                "enum": ["low", "medium", "high"]
                            }
                        },
                        "required": ["simulations", "timeline_months", "engineer_count", "complexity"]
                    },
                    "variables": {
                        "type": "array",
                        "items": {
                            "type": "string",
                            "enum": ["simulations", "engineer_count", "timeline_months", "complexity"]
                        },
                        "description": "Variables to analyze",
                        "default": ["simulations", "engineer_count"]
                    },
                    "variation_range": {
                        "type": "number",
                        "description": "Percentage variation for sensitivity (e.g., 0.3 for ±30%)",
                        "default": 0.3
                    }
                },
                "required": ["base_params"]
            }
        )
    ]


@server.call_tool()
async def handle_call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
    """Handle tool execution requests."""
    
    if name == "calculate_traditional_costs":
        result = economics_engine.calculate_traditional_costs(
            simulations=arguments["simulations"],
            timeline_months=arguments["timeline_months"],
            engineer_count=arguments["engineer_count"],
            complexity=arguments["complexity"]
        )
        
        output = format_cost_breakdown(result, "Traditional CFD Simulation")
        return [TextContent(type="text", text=output)]
    
    elif name == "calculate_physicsx_costs":
        result = economics_engine.calculate_physicsx_costs(
            simulations=arguments["simulations"],
            timeline_months=arguments["timeline_months"],
            engineer_count=arguments["engineer_count"],
            complexity=arguments["complexity"],
            adoption_phase=arguments["adoption_phase"]
        )
        
        output = format_cost_breakdown(result, "physicsx Simulation")
        return [TextContent(type="text", text=output)]
    
    elif name == "calculate_roi_analysis":
        project_params = arguments["project_params"]
        adoption_phase = arguments.get("adoption_phase", "mature")
        discount_rate = arguments.get("discount_rate", 0.1)
        
        result = economics_engine.calculate_roi_analysis(
            project_params=project_params,
            adoption_phase=adoption_phase,
            discount_rate=discount_rate
        )
        
        output = format_roi_analysis(result)
        return [TextContent(type="text", text=output)]
    
    elif name == "sensitivity_analysis":
        base_params = arguments["base_params"]
        variables = arguments.get("variables", ["simulations", "engineer_count"])
        variation_range = arguments.get("variation_range", 0.3)
        
        result = economics_engine.sensitivity_analysis(
            base_params=base_params,
            variables=variables,
            variation_range=variation_range
        )
        
        output = format_sensitivity_analysis(result)
        return [TextContent(type="text", text=output)]
    
    else:
        raise ValueError(f"Unknown tool: {name}")


def format_cost_breakdown(result: dict, title: str) -> str:
    """Format cost breakdown results."""
    output = [
        f"💰 {title} - Cost Breakdown\n",
        f"Project Parameters:",
        f"  Simulations: {result['parameters']['simulations']:,}",
        f"  Timeline: {result['parameters']['timeline_months']} months",
        f"  Engineers: {result['parameters']['engineer_count']}",
        f"  Complexity: {result['parameters']['complexity'].title()}\n",
        f"Cost Components:"
    ]
    
    for component, cost in result['breakdown'].items():
        output.append(f"  {component}: ${cost:,.2f}")
    
    output.extend([
        f"\n💵 Total Project Cost: ${result['total_cost']:,.2f}",
        f"⏱️  Time per Simulation: {result['time_per_simulation']:.2f} hours",
        f"📊 Cost per Simulation: ${result['cost_per_simulation']:,.2f}\n"
    ])
    
    return "\n".join(output)


def format_roi_analysis(result: dict) -> str:
    """Format ROI analysis results."""
    output = [
        "📈 ROI Analysis - AI Platform vs Traditional CFD\n",
        "=" * 60,
        "\n💰 Cost Comparison:",
        f"  Traditional CFD Total: ${result['traditional']['total_cost']:,.2f}",
        f"  AI Platform Total: ${result['AI Platform']['total_cost']:,.2f}",
        f"  💚 Cost Savings: ${result['cost_savings']:,.2f} ({result['cost_reduction_percent']:.1f}%)\n",
        "⏱️  Time Comparison:",
        f"  Traditional CFD: {result['traditional']['time_per_simulation']:.2f} hrs/sim",
        f"  AI Platform: {result['AI Platform']['time_per_simulation']:.2f} hrs/sim",
        f"  ⚡ Speed Improvement: {result['time_savings_factor']:.1f}x faster\n",
        "📊 ROI Metrics:",
        f"  ROI: {result['roi_percent']:.1f}%",
        f"  Payback Period: {result['payback_months']:.1f} months",
        f"  NPV: ${result['npv']:,.2f}",
        f"  IRR: {result['irr_percent']:.1f}%\n"
    ]
    
    # Add value summary
    if result.get('additional_value'):
        output.extend([
            "🎁 Additional Value:",
            f"  Designs Explored: {result['additional_value']['designs_enabled']:,}",
            f"  Time Saved: {result['additional_value']['time_saved_months']:.1f} months",
            f"  Innovation Value: ${result['additional_value']['innovation_value']:,.2f}\n"
        ])
    
    # Assessment
    roi = result['roi_percent']
    if roi > 300:
        assessment = "🌟 Outstanding - Exceptional value proposition"
    elif roi > 150:
        assessment = "✅ Excellent - Strong business case"
    elif roi > 50:
        assessment = "👍 Good - Solid investment"
    else:
        assessment = "⚠️  Modest - Consider factors carefully"
    
    output.append(f"Assessment: {assessment}\n")
    
    return "\n".join(output)


def format_sensitivity_analysis(result: dict) -> str:
    """Format sensitivity analysis results."""
    output = [
        "📊 Sensitivity Analysis - ROI Drivers\n",
        "=" * 60,
        f"\nBase Case ROI: {result['base_roi']:.1f}%\n",
        "Variable Impact on ROI:\n"
    ]
    
    for var_name, analysis in result['sensitivities'].items():
        output.extend([
            f"\n{var_name.replace('_', ' ').title()}:",
            f"  Range: {analysis['low_value']} → {analysis['high_value']}",
            f"  ROI Range: {analysis['low_roi']:.1f}% → {analysis['high_roi']:.1f}%",
            f"  Impact: {analysis['impact_percent']:.1f}% change"
        ])
        
        # Visual bar
        impact = abs(analysis['impact_percent'])
        bar_length = int(impact / 10)
        bar = "█" * bar_length
        output.append(f"  Sensitivity: {bar} ({impact:.1f}%)")
    
    output.extend([
        f"\n\n🎯 Key Insights:",
        f"  Most Sensitive: {result['most_sensitive_variable']}",
        f"  Least Sensitive: {result['least_sensitive_variable']}\n"
    ])
    
    return "\n".join(output)


async def main():
    """Run the MCP server."""
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="simulation-economics-mcp",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={}
                )
            )
        )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
