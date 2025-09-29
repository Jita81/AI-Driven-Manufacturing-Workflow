"""MCP server for customer onboarding simulation."""

import asyncio
import time
from typing import Any, Dict, List
from datetime import datetime

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from .simulation import CustomerSimulator


# Initialize the MCP server
app = Server("customer-onboarding-mcp")

# Global instances
_simulator: CustomerSimulator | None = None
_customer_database: Dict[str, Dict[str, Any]] = {}
_onboarding_history: List[Dict[str, Any]] = []


def get_simulator() -> CustomerSimulator:
    """Get or initialize the customer simulator."""
    global _simulator
    if _simulator is None:
        _simulator = CustomerSimulator(seed=42)
    return _simulator


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available MCP tools."""
    return [
        Tool(
            name="create_customer_profile",
            description=(
                "Generate a realistic customer profile for AI Platform adoption. "
                "Creates customer with success factors, risk assessment, and characteristics "
                "based on company type (aerospace_enterprise, automotive_tier1, startup_aerospace, "
                "consulting_firm, research_institution) or custom parameters."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "customer_type": {
                        "type": "string",
                        "enum": [
                            "aerospace_enterprise",
                            "automotive_tier1",
                            "startup_aerospace",
                            "consulting_firm",
                            "research_institution",
                            "custom"
                        ],
                        "description": "Predefined customer type or 'custom'"
                    },
                    "company_size": {
                        "type": "string",
                        "enum": ["small", "medium", "large"],
                        "description": "Company size (for custom profiles)"
                    },
                    "industry": {
                        "type": "string",
                        "description": "Industry vertical (e.g., aerospace, automotive, consulting)"
                    },
                    "technical_maturity": {
                        "type": "string",
                        "enum": ["low", "medium", "high"],
                        "description": "Technical team maturity level"
                    }
                },
                "required": []
            }
        ),
        Tool(
            name="simulate_onboarding_phase",
            description=(
                "Simulate customer progress through a specific onboarding phase. "
                "Shows completion percentage, milestones achieved, challenges encountered, "
                "and estimated timeline. Phases: trial (weeks 1-4), integration (weeks 5-12), "
                "production (weeks 13-24), optimization (weeks 25+)."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "customer_id": {
                        "type": "string",
                        "description": "Customer ID from create_customer_profile"
                    },
                    "phase": {
                        "type": "string",
                        "enum": ["trial", "integration", "production", "optimization"],
                        "description": "Onboarding phase to simulate"
                    },
                    "week": {
                        "type": "integer",
                        "description": "Current week number in overall onboarding (starting from 0)",
                        "minimum": 0,
                        "maximum": 104
                    }
                },
                "required": ["customer_id", "phase", "week"]
            }
        ),
        Tool(
            name="calculate_time_to_value",
            description=(
                "Calculate estimated time to achieve various value milestones for a customer. "
                "Provides week estimates for: first value, workflow integration, production "
                "deployment, ROI positive, and full adoption. Includes ROI analysis and "
                "recommendations for faster adoption."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "customer_id": {
                        "type": "string",
                        "description": "Customer ID from create_customer_profile"
                    },
                    "success_criteria": {
                        "type": "object",
                        "description": "Optional custom success criteria definitions"
                    }
                },
                "required": ["customer_id"]
            }
        ),
        Tool(
            name="analyze_success_factors",
            description=(
                "Analyze patterns across multiple customer onboarding journeys. "
                "Identifies key success factors, failure modes, and provides recommendations. "
                "Requires multiple completed customer journeys for meaningful analysis."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "customer_ids": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of customer IDs to analyze",
                        "minItems": 2
                    },
                    "include_outcomes": {
                        "type": "boolean",
                        "description": "Whether customer outcomes are included in profiles",
                        "default": True
                    }
                },
                "required": ["customer_ids"]
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool calls."""
    
    if name == "create_customer_profile":
        return await create_customer_profile_tool(arguments)
    elif name == "simulate_onboarding_phase":
        return await simulate_onboarding_phase_tool(arguments)
    elif name == "calculate_time_to_value":
        return await calculate_time_to_value_tool(arguments)
    elif name == "analyze_success_factors":
        return await analyze_success_factors_tool(arguments)
    else:
        raise ValueError(f"Unknown tool: {name}")


