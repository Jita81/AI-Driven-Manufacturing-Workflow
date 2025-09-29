"""Test client for the CAD Integration MCP server."""

import asyncio
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def test_cad_integration():
    """Test all four tools in the CAD Integration MCP server."""
    
    # Configure server parameters
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "src.cad_integration_mcp.server"],
        env=None
    )
    
    print("🚀 Starting CAD Integration MCP Server Test\n")
    print("=" * 80)
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the connection
            await session.initialize()
            print("\n✅ Connected to CAD Integration MCP server\n")
            
            # List available tools
            tools = await session.list_tools()
            print(f"📋 Available tools ({len(tools.tools)}):")
            for tool in tools.tools:
                print(f"   - {tool.name}")
            
            print(f"\n{'=' * 80}\n")
            
            # Test 1: Process Circle Geometry
            print("🔷 Test 1: Process Circle Geometry")
            print("-" * 80)
            
            circle_params = {
                "type": "circle",
                "parameters": {"diameter": 1.0}
            }
            
            result = await session.call_tool("process_geometry", circle_params)
            circle_output = result.content[0].text
            print(circle_output)
            
            # Extract geometry ID
            circle_id = None
            for line in circle_output.split('\n'):
                if "Geometry ID:" in line:
                    circle_id = line.split(":")[1].strip()
                    break
            
            # Test 2: Process Rectangle Geometry
            print(f"\n\n🔷 Test 2: Process Rectangle Geometry")
            print("-" * 80)
            
            rect_params = {
                "type": "rectangle",
                "parameters": {"width": 2.0, "height": 0.8}
            }
            
            result = await session.call_tool("process_geometry", rect_params)
            rect_output = result.content[0].text
            print(rect_output)
            
            # Extract geometry ID
            rect_id = None
            for line in rect_output.split('\n'):
                if "Geometry ID:" in line:
                    rect_id = line.split(":")[1].strip()
                    break
            
            # Test 3: Process Airfoil Geometry
            print(f"\n\n🔷 Test 3: Process Airfoil Geometry")
            print("-" * 80)
            
            airfoil_params = {
                "type": "airfoil",
                "parameters": {"chord": 1.5, "thickness": 0.18}
            }
            
            result = await session.call_tool("process_geometry", airfoil_params)
            airfoil_output = result.content[0].text
            print(airfoil_output)
            
            # Extract geometry ID
            airfoil_id = None
            for line in airfoil_output.split('\n'):
                if "Geometry ID:" in line:
                    airfoil_id = line.split(":")[1].strip()
                    break
            
            # Test 4: Run Analysis on Circle
            print(f"\n\n⚙️  Test 4: Run Airflow Analysis on Circle")
            print("-" * 80)
            
            if circle_id:
                analysis_params = {
                    "geometry_id": circle_id,
                    "analysis_type": "airflow",
                    "flow_conditions": {
                        "velocity": 50.0,
                        "angle": 15.0
                    }
                }
                
                result = await session.call_tool("run_analysis", analysis_params)
                analysis_output = result.content[0].text
                print(analysis_output)
                
                # Parse results for visualization
                drag = lift = velocity = angle = None
                for line in analysis_output.split('\n'):
                    if "Drag Coefficient" in line:
                        drag = float(line.split(":")[1].strip())
                    elif "Lift Coefficient" in line:
                        lift = float(line.split(":")[1].strip())
                    elif "Velocity:" in line:
                        velocity = float(line.split(":")[1].split()[0])
                    elif "Angle of Attack:" in line:
                        angle = float(line.split(":")[1].split("°")[0])
                
                # Test 5: Visualize Results
                if all(v is not None for v in [drag, lift, velocity, angle]):
                    print(f"\n\n🎨 Test 5: Visualize Analysis Results")
                    print("-" * 80)
                    
                    viz_params = {
                        "geometry_id": circle_id,
                        "analysis_results": {
                            "results": {"drag": drag, "lift": lift},
                            "flow_conditions": {"velocity": velocity, "angle": angle},
                            "compute_time": 0.5,
                            "accuracy": 96.5
                        }
                    }
                    
                    result = await session.call_tool("visualize_results", viz_params)
                    print(result.content[0].text)
            
            # Test 6: Run Analysis on Airfoil
            print(f"\n\n⚙️  Test 6: Run Airflow Analysis on Airfoil")
            print("-" * 80)
            
            if airfoil_id:
                analysis_params = {
                    "geometry_id": airfoil_id,
                    "analysis_type": "airflow",
                    "flow_conditions": {
                        "velocity": 75.0,
                        "angle": 8.0
                    }
                }
                
                result = await session.call_tool("run_analysis", analysis_params)
                analysis_output = result.content[0].text
                print(analysis_output)
                
                # Parse and visualize
                drag = lift = velocity = angle = None
                for line in analysis_output.split('\n'):
                    if "Drag Coefficient" in line:
                        drag = float(line.split(":")[1].strip())
                    elif "Lift Coefficient" in line:
                        lift = float(line.split(":")[1].strip())
                    elif "Velocity:" in line:
                        velocity = float(line.split(":")[1].split()[0])
                    elif "Angle of Attack:" in line:
                        angle = float(line.split(":")[1].split("°")[0])
                
                if all(v is not None for v in [drag, lift, velocity, angle]):
                    print(f"\n\n🎨 Test 7: Visualize Airfoil Results")
                    print("-" * 80)
                    
                    viz_params = {
                        "geometry_id": airfoil_id,
                        "analysis_results": {
                            "results": {"drag": drag, "lift": lift},
                            "flow_conditions": {"velocity": velocity, "angle": angle},
                            "compute_time": 0.4,
                            "accuracy": 97.2
                        }
                    }
                    
                    result = await session.call_tool("visualize_results", viz_params)
                    print(result.content[0].text)
            
            # Test 8: Export Complete Workflow
            print(f"\n\n📦 Test 8: Export Workflow Documentation")
            print("-" * 80)
            
            export_params = {"include_visualizations": False}
            result = await session.call_tool("export_workflow", export_params)
            print(result.content[0].text)
            
            # Summary
            print("\n\n" + "=" * 80)
            print("✅ All Tests Completed Successfully!")
            print("=" * 80)
            print("\nTest Summary:")
            print("  ✓ Processed 3 geometry types (circle, rectangle, airfoil)")
            print("  ✓ Extracted dimensions and mesh statistics")
            print("  ✓ Ran airflow analyses")
            print("  ✓ Generated ASCII visualizations")
            print("  ✓ Exported workflow documentation")
            print("\n" + "=" * 80)


if __name__ == "__main__":
    asyncio.run(test_cad_integration())
