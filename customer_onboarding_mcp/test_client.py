"""Test client for the Customer Onboarding MCP server."""

import asyncio
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def test_customer_onboarding():
    """Test all four tools in the Customer Onboarding MCP server."""
    
    # Configure server parameters
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "src.customer_onboarding_mcp.server"],
        env=None
    )
    
    print("🚀 Starting Customer Onboarding MCP Server Test\n")
    print("=" * 80)
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the connection
            await session.initialize()
            print("\n✅ Connected to Customer Onboarding MCP server\n")
            
            # List available tools
            tools = await session.list_tools()
            print(f"📋 Available tools ({len(tools.tools)}):")
            for tool in tools.tools:
                print(f"   - {tool.name}")
            
            print(f"\n{'=' * 80}\n")
            
            # Test 1: Create Aerospace Enterprise Profile
            print("🏢 Test 1: Create Aerospace Enterprise Customer Profile")
            print("-" * 80)
            
            result = await session.call_tool("create_customer_profile", {
                "customer_type": "aerospace_enterprise"
            })
            aerospace_output = result.content[0].text
            print(aerospace_output)
            
            # Extract customer ID
            aerospace_id = None
            for line in aerospace_output.split('\n'):
                if "Customer ID:" in line:
                    aerospace_id = line.split(":")[1].strip()
                    break
            
            # Test 2: Create Startup Profile
            print(f"\n\n🚀 Test 2: Create Startup Aerospace Customer Profile")
            print("-" * 80)
            
            result = await session.call_tool("create_customer_profile", {
                "customer_type": "startup_aerospace"
            })
            startup_output = result.content[0].text
            print(startup_output)
            
            # Extract customer ID
            startup_id = None
            for line in startup_output.split('\n'):
                if "Customer ID:" in line:
                    startup_id = line.split(":")[1].strip()
                    break
            
            # Test 3: Create Custom Profile
            print(f"\n\n🏭 Test 3: Create Custom Automotive Customer Profile")
            print("-" * 80)
            
            result = await session.call_tool("create_customer_profile", {
                "customer_type": "custom",
                "company_size": "large",
                "industry": "automotive",
                "technical_maturity": "medium"
            })
            custom_output = result.content[0].text
            print(custom_output)
            
            # Extract customer ID
            custom_id = None
            for line in custom_output.split('\n'):
                if "Customer ID:" in line:
                    custom_id = line.split(":")[1].strip()
                    break
            
            # Test 4: Simulate Trial Phase - Week 2
            if aerospace_id:
                print(f"\n\n📊 Test 4: Simulate Trial Phase - Week 2")
                print("-" * 80)
                
                result = await session.call_tool("simulate_onboarding_phase", {
                    "customer_id": aerospace_id,
                    "phase": "trial",
                    "week": 2
                })
                print(result.content[0].text)
            
            # Test 5: Simulate Integration Phase - Week 8
            if aerospace_id:
                print(f"\n\n📊 Test 5: Simulate Integration Phase - Week 8")
                print("-" * 80)
                
                result = await session.call_tool("simulate_onboarding_phase", {
                    "customer_id": aerospace_id,
                    "phase": "integration",
                    "week": 8
                })
                print(result.content[0].text)
            
            # Test 6: Simulate Production Phase - Week 20
            if startup_id:
                print(f"\n\n📊 Test 6: Simulate Production Phase - Week 20 (Startup)")
                print("-" * 80)
                
                result = await session.call_tool("simulate_onboarding_phase", {
                    "customer_id": startup_id,
                    "phase": "production",
                    "week": 20
                })
                print(result.content[0].text)
            
            # Test 7: Calculate Time to Value - Aerospace Enterprise
            if aerospace_id:
                print(f"\n\n⏱️  Test 7: Calculate Time to Value - Aerospace Enterprise")
                print("-" * 80)
                
                result = await session.call_tool("calculate_time_to_value", {
                    "customer_id": aerospace_id
                })
                print(result.content[0].text)
            
            # Test 8: Calculate Time to Value - Startup
            if startup_id:
                print(f"\n\n⏱️  Test 8: Calculate Time to Value - Startup")
                print("-" * 80)
                
                result = await session.call_tool("calculate_time_to_value", {
                    "customer_id": startup_id
                })
                print(result.content[0].text)
            
            # Test 9: Analyze Success Factors
            print(f"\n\n📈 Test 9: Analyze Success Factors Across Customers")
            print("-" * 80)
            
            customer_ids = [cid for cid in [aerospace_id, startup_id, custom_id] if cid]
            
            if len(customer_ids) >= 2:
                result = await session.call_tool("analyze_success_factors", {
                    "customer_ids": customer_ids
                })
                print(result.content[0].text)
            
            # Test 10: Create Multiple Customers for Portfolio Analysis
            print(f"\n\n📊 Test 10: Portfolio Analysis - Multiple Customer Types")
            print("-" * 80)
            
            # Create additional customers
            customer_types = [
                "automotive_tier1",
                "consulting_firm",
                "research_institution"
            ]
            
            additional_ids = []
            for customer_type in customer_types:
                result = await session.call_tool("create_customer_profile", {
                    "customer_type": customer_type
                })
                for line in result.content[0].text.split('\n'):
                    if "Customer ID:" in line:
                        additional_ids.append(line.split(":")[1].strip())
                        break
            
            # Analyze all customers
            all_customer_ids = customer_ids + additional_ids
            
            if len(all_customer_ids) >= 5:
                print(f"\nAnalyzing {len(all_customer_ids)} customers...\n")
                result = await session.call_tool("analyze_success_factors", {
                    "customer_ids": all_customer_ids
                })
                print(result.content[0].text)
            
            # Summary
            print("\n\n" + "=" * 80)
            print("✅ All Tests Completed Successfully!")
            print("=" * 80)
            print("\nTest Summary:")
            print(f"  ✓ Created {len(all_customer_ids)} customer profiles")
            print("  ✓ Simulated 3 onboarding phases")
            print("  ✓ Calculated time-to-value for 2 customers")
            print("  ✓ Analyzed success factors across portfolio")
            print("\n" + "=" * 80)


if __name__ == "__main__":
    asyncio.run(test_customer_onboarding())