async def create_customer_profile_tool(args: Dict[str, Any]) -> list[TextContent]:
    """Create a customer profile."""
    start_time = time.perf_counter()
    
    customer_type = args.get("customer_type")
    company_size = args.get("company_size")
    industry = args.get("industry")
    technical_maturity = args.get("technical_maturity")
    
    sim = get_simulator()
    
    try:
        profile = sim.create_customer_profile(
            customer_type=customer_type if customer_type != "custom" else None,
            company_size=company_size,
            industry=industry,
            technical_maturity=technical_maturity
        )
        
        processing_time = (time.perf_counter() - start_time) * 1000
        
        # Store in database
        _customer_database[profile["customer_id"]] = profile
        
        # Format output
        output = (
            f"✅ Customer Profile Created\n\n"
            f"Customer ID: {profile['customer_id']}\n"
            f"Company: {profile['company_name']}\n"
            f"Type: {profile['customer_type'].replace('_', ' ').title()}\n\n"
            f"Characteristics:\n"
            f"  Size: {profile['size'].capitalize()}\n"
            f"  Industry: {profile['industry'].capitalize()}\n"
            f"  Team Size: {profile['team_size']} engineers\n"
            f"  Technical Maturity: {profile['technical_maturity'].capitalize()}\n"
            f"  Risk Tolerance: {profile['risk_tolerance'].capitalize()}\n"
            f"  Decision Speed: {profile['decision_speed'].capitalize()}\n\n"
            f"Success Factors (0-1 scale):\n"
        )
        
        for factor, score in profile['success_factors'].items():
            bar = '█' * int(score * 10)
            output += f"  {factor.replace('_', ' ').title()}: {score:.2f} {bar}\n"
        
        avg_factor = sum(profile['success_factors'].values()) / len(profile['success_factors'])
        
        output += f"\nOverall Success Score: {avg_factor:.2f}\n"
        
        if avg_factor >= 0.8:
            output += "  Assessment: ⭐ Excellent - High probability of success\n"
        elif avg_factor >= 0.7:
            output += "  Assessment: ✓ Good - Strong success indicators\n"
        elif avg_factor >= 0.6:
            output += "  Assessment: ○ Moderate - Requires attention to risk factors\n"
        else:
            output += "  Assessment: ⚠ Challenging - Significant risks present\n"
        
        output += f"\nRisk Factors:\n"
        for risk in profile['risk_factors']:
            output += f"  • {risk.replace('_', ' ').title()}\n"
        
        output += f"\n⚡ Processing Time: {processing_time:.2f} ms\n"
        output += f"\n💡 Use customer_id '{profile['customer_id']}' for onboarding simulation"
        
        return [TextContent(type="text", text=output)]
        
    except Exception as e:
        return [TextContent(type="text", text=f"❌ Error creating profile: {str(e)}")]


async def simulate_onboarding_phase_tool(args: Dict[str, Any]) -> list[TextContent]:
    """Simulate an onboarding phase."""
    start_time = time.perf_counter()
    
    customer_id = args["customer_id"]
    phase = args["phase"]
    week = args["week"]
    
    # Get customer profile
    if customer_id not in _customer_database:
        return [TextContent(
            type="text",
            text=f"❌ Customer '{customer_id}' not found. Create profile first."
        )]
    
    profile = _customer_database[customer_id]
    sim = get_simulator()
    
    try:
        result = sim.simulate_onboarding_phase(profile, phase, week)
        
        processing_time = (time.perf_counter() - start_time) * 1000
        
        # Store in history
        _onboarding_history.append({
            "customer_id": customer_id,
            "phase": phase,
            "week": week,
            "result": result,
            "timestamp": datetime.now().isoformat()
        })
        
        # Format output
        status_emoji = {
            "completed": "✅",
            "on_track": "🟢",
            "progressing": "🟡",
            "at_risk": "🔴"
        }
        
        output = (
            f"📊 Onboarding Phase Simulation\n\n"
            f"Customer: {profile['company_name']} ({customer_id})\n"
            f"Phase: {result['phase'].title()}\n"
            f"Week: {result['current_week']} (Week {result['week_in_phase']} in phase)\n\n"
            f"Progress:\n"
            f"  Completion: {result['completion_pct']}%\n"
        )
        
        # Progress bar
        progress_bars = int(result['completion_pct'] / 5)
        progress_bar = '█' * progress_bars + '░' * (20 - progress_bars)
        output += f"  {progress_bar}\n\n"
        
        output += (
            f"  Status: {status_emoji.get(result['status'], '○')} {result['status'].replace('_', ' ').upper()}\n"
            f"  Success Probability: {result['success_probability']:.0%}\n\n"
        )
        
        if result['milestones_achieved']:
            output += "Milestones Achieved:\n"
            for milestone in result['milestones_achieved']:
                output += f"  ✓ {milestone.replace('_', ' ').title()}\n"
            output += "\n"
        
        if result['milestones_remaining']:
            output += "Milestones Remaining:\n"
            for milestone in result['milestones_remaining']:
                output += f"  ○ {milestone.replace('_', ' ').title()}\n"
            output += "\n"
        
        if result['challenges'] and result['challenges'][0] != "none":
            output += "Challenges:\n"
            for challenge in result['challenges']:
                output += f"  ⚠ {challenge.replace('_', ' ').title()}\n"
            output += "\n"
        
        output += f"Estimated Completion: Week {result['estimated_completion_week']}\n"
        
        if result['next_phase']:
            output += f"Next Phase: {result['next_phase'].title()}\n"
        
        output += f"\n⚡ Processing Time: {processing_time:.2f} ms"
        
        return [TextContent(type="text", text=output)]
        
    except Exception as e:
        return [TextContent(type="text", text=f"❌ Error simulating phase: {str(e)}")]


