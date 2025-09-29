"""Customer onboarding simulation engine."""

import random
from typing import Dict, Any, List, Tuple
from datetime import datetime, timedelta
import numpy as np


class CustomerSimulator:
    """Simulate customer adoption and onboarding journey."""
    
    # Customer type templates
    CUSTOMER_TYPES = {
        "aerospace_enterprise": {
            "size": "large",
            "technical_maturity": "high",
            "risk_tolerance": "low",
            "budget_tier": "enterprise",
            "team_size_range": (10, 50),
            "decision_speed": "slow",
            "success_probability": 0.75
        },
        "automotive_tier1": {
            "size": "large",
            "technical_maturity": "medium",
            "risk_tolerance": "medium",
            "budget_tier": "enterprise",
            "team_size_range": (8, 30),
            "decision_speed": "medium",
            "success_probability": 0.70
        },
        "startup_aerospace": {
            "size": "small",
            "technical_maturity": "high",
            "risk_tolerance": "high",
            "budget_tier": "startup",
            "team_size_range": (2, 10),
            "decision_speed": "fast",
            "success_probability": 0.65
        },
        "consulting_firm": {
            "size": "medium",
            "technical_maturity": "medium",
            "risk_tolerance": "medium",
            "budget_tier": "professional",
            "team_size_range": (5, 20),
            "decision_speed": "medium",
            "success_probability": 0.60
        },
        "research_institution": {
            "size": "medium",
            "technical_maturity": "high",
            "risk_tolerance": "high",
            "budget_tier": "academic",
            "team_size_range": (3, 15),
            "decision_speed": "slow",
            "success_probability": 0.55
        }
    }
    
    # Onboarding phases
    PHASES = {
        "trial": {
            "duration_weeks": (1, 4),
            "typical_duration": 2,
            "milestones": ["first_login", "first_analysis", "share_results"],
            "challenges": ["learning_curve", "data_preparation", "result_validation"]
        },
        "integration": {
            "duration_weeks": (4, 12),
            "typical_duration": 8,
            "milestones": ["workflow_integration", "team_training", "process_documentation"],
            "challenges": ["legacy_systems", "organizational_resistance", "resource_allocation"]
        },
        "production": {
            "duration_weeks": (8, 24),
            "typical_duration": 16,
            "milestones": ["first_production_use", "scale_to_team", "regulatory_approval"],
            "challenges": ["performance_at_scale", "data_governance", "compliance_requirements"]
        },
        "optimization": {
            "duration_weeks": (12, float('inf')),
            "typical_duration": 24,
            "milestones": ["advanced_features", "process_optimization", "expansion"],
            "challenges": ["feature_complexity", "change_management", "roi_justification"]
        }
    }
    
    def __init__(self, seed: int = 42):
        """Initialize customer simulator."""
        self.random_state = random.Random(seed)
        np.random.seed(seed)
    
    def create_customer_profile(
        self,
        customer_type: str = None,
        company_size: str = None,
        industry: str = None,
        technical_maturity: str = None
    ) -> Dict[str, Any]:
        """
        Generate realistic customer profile.
        
        Args:
            customer_type: Predefined type or None for custom
            company_size: "small", "medium", "large"
            industry: Industry vertical
            technical_maturity: "low", "medium", "high"
            
        Returns:
            Customer profile with success factors
        """
        # Use template or create custom
        if customer_type and customer_type in self.CUSTOMER_TYPES:
            template = self.CUSTOMER_TYPES[customer_type].copy()
            profile = {
                "customer_type": customer_type,
                "company_name": f"{customer_type.replace('_', ' ').title()} Corp",
                **template
            }
        else:
            # Custom profile
            profile = {
                "customer_type": "custom",
                "company_name": "Custom Company",
                "size": company_size or "medium",
                "technical_maturity": technical_maturity or "medium",
                "risk_tolerance": "medium",
                "budget_tier": "professional",
                "team_size_range": (5, 15),
                "decision_speed": "medium",
                "success_probability": 0.65
            }
        
        # Add dynamic factors
        team_size = self.random_state.randint(*profile["team_size_range"])
        
        profile.update({
            "customer_id": self._generate_id(),
            "team_size": team_size,
            "industry": industry or self._infer_industry(customer_type),
            "start_date": datetime.now().isoformat(),
            "current_phase": "trial",
            "current_week": 0,
            "milestones_achieved": [],
            "challenges_encountered": [],
            "success_factors": self._calculate_success_factors(profile, team_size),
            "risk_factors": self._calculate_risk_factors(profile)
        })
        
        return profile
    
    def _generate_id(self) -> str:
        """Generate unique customer ID."""
        return f"CUST-{self.random_state.randint(1000, 9999)}"
    
    def _infer_industry(self, customer_type: str) -> str:
        """Infer industry from customer type."""
        if not customer_type:
            return "general"
        if "aerospace" in customer_type:
            return "aerospace"
        if "automotive" in customer_type:
            return "automotive"
        if "consulting" in customer_type:
            return "consulting"
        if "research" in customer_type:
            return "research"
        return "general"
    
    def _calculate_success_factors(self, profile: Dict, team_size: int) -> Dict[str, float]:
        """Calculate success factor scores (0-1)."""
        factors = {}
        
        # Team size factor
        if team_size >= 10:
            factors["team_size"] = 0.9
        elif team_size >= 5:
            factors["team_size"] = 0.7
        else:
            factors["team_size"] = 0.5
        
        # Technical maturity
        maturity_scores = {"high": 0.9, "medium": 0.7, "low": 0.4}
        factors["technical_capability"] = maturity_scores.get(profile["technical_maturity"], 0.6)
        
        # Executive sponsorship (random but influenced by size)
        if profile["size"] == "large":
            factors["executive_sponsorship"] = self.random_state.uniform(0.7, 0.95)
        elif profile["size"] == "medium":
            factors["executive_sponsorship"] = self.random_state.uniform(0.5, 0.85)
        else:
            factors["executive_sponsorship"] = self.random_state.uniform(0.3, 0.75)
        
        # Budget adequacy
        budget_scores = {"enterprise": 0.9, "professional": 0.7, "startup": 0.6, "academic": 0.5}
        factors["budget_adequacy"] = budget_scores.get(profile["budget_tier"], 0.6)
        
        # Decision agility
        speed_scores = {"fast": 0.9, "medium": 0.7, "slow": 0.5}
        factors["decision_agility"] = speed_scores.get(profile["decision_speed"], 0.7)
        
        return factors
    
    def _calculate_risk_factors(self, profile: Dict) -> List[str]:
        """Identify risk factors."""
        risks = []
        
        if profile["size"] == "large" and profile["decision_speed"] == "slow":
            risks.append("slow_decision_making")
        
        if profile["technical_maturity"] == "low":
            risks.append("limited_technical_expertise")
        
        if profile["risk_tolerance"] == "low":
            risks.append("conservative_adoption")
        
        if profile["budget_tier"] in ["startup", "academic"]:
            risks.append("budget_constraints")
        
        team_size = profile.get("team_size", 5)
        if team_size < 3:
            risks.append("insufficient_team_size")
        
        return risks if risks else ["none_identified"]
    
    def simulate_onboarding_phase(
        self,
        customer_profile: Dict[str, Any],
        phase: str,
        current_week: int
    ) -> Dict[str, Any]:
        """
        Simulate progress through an onboarding phase.
        
        Args:
            customer_profile: Customer profile dict
            phase: Phase name ("trial", "integration", "production", "optimization")
            current_week: Current week number in overall onboarding
            
        Returns:
            Phase status with completion, blockers, and next steps
        """
        if phase not in self.PHASES:
            raise ValueError(f"Invalid phase: {phase}")
        
        phase_config = self.PHASES[phase]
        
        # Calculate phase-specific week (0-indexed within phase)
        phase_weeks = {
            "trial": 0,
            "integration": 4,
            "production": 16,
            "optimization": 40
        }
        phase_start_week = phase_weeks.get(phase, 0)
        week_in_phase = max(0, current_week - phase_start_week)
        
        # Calculate completion based on success factors
        success_factors = customer_profile.get("success_factors", {})
        avg_success_factor = np.mean(list(success_factors.values()))
        
        # Base completion rate
        typical_duration = phase_config["typical_duration"]
        base_completion = min(100, (week_in_phase / typical_duration) * 100)
        
        # Adjust by success factors
        completion_multiplier = 0.5 + (avg_success_factor * 0.5)  # 0.5-1.0
        adjusted_completion = base_completion * completion_multiplier
        
        # Add some randomness
        adjusted_completion += self.random_state.gauss(0, 5)
        completion_pct = max(0, min(100, adjusted_completion))
        
        # Determine milestones achieved
        milestones = phase_config["milestones"]
        milestones_achieved = []
        for i, milestone in enumerate(milestones):
            milestone_threshold = ((i + 1) / len(milestones)) * 100
            if completion_pct >= milestone_threshold:
                milestones_achieved.append(milestone)
        
        # Simulate challenges/blockers
        challenges = []
        if completion_pct < 30:
            # Early challenges
            if self.random_state.random() < 0.3:
                challenges.append(self.random_state.choice(phase_config["challenges"]))
        elif completion_pct < 70:
            # Mid-phase challenges
            if self.random_state.random() < 0.2:
                challenges.append(self.random_state.choice(phase_config["challenges"]))
        
        # Check for risk factors causing additional blockers
        risk_factors = customer_profile.get("risk_factors", [])
        if len(risk_factors) > 2 and self.random_state.random() < 0.15:
            challenges.append("organizational_complexity")
        
        # Determine status
        if completion_pct >= 100:
            status = "completed"
            next_phase = self._get_next_phase(phase)
        elif completion_pct >= 70:
            status = "on_track"
            next_phase = None
        elif completion_pct >= 40:
            status = "progressing"
            next_phase = None
        else:
            status = "at_risk"
            next_phase = None
        
        # Calculate estimated completion
        if completion_pct < 100:
            weeks_remaining = int((100 - completion_pct) / (completion_pct / max(week_in_phase, 1)))
            estimated_completion_week = current_week + weeks_remaining
        else:
            estimated_completion_week = current_week
        
        return {
            "phase": phase,
            "current_week": current_week,
            "week_in_phase": week_in_phase,
            "completion_pct": round(completion_pct, 1),
            "status": status,
            "milestones_achieved": milestones_achieved,
            "milestones_remaining": [m for m in milestones if m not in milestones_achieved],
            "challenges": challenges if challenges else ["none"],
            "estimated_completion_week": estimated_completion_week,
            "next_phase": next_phase,
            "success_probability": round(avg_success_factor, 2)
        }
    
    def _get_next_phase(self, current_phase: str) -> str:
        """Get the next phase in the onboarding journey."""
        phase_order = ["trial", "integration", "production", "optimization"]
        try:
            current_index = phase_order.index(current_phase)
            if current_index < len(phase_order) - 1:
                return phase_order[current_index + 1]
        except ValueError:
            pass
        return None
    
    def calculate_time_to_value(
        self,
        customer_profile: Dict[str, Any],
        success_criteria: Dict[str, str] = None
    ) -> Dict[str, Any]:
        """
        Calculate time to achieve value milestones.
        
        Args:
            customer_profile: Customer profile
            success_criteria: Optional custom success definitions
            
        Returns:
            Time estimates for various value milestones
        """
        success_factors = customer_profile.get("success_factors", {})
        avg_success_factor = np.mean(list(success_factors.values()))
        
        # Base timelines (weeks)
        base_timelines = {
            "first_value": 3,        # First successful analysis
            "workflow_integration": 12,  # Integrated into workflow
            "production_deployment": 24,  # In production use
            "roi_positive": 36,      # Positive ROI achieved
            "full_adoption": 52      # Company-wide adoption
        }
        
        # Adjust by success factors
        adjusted_timelines = {}
        for milestone, base_weeks in base_timelines.items():
            # Success factor reduces time (high factor = faster)
            time_multiplier = 2.0 - avg_success_factor  # Range: 1.0-1.5
            
            # Company size affects time
            size_multipliers = {"small": 0.7, "medium": 1.0, "large": 1.3}
            size_mult = size_multipliers.get(customer_profile.get("size", "medium"), 1.0)
            
            # Technical maturity affects time
            maturity_multipliers = {"high": 0.8, "medium": 1.0, "low": 1.4}
            maturity_mult = maturity_multipliers.get(
                customer_profile.get("technical_maturity", "medium"), 1.0
            )
            
            adjusted_weeks = base_weeks * time_multiplier * size_mult * maturity_mult
            
            # Add some variation
            variation = self.random_state.gauss(0, adjusted_weeks * 0.1)
            final_weeks = max(1, adjusted_weeks + variation)
            
            adjusted_timelines[milestone] = {
                "weeks": round(final_weeks, 1),
                "confidence": round(avg_success_factor, 2)
            }
        
        # Calculate ROI metrics
        # Assume $500K annual value from AI Platform
        annual_value = 500000
        # Assume typical enterprise license cost
        cost_tiers = {
            "enterprise": 150000,
            "professional": 75000,
            "startup": 30000,
            "academic": 20000
        }
        annual_cost = cost_tiers.get(customer_profile.get("budget_tier", "professional"), 75000)
        
        roi_positive_weeks = adjusted_timelines["roi_positive"]["weeks"]
        
        return {
            "customer_id": customer_profile.get("customer_id"),
            "time_to_milestones": adjusted_timelines,
            "roi_analysis": {
                "annual_value_estimate": annual_value,
                "annual_cost": annual_cost,
                "net_annual_value": annual_value - annual_cost,
                "roi_percentage": round(((annual_value - annual_cost) / annual_cost) * 100, 1),
                "payback_period_weeks": round(roi_positive_weeks, 1)
            },
            "success_factors": success_factors,
            "recommendations": self._generate_recommendations(customer_profile, adjusted_timelines)
        }
    
    def _generate_recommendations(
        self,
        customer_profile: Dict[str, Any],
        timelines: Dict[str, Any]
    ) -> List[str]:
        """Generate recommendations to improve time-to-value."""
        recommendations = []
        
        success_factors = customer_profile.get("success_factors", {})
        
        if success_factors.get("team_size", 1) < 0.7:
            recommendations.append("Consider expanding team size for faster adoption")
        
        if success_factors.get("technical_capability", 1) < 0.7:
            recommendations.append("Invest in training to improve technical capabilities")
        
        if success_factors.get("executive_sponsorship", 1) < 0.7:
            recommendations.append("Secure stronger executive sponsorship")
        
        if success_factors.get("decision_agility", 1) < 0.7:
            recommendations.append("Streamline decision-making processes")
        
        first_value_weeks = timelines.get("first_value", {}).get("weeks", 0)
        if first_value_weeks > 5:
            recommendations.append("Focus on quick wins to demonstrate value early")
        
        if not recommendations:
            recommendations.append("Strong profile - maintain current trajectory")
        
        return recommendations
    
    def analyze_success_factors(
        self,
        completed_onboardings: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Analyze patterns in completed onboarding journeys.
        
        Args:
            completed_onboardings: List of customer journeys with outcomes
            
        Returns:
            Success factor analysis and recommendations
        """
        if not completed_onboardings:
            return {"error": "No onboarding data provided"}
        
        # Separate successful from unsuccessful
        successful = [c for c in completed_onboardings if c.get("outcome") == "success"]
        unsuccessful = [c for c in completed_onboardings if c.get("outcome") != "success"]
        
        success_rate = len(successful) / len(completed_onboardings) if completed_onboardings else 0
        
        # Analyze success factors
        factor_analysis = {}
        
        if successful:
            # Average success factors for successful customers
            all_factors = {}
            for customer in successful:
                factors = customer.get("success_factors", {})
                for factor, value in factors.items():
                    if factor not in all_factors:
                        all_factors[factor] = []
                    all_factors[factor].append(value)
            
            factor_analysis["successful_averages"] = {
                factor: round(np.mean(values), 2)
                for factor, values in all_factors.items()
            }
        
        if unsuccessful:
            # Average for unsuccessful
            all_factors = {}
            for customer in unsuccessful:
                factors = customer.get("success_factors", {})
                for factor, value in factors.items():
                    if factor not in all_factors:
                        all_factors[factor] = []
                    all_factors[factor].append(value)
            
            factor_analysis["unsuccessful_averages"] = {
                factor: round(np.mean(values), 2)
                for factor, values in all_factors.items()
            }
        
        # Identify key differentiators
        differentiators = []
        if "successful_averages" in factor_analysis and "unsuccessful_averages" in factor_analysis:
            for factor in factor_analysis["successful_averages"]:
                if factor in factor_analysis["unsuccessful_averages"]:
                    diff = factor_analysis["successful_averages"][factor] - factor_analysis["unsuccessful_averages"][factor]
                    if abs(diff) > 0.15:  # Significant difference
                        differentiators.append({
                            "factor": factor,
                            "difference": round(diff, 2),
                            "impact": "high" if abs(diff) > 0.25 else "medium"
                        })
        
        # Calculate average time-to-value for successful
        avg_time_to_value = None
        if successful:
            times = [c.get("time_to_value_weeks", 0) for c in successful if c.get("time_to_value_weeks")]
            if times:
                avg_time_to_value = round(np.mean(times), 1)
        
        # Identify failure modes
        failure_modes = {}
        for customer in unsuccessful:
            reason = customer.get("failure_reason", "unknown")
            failure_modes[reason] = failure_modes.get(reason, 0) + 1
        
        return {
            "total_customers": len(completed_onboardings),
            "successful_count": len(successful),
            "unsuccessful_count": len(unsuccessful),
            "success_rate": round(success_rate * 100, 1),
            "factor_analysis": factor_analysis,
            "key_differentiators": sorted(differentiators, key=lambda x: abs(x["difference"]), reverse=True),
            "average_time_to_value_weeks": avg_time_to_value,
            "failure_modes": failure_modes,
            "recommendations": self._generate_portfolio_recommendations(
                success_rate, differentiators, failure_modes
            )
        }
    
    def _generate_portfolio_recommendations(
        self,
        success_rate: float,
        differentiators: List[Dict],
        failure_modes: Dict
    ) -> List[str]:
        """Generate recommendations based on portfolio analysis."""
        recommendations = []
        
        if success_rate < 0.6:
            recommendations.append("Success rate below target - review onboarding process")
        elif success_rate > 0.8:
            recommendations.append("Strong success rate - consider scaling best practices")
        
        if differentiators:
            top_factor = differentiators[0]["factor"]
            recommendations.append(f"Focus on improving '{top_factor}' - highest correlation with success")
        
        if failure_modes:
            top_failure = max(failure_modes.items(), key=lambda x: x[1])[0]
            recommendations.append(f"Address '{top_failure}' - most common failure mode")
        
        return recommendations


if __name__ == "__main__":
    # Test the simulator
    sim = CustomerSimulator()
    
    # Test profile creation
    profile = sim.create_customer_profile(customer_type="aerospace_enterprise")
    print(f"Customer: {profile['customer_id']}")
    print(f"Type: {profile['customer_type']}")
    print(f"Team Size: {profile['team_size']}")
    print(f"Success Factors: {profile['success_factors']}")
    print(f"Risk Factors: {profile['risk_factors']}")
    
    # Test phase simulation
    print("\n" + "="*60)
    print("Phase Simulation:")
    phase_result = sim.simulate_onboarding_phase(profile, "trial", 2)
    print(f"Week 2 - {phase_result['phase'].title()}: {phase_result['completion_pct']}% complete")
    print(f"Status: {phase_result['status']}")
    print(f"Milestones: {phase_result['milestones_achieved']}")
    
    # Test time-to-value
    print("\n" + "="*60)
    print("Time to Value:")
    ttv = sim.calculate_time_to_value(profile)
    for milestone, data in ttv['time_to_milestones'].items():
        print(f"  {milestone}: {data['weeks']} weeks")
