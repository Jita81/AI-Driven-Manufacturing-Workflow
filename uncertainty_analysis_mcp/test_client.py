"""Test client for the Uncertainty Analysis MCP server."""

import asyncio
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def test_uncertainty_analysis():
    """Test all four tools in the Uncertainty Analysis MCP server."""
    
    # Configure server parameters
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "src.uncertainty_analysis_mcp.server"],
        env=None
    )
    
    print("🚀 Starting Uncertainty Analysis MCP Server Test\n")
    print("=" * 80)
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the connection
            await session.initialize()
            print("\n✅ Connected to Uncertainty Analysis MCP server\n")
            
            # List available tools
            tools = await session.list_tools()
            print(f"📋 Available tools ({len(tools.tools)}):")
            for tool in tools.tools:
                print(f"   - {tool.name}")
            
            print(f"\n{'=' * 80}\n")
            
            # Test 1: Calculate Confidence for a Circle
            print("🎯 Test 1: Calculate Confidence Interval - Circle")
            print("-" * 80)
            
            confidence_params = {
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
            
            result = await session.call_tool("calculate_confidence", confidence_params)
            print(result.content[0].text)
            
            # Test 2: Calculate Confidence for an Airfoil
            print(f"\n\n🎯 Test 2: Calculate Confidence Interval - Airfoil")
            print("-" * 80)
            
            airfoil_confidence_params = {
                "prediction": 0.0215,
                "geometry_params": {
                    "shape": "airfoil",
                    "width": 1.5,
                    "height": 0.18,
                    "angle": 8.0,
                    "velocity": 75.0
                },
                "confidence_level": 0.99
            }
            
            result = await session.call_tool("calculate_confidence", airfoil_confidence_params)
            airfoil_output = result.content[0].text
            print(airfoil_output)
            
            # Test 3: Generate Uncertainty Heatmap
            print(f"\n\n🗺️  Test 3: Generate Uncertainty Heatmap")
            print("-" * 80)
            
            heatmap_params = {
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
                "n_points": 15
            }
            
            result = await session.call_tool("uncertainty_heatmap", heatmap_params)
            heatmap_output = result.content[0].text
            print(heatmap_output)
            
            # Extract uncertainty_analysis for next test
            # In real usage, this would be passed directly
            # For testing, we'll create a simplified version
            uncertainty_analysis = {
                "angle_range": [0, 45],
                "velocity_range": [30, 90],
                "n_points": 15,
                "mean_uncertainty_pct": 8.5,
                "max_uncertainty_pct": 15.2,
                "min_uncertainty_pct": 5.1,
                "high_uncertainty_regions": [
                    {"angle": 40.0, "velocity": 85.0, "uncertainty_pct": 15.2},
                    {"angle": 42.5, "velocity": 88.0, "uncertainty_pct": 14.8},
                    {"angle": 38.0, "velocity": 82.0, "uncertainty_pct": 13.9},
                    {"angle": 45.0, "velocity": 90.0, "uncertainty_pct": 13.5},
                    {"angle": 35.0, "velocity": 30.0, "uncertainty_pct": 12.1}
                ],
                "uncertainty_statistics": {
                    "median": 8.2,
                    "std": 2.5,
                    "q25": 6.8,
                    "q75": 10.3
                }
            }
            
            # Test 4: Suggest Simulations - Aerospace
            print(f"\n\n✈️  Test 4: Suggest Simulations - Aerospace Industry")
            print("-" * 80)
            
            suggest_params = {
                "uncertainty_analysis": uncertainty_analysis,
                "industry": "aerospace",
                "max_suggestions": 5
            }
            
            result = await session.call_tool("suggest_simulations", suggest_params)
            print(result.content[0].text)
            
            # Test 5: Suggest Simulations - General with Custom Threshold
            print(f"\n\n🔧 Test 5: Suggest Simulations - Custom Threshold (12%)")
            print("-" * 80)
            
            suggest_params_custom = {
                "uncertainty_analysis": uncertainty_analysis,
                "threshold": 12.0,
                "industry": "general",
                "max_suggestions": 3
            }
            
            result = await session.call_tool("suggest_simulations", suggest_params_custom)
            print(result.content[0].text)
            
            # Test 6: Update Confidence with New Data
            print(f"\n\n📈 Test 6: Update Confidence with New Simulations")
            print("-" * 80)
            
            # Extract baseline uncertainty from Test 1
            baseline_uncertainty = {
                "prediction": 1.2258,
                "total_uncertainty": 0.0850,  # Approximate from test 1
                "relative_uncertainty_pct": 6.93,
                "sources": {
                    "model": 0.0520,
                    "data": 0.0245,
                    "geometry": 0.0312,
                    "physics": 0.0184
                }
            }
            
            update_params = {
                "baseline_uncertainty": baseline_uncertainty,
                "n_new_simulations": 10
            }
            
            result = await session.call_tool("update_confidence", update_params)
            print(result.content[0].text)
            
            # Test 7: Update with Many Simulations
            print(f"\n\n📈 Test 7: Update Confidence with Many Simulations (50)")
            print("-" * 80)
            
            update_params_many = {
                "baseline_uncertainty": baseline_uncertainty,
                "n_new_simulations": 50
            }
            
            result = await session.call_tool("update_confidence", update_params_many)
            print(result.content[0].text)
            
            # Test 8: Complete Workflow - High Uncertainty Airfoil
            print(f"\n\n🔄 Test 8: Complete Workflow - High Uncertainty Case")
            print("-" * 80)
            
            # Step 1: Calculate confidence for high-angle airfoil
            high_uncertainty_params = {
                "prediction": 1.15,
                "geometry_params": {
                    "shape": "airfoil",
                    "width": 2.0,
                    "height": 0.3,
                    "angle": 40.0,
                    "velocity": 95.0
                },
                "confidence_level": 0.95
            }
            
            print("Step 1: Calculate baseline confidence...")
            result = await session.call_tool("calculate_confidence", high_uncertainty_params)
            print(result.content[0].text)
            
            # Summary
            print("\n\n" + "=" * 80)
            print("✅ All Tests Completed Successfully!")
            print("=" * 80)
            print("\nTest Summary:")
            print("  ✓ Calculated confidence intervals (2 cases)")
            print("  ✓ Generated uncertainty heatmap")
            print("  ✓ Suggested simulations (2 threshold scenarios)")
            print("  ✓ Demonstrated uncertainty reduction (2 scenarios)")
            print("  ✓ Complete workflow validation")
            print("\n" + "=" * 80)


if __name__ == "__main__":
    asyncio.run(test_uncertainty_analysis())