async def calculate_time_to_value_tool(args: Dict[str, Any]) -> list[TextContent]:
    """Calculate time to value."""
    start_time = time.perf_counter()
    
    customer_id = args["customer_id"]
    success_criteria = args.get("success_criteria")
    
    # Get customer profile
    if customer_id not in _customer_database:
        return [TextContent(
            type="text",
            text=f"❌ Customer '{customer_id}' not found. Create profile first."
        )]
    
    profile = _customer_database[customer_id]
    sim = get_simulator()
    
    try:
        result = sim.calculate_time_to_value(profile, success_criteria)
        
        processing_time = (time.perf_counter() - start_time) * 1000
        
        # Format output
        output = (
            f"📈 Time to Value Analysis\n\n"
            f"Customer: {profile['company_name']} ({customer_id})\n"
            f"Profile: {profile['customer_type'].replace('_', ' ').title()}\n\n"
            f"{'=' * 70}\n"
            f"  VALUE MILESTONES\n"
            f"{'=' * 70}\n\n"
        )
        
        milestones = result['time_to_milestones']
        for milestone, data in milestones.items():
            weeks = data['weeks']
            confidence = data['confidence']
            
            # Timeline visualization
            timeline_weeks = min(int(weeks), 50)
            timeline = '─' * timeline_weeks + '●'
            
            output += f"{milestone.replace('_', ' ').title()}:\n"
            output += f"  {timeline}\n"
            output += f"  {weeks:.1f} weeks (Confidence: {confidence:.0%})\n\n"
        
        # ROI Analysis
        roi = result['roi_analysis']
        output += f"{'=' * 70}\n"
        output += f"  ROI ANALYSIS\n"
        output += f"{'=' * 70}\n\n"
        output += f"Annual Value: ${roi['annual_value_estimate']:,}\n"
        output += f"Annual Cost: ${roi['annual_cost']:,}\n"
        output += f"Net Annual Value: ${roi['net_annual_value']:,}\n"
        output += f"ROI: {roi['roi_percentage']}%\n"
        output += f"Payback Period: {roi['payback_period_weeks']:.1f} weeks\n\n"
        
        # Recommendations
        if result['recommendations']:
            output += f"{'=' * 70}\n"
            output += f"  RECOMMENDATIONS\n"
            output += f"{'=' * 70}\n\n"
            for i, rec in enumerate(result['recommendations'], 1):
                output += f"{i}. {rec}\n"
            output += "\n"
        
        output += f"⚡ Processing Time: {processing_time:.2f} ms"
        
        return [TextContent(type="text", text=output)]
        
    except Exception as e:
        return [TextContent(type="text", text=f"❌ Error calculating time to value: {str(e)}")]


