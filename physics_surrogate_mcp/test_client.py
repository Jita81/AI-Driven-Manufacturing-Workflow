"""Test client for the Physics Surrogate MCP server."""

import asyncio
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def test_mcp_server():
    """Test all three tools in the MCP server."""
    
    # Configure server parameters
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "src.physics_surrogate_mcp.server"],
        env=None
    )
    
    print("🚀 Starting Physics Surrogate MCP Server Test\n")
    print("=" * 60)
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the connection
            await session.initialize()
            print("\n✅ Connected to MCP server\n")
            
            # List available tools
            tools = await session.list_tools()
            print(f"📋 Available tools ({len(tools.tools)}):")
            for tool in tools.tools:
                print(f"   - {tool.name}: {tool.description[:60]}...")
            
            # Test parameters
            test_shape = "circle"
            test_params = {
                "shape": test_shape,
                "width": 1.0,
                "height": 1.0,
                "angle": 15.0,
                "velocity": 50.0
            }
            
            print(f"\n{'=' * 60}")
            print("📊 Test Parameters:")
            print(f"   Shape: {test_params['shape']}")
            print(f"   Dimensions: {test_params['width']}m × {test_params['height']}m")
            print(f"   Angle: {test_params['angle']}°")
            print(f"   Velocity: {test_params['velocity']} m/s")
            print("=" * 60)
            
            # Test 1: predict_airflow
            print("\n\n🔬 Test 1: ML Airflow Prediction")
            print("-" * 60)
            result = await session.call_tool("predict_airflow", test_params)
            for content in result.content:
                print(content.text)
            
            # Test 2: simulate_traditional_cfd
            print("\n\n⚙️  Test 2: Traditional CFD Simulation")
            print("-" * 60)
            result = await session.call_tool("simulate_traditional_cfd", test_params)
            for content in result.content:
                print(content.text)
            
            # Test 3: compare_approaches
            print("\n\n📈 Test 3: Approach Comparison")
            print("-" * 60)
            result = await session.call_tool("compare_approaches", test_params)
            for content in result.content:
                print(content.text)
            
            # Test with different shapes
            print("\n\n" + "=" * 60)
            print("🔄 Testing Different Shapes")
            print("=" * 60)
            
            for shape in ["rectangle", "triangle"]:
                print(f"\n📐 Testing {shape}...")
                params = test_params.copy()
                params["shape"] = shape
                result = await session.call_tool("predict_airflow", params)
                for content in result.content:
                    # Print just the key results
                    lines = content.text.split('\n')
                    for line in lines:
                        if "Drag Coefficient:" in line or "Lift Coefficient:" in line or "Compute Time:" in line:
                            print(f"   {line.strip()}")
            
            print("\n" + "=" * 60)
            print("✅ All tests completed successfully!")
            print("=" * 60)


if __name__ == "__main__":
    asyncio.run(test_mcp_server())