async def analyze_success_factors_tool(args: Dict[str, Any]) -> list[TextContent]:
    """Analyze success factors across customers."""
    start_time = time.perf_counter()
    
    customer_ids = args["customer_ids"]
    
    # Get customer profiles
    profiles = []
    for customer_id in customer_ids:
        if customer_id in _customer_database:
            profile = _customer_database[customer_id].copy()
            # For analysis, we need to add outcome
            # In a real system, this would be tracked over time
            # For demo, we'll simulate based on success factors
            avg_factor = sum(profile['success_factors'].values()) / len(profile['success_factors'])
            if avg_factor >= 0.7:
                profile['outcome'] = 'success'
                profile['time_to_value_weeks'] = 20 + (1 - avg_factor) * 30
            else:
                profile['outcome'] = 'challenged' if avg_factor >= 0.5 else 'failed'
                profile['failure_reason'] = profile['risk_factors'][0] if profile['risk_factors'] else 'unknown'
            
            profiles.append(profile)
    
    if len(profiles) < 2:
        return [TextContent(
            type="text",
            text="❌ Need at least 2 customer profiles for analysis"
        )]
    
    sim = get_simulator()
    
    try:
        result = sim.analyze_success_factors(profiles)
        
        processing_time = (time.perf_counter() - start_time) * 1000
        
        # Format output
        output = (
            f"📊 Success Factor Analysis\n\n"
            f"{'=' * 70}\n"
            f"  PORTFOLIO OVERVIEW\n"
            f"{'=' * 70}\n\n"
            f"Total Customers Analyzed: {result['total_customers']}\n"
            f"Successful: {result['successful_count']}\n"
            f"Unsuccessful: {result['unsuccessful_count']}\n"
            f"Success Rate: {result['success_rate']}%\n\n"
        )
        
        # Success rate visualization
        success_bars = int(result['success_rate'] / 5)
        output += f"Success Rate: {'█' * success_bars}{'░' * (20 - success_bars)} {result['success_rate']}%\n\n"
        
        if result.get('average_time_to_value_weeks'):
            output += f"Average Time to Value: {result['average_time_to_value_weeks']:.1f} weeks\n\n"
        
        # Factor analysis
        if 'factor_analysis' in result:
            output += f"{'=' * 70}\n"
            output += f"  SUCCESS FACTOR COMPARISON\n"
            output += f"{'=' * 70}\n\n"
            
            factor_analysis = result['factor_analysis']
            
            if 'successful_averages' in factor_analysis:
                output += "Successful Customers (Averages):\n"
                for factor, value in factor_analysis['successful_averages'].items():
                    bar = '█' * int(value * 10)
                    output += f"  {factor.replace('_', ' ').title()}: {value:.2f} {bar}\n"
                output += "\n"
            
            if 'unsuccessful_averages' in factor_analysis:
                output += "Unsuccessful Customers (Averages):\n"
                for factor, value in factor_analysis['unsuccessful_averages'].items():
                    bar = '█' * int(value * 10)
                    output += f"  {factor.replace('_', ' ').title()}: {value:.2f} {bar}\n"
                output += "\n"
        
        # Key differentiators
        if result.get('key_differentiators'):
            output += f"{'=' * 70}\n"
            output += f"  KEY SUCCESS DIFFERENTIATORS\n"
            output += f"{'=' * 70}\n\n"
            
            for diff in result['key_differentiators'][:3]:  # Top 3
                impact_emoji = "🔴" if diff['impact'] == "high" else "🟡"
                output += (
                    f"{impact_emoji} {diff['factor'].replace('_', ' ').title()}\n"
                    f"   Difference: {diff['difference']:+.2f}\n"
                    f"   Impact: {diff['impact'].upper()}\n\n"
                )
        
        # Failure modes
        if result.get('failure_modes') and result['failure_modes']:
            output += f"{'=' * 70}\n"
            output += f"  FAILURE MODES\n"
            output += f"{'=' * 70}\n\n"
            
            for mode, count in sorted(result['failure_modes'].items(), key=lambda x: x[1], reverse=True):
                output += f"  • {mode.replace('_', ' ').title()}: {count} occurrences\n"
            output += "\n"
        
        # Recommendations
        if result.get('recommendations'):
            output += f"{'=' * 70}\n"
            output += f"  RECOMMENDATIONS\n"
            output += f"{'=' * 70}\n\n"
            
            for i, rec in enumerate(result['recommendations'], 1):
                output += f"{i}. {rec}\n"
            output += "\n"
        
        output += f"⚡ Processing Time: {processing_time:.2f} ms"
        
        return [TextContent(type="text", text=output)]
        
    except Exception as e:
        return [TextContent(type="text", text=f"❌ Error analyzing success factors: {str(e)}")]


async def main():
    """Main entry point for the MCP server."""
    print("Initializing Customer Onboarding MCP Server...")
    print("Ready to simulate AI Platform customer adoption journeys!")
    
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
