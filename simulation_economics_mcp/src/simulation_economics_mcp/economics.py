"""Economic modeling for simulation ROI calculations."""

import numpy as np
from typing import Dict, Any, List, Tuple


class SimulationEconomics:
    """Calculate ROI for AI Platform vs traditional simulation approaches."""
    
    # Standard cost factors (annually)
    COST_FACTORS = {
        # Traditional CFD costs
        "traditional_cfd_license_per_seat": 50000,  # $/year
        "traditional_compute_cost_per_sim": 10,      # $ per simulation
        "traditional_sim_hours": 2.0,                 # hours per simulation
        "hpc_cluster_annual_cost": 200000,           # $/year (amortized)
        
        # AI Platform costs
        "physicsx_platform_cost": 100000,            # $/year
        "physicsx_cost_per_sim": 0.01,              # $ per AI simulation
        "physicsx_sim_hours": 0.001,                # hours per simulation (3.6 seconds)
        
        # Labor costs
        "engineer_hourly_rate": 100,                 # $/hour
        "manager_hourly_rate": 150,                  # $/hour
        
        # Integration/training costs (one-time)
        "physicsx_integration_cost": 50000,          # $ one-time
        "physicsx_training_cost": 20000,             # $ one-time
    }
    
    # Project types
    PROJECT_TYPES = {
        "aerospace_design": {
            "simulations": 1000,
            "complexity": "high",
            "timeline_months": 18,
            "engineer_count": 5,
            "iterations_per_design": 50,
            "designs_to_explore": 20
        },
        "automotive_optimization": {
            "simulations": 5000,
            "complexity": "medium",
            "timeline_months": 12,
            "engineer_count": 8,
            "iterations_per_design": 30,
            "designs_to_explore": 50
        },
        "startup_prototyping": {
            "simulations": 100,
            "complexity": "low",
            "timeline_months": 6,
            "engineer_count": 2,
            "iterations_per_design": 20,
            "designs_to_explore": 5
        },
        "research_exploration": {
            "simulations": 10000,
            "complexity": "high",
            "timeline_months": 24,
            "engineer_count": 3,
            "iterations_per_design": 100,
            "designs_to_explore": 100
        }
    }
    
    def __init__(self, cost_factors: Dict[str, float] = None):
        """
        Initialize economics calculator.
        
        Args:
            cost_factors: Optional custom cost factors (overrides defaults)
        """
        self.cost_factors = self.COST_FACTORS.copy()
        if cost_factors:
            self.cost_factors.update(cost_factors)
    
    def calculate_traditional_costs(
        self,
        project_params: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Calculate costs for traditional CFD simulation approach.
        
        Args:
            project_params: Project parameters (simulations, timeline, engineers, etc.)
            
        Returns:
            Detailed cost breakdown
        """
        # Extract parameters
        num_simulations = project_params.get("simulations", 1000)
        timeline_months = project_params.get("timeline_months", 12)
        engineer_count = project_params.get("engineer_count", 3)
        complexity = project_params.get("complexity", "medium")
        
        # Complexity multipliers
        complexity_multipliers = {"low": 0.8, "medium": 1.0, "high": 1.3}
        complexity_mult = complexity_multipliers.get(complexity, 1.0)
        
        # Software license costs
        license_cost = (
            self.cost_factors["traditional_cfd_license_per_seat"] *
            engineer_count *
            (timeline_months / 12)
        )
        
        # Compute costs
        compute_cost = (
            num_simulations *
            self.cost_factors["traditional_compute_cost_per_sim"] *
            complexity_mult
        )
        
        # HPC cluster costs (amortized)
        hpc_cost = (
            self.cost_factors["hpc_cluster_annual_cost"] *
            (timeline_months / 12)
        )
        
        # Engineer time costs
        sim_setup_hours = num_simulations * 0.5 * complexity_mult  # Setup time per sim
        sim_monitoring_hours = num_simulations * self.cost_factors["traditional_sim_hours"]
        post_processing_hours = num_simulations * 1.0 * complexity_mult
        
        total_engineer_hours = (
            sim_setup_hours +
            sim_monitoring_hours +
            post_processing_hours
        )
        
        engineer_cost = (
            total_engineer_hours *
            self.cost_factors["engineer_hourly_rate"]
        )
        
        # Management overhead (20% of engineer time)
        management_hours = total_engineer_hours * 0.2
        management_cost = (
            management_hours *
            self.cost_factors["manager_hourly_rate"]
        )
        
        # Opportunity cost from long simulation times
        # Assume 2% of revenue lost per month of delay
        delay_months = num_simulations * self.cost_factors["traditional_sim_hours"] / (160 * engineer_count)
        opportunity_cost = delay_months * 50000  # $50K per month of delay
        
        # Total costs
        total_cost = (
            license_cost +
            compute_cost +
            hpc_cost +
            engineer_cost +
            management_cost +
            opportunity_cost
        )
        
        return {
            "breakdown": {
                "software_licenses": round(license_cost, 2),
                "compute_costs": round(compute_cost, 2),
                "hpc_infrastructure": round(hpc_cost, 2),
                "engineer_labor": round(engineer_cost, 2),
                "management_overhead": round(management_cost, 2),
                "opportunity_costs": round(opportunity_cost, 2)
            },
            "hours": {
                "setup_hours": round(sim_setup_hours, 1),
                "simulation_hours": round(sim_monitoring_hours, 1),
                "post_processing_hours": round(post_processing_hours, 1),
                "total_engineer_hours": round(total_engineer_hours, 1),
                "management_hours": round(management_hours, 1)
            },
            "total_cost": round(total_cost, 2),
            "cost_per_simulation": round(total_cost / num_simulations, 2),
            "timeline_months": timeline_months,
            "effective_timeline_months": timeline_months + delay_months
        }
    
    def calculate_physicsx_costs(
        self,
        project_params: Dict[str, Any],
        adoption_phase: str = "mature"
    ) -> Dict[str, Any]:
        """
        Calculate costs for AI Platform simulation approach.
        
        Args:
            project_params: Project parameters
            adoption_phase: "initial", "growing", or "mature"
            
        Returns:
            Detailed cost breakdown
        """
        # Extract parameters
        num_simulations = project_params.get("simulations", 1000)
        timeline_months = project_params.get("timeline_months", 12)
        engineer_count = project_params.get("engineer_count", 3)
        complexity = project_params.get("complexity", "medium")
        
        # Adoption phase multipliers for efficiency
        adoption_multipliers = {
            "initial": 0.6,   # 60% efficiency while learning
            "growing": 0.85,  # 85% efficiency
            "mature": 1.0     # Full efficiency
        }
        efficiency = adoption_multipliers.get(adoption_phase, 1.0)
        
        # Platform costs
        platform_cost = (
            self.cost_factors["physicsx_platform_cost"] *
            (timeline_months / 12)
        )
        
        # Compute costs (much cheaper than traditional)
        compute_cost = (
            num_simulations *
            self.cost_factors["physicsx_cost_per_sim"]
        )
        
        # One-time integration costs (amortized over timeline)
        if adoption_phase == "initial":
            integration_cost = self.cost_factors["physicsx_integration_cost"]
            training_cost = self.cost_factors["physicsx_training_cost"]
        else:
            integration_cost = 0
            training_cost = 0
        
        # Engineer time costs (much less than traditional)
        sim_setup_hours = num_simulations * 0.05 * efficiency  # Much faster setup
        sim_monitoring_hours = num_simulations * self.cost_factors["physicsx_sim_hours"] * efficiency
        post_processing_hours = num_simulations * 0.1 * efficiency  # Automated post-processing
        
        total_engineer_hours = (
            sim_setup_hours +
            sim_monitoring_hours +
            post_processing_hours
        )
        
        engineer_cost = (
            total_engineer_hours *
            self.cost_factors["engineer_hourly_rate"]
        )
        
        # Management overhead (10% with AI Platform due to automation)
        management_hours = total_engineer_hours * 0.1
        management_cost = (
            management_hours *
            self.cost_factors["manager_hourly_rate"]
        )
        
        # Opportunity cost (much less due to speed)
        delay_months = num_simulations * self.cost_factors["physicsx_sim_hours"] / (160 * engineer_count)
        opportunity_cost = delay_months * 50000  # Same rate but much shorter delay
        
        # Total costs
        total_cost = (
            platform_cost +
            compute_cost +
            integration_cost +
            training_cost +
            engineer_cost +
            management_cost +
            opportunity_cost
        )
        
        return {
            "breakdown": {
                "platform_subscription": round(platform_cost, 2),
                "compute_costs": round(compute_cost, 2),
                "integration_costs": round(integration_cost, 2),
                "training_costs": round(training_cost, 2),
                "engineer_labor": round(engineer_cost, 2),
                "management_overhead": round(management_cost, 2),
                "opportunity_costs": round(opportunity_cost, 2)
            },
            "hours": {
                "setup_hours": round(sim_setup_hours, 1),
                "simulation_hours": round(sim_monitoring_hours, 1),
                "post_processing_hours": round(post_processing_hours, 1),
                "total_engineer_hours": round(total_engineer_hours, 1),
                "management_hours": round(management_hours, 1)
            },
            "total_cost": round(total_cost, 2),
            "cost_per_simulation": round(total_cost / num_simulations, 2),
            "timeline_months": timeline_months,
            "effective_timeline_months": timeline_months + delay_months,
            "adoption_phase": adoption_phase,
            "efficiency_factor": efficiency
        }
    
    def calculate_roi_analysis(
        self,
        traditional_costs: Dict[str, Any],
        physicsx_costs: Dict[str, Any],
        project_params: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Calculate comprehensive ROI analysis.
        
        Args:
            traditional_costs: Results from calculate_traditional_costs
            physicsx_costs: Results from calculate_physicsx_costs
            project_params: Project parameters
            
        Returns:
            ROI analysis with multiple metrics
        """
        trad_total = traditional_costs["total_cost"]
        phyx_total = physicsx_costs["total_cost"]
        
        # Cost savings
        cost_savings = trad_total - phyx_total
        savings_percentage = (cost_savings / trad_total * 100) if trad_total > 0 else 0
        
        # Time savings
        trad_timeline = traditional_costs["effective_timeline_months"]
        phyx_timeline = physicsx_costs["effective_timeline_months"]
        time_savings_months = trad_timeline - phyx_timeline
        time_savings_percentage = (time_savings_months / trad_timeline * 100) if trad_timeline > 0 else 0
        
        # Engineer productivity
        trad_hours = traditional_costs["hours"]["total_engineer_hours"]
        phyx_hours = physicsx_costs["hours"]["total_engineer_hours"]
        productivity_gain = (trad_hours - phyx_hours) / trad_hours * 100 if trad_hours > 0 else 0
        
        # Simulations per engineer-hour
        num_sims = project_params.get("simulations", 1000)
        trad_sim_rate = num_sims / trad_hours if trad_hours > 0 else 0
        phyx_sim_rate = num_sims / phyx_hours if phyx_hours > 0 else 0
        sim_rate_improvement = (phyx_sim_rate / trad_sim_rate) if trad_sim_rate > 0 else 0
        
        # ROI calculation
        # For initial investment, consider integration costs
        initial_investment = physicsx_costs["breakdown"].get("integration_costs", 0) + physicsx_costs["breakdown"].get("training_costs", 0)
        
        # Payback period (months)
        monthly_savings = cost_savings / project_params.get("timeline_months", 12)
        payback_months = (initial_investment / monthly_savings) if monthly_savings > 0 else float('inf')
        
        # ROI percentage
        roi_percentage = (cost_savings / phyx_total * 100) if phyx_total > 0 else 0
        
        # NPV calculation (assuming 10% discount rate)
        discount_rate = 0.10
        timeline_years = project_params.get("timeline_months", 12) / 12
        npv = cost_savings / ((1 + discount_rate) ** timeline_years)
        
        # Value from faster time-to-market
        # Assume $100K revenue per month earlier to market
        time_to_market_value = time_savings_months * 100000
        
        # Value from exploring more design space
        # AI Platform enables exploring 1000x more variants
        designs_explored_trad = project_params.get("designs_to_explore", 10)
        designs_explored_phyx = designs_explored_trad * 10  # Conservative 10x (could be 1000x)
        design_quality_value = (designs_explored_phyx - designs_explored_trad) * 5000  # $5K value per additional design
        
        # Total value created
        total_value = cost_savings + time_to_market_value + design_quality_value
        
        return {
            "cost_comparison": {
                "traditional_total": trad_total,
                "physicsx_total": phyx_total,
                "cost_savings": round(cost_savings, 2),
                "savings_percentage": round(savings_percentage, 1)
            },
            "time_comparison": {
                "traditional_months": round(trad_timeline, 1),
                "physicsx_months": round(phyx_timeline, 1),
                "time_savings_months": round(time_savings_months, 1),
                "time_savings_percentage": round(time_savings_percentage, 1)
            },
            "productivity": {
                "traditional_hours": round(trad_hours, 1),
                "physicsx_hours": round(phyx_hours, 1),
                "productivity_gain_pct": round(productivity_gain, 1),
                "simulations_per_hour_traditional": round(trad_sim_rate, 2),
                "simulations_per_hour_AI Platform": round(phyx_sim_rate, 2),
                "simulation_rate_improvement": round(sim_rate_improvement, 1)
            },
            "roi_metrics": {
                "initial_investment": round(initial_investment, 2),
                "payback_period_months": round(payback_months, 1) if payback_months != float('inf') else "N/A",
                "roi_percentage": round(roi_percentage, 1),
                "npv": round(npv, 2)
            },
            "value_creation": {
                "direct_cost_savings": round(cost_savings, 2),
                "time_to_market_value": round(time_to_market_value, 2),
                "design_quality_value": round(design_quality_value, 2),
                "total_value_created": round(total_value, 2)
            },
            "designs_explored": {
                "traditional": designs_explored_trad,
                "physicsx": designs_explored_phyx,
                "improvement_factor": designs_explored_phyx / designs_explored_trad
            }
        }
    
    def sensitivity_analysis(
        self,
        base_scenario: Dict[str, Any],
        variable_ranges: Dict[str, Tuple[float, float]]
    ) -> Dict[str, Any]:
        """
        Perform sensitivity analysis on key variables.
        
        Args:
            base_scenario: Base project parameters
            variable_ranges: Dict of {variable: (min, max)} to vary
            
        Returns:
            Sensitivity analysis results
        """
        # Default variable ranges if not provided
        default_ranges = {
            "simulations": (100, 10000),
            "engineer_count": (1, 10),
            "timeline_months": (3, 36),
            "engineer_hourly_rate": (75, 150)
        }
        
        if not variable_ranges:
            variable_ranges = default_ranges
        
        sensitivity_results = {}
        
        for variable, (min_val, max_val) in variable_ranges.items():
            # Test at min, base, and max values
            test_values = [
                min_val,
                base_scenario.get(variable, (min_val + max_val) / 2),
                max_val
            ]
            
            roi_values = []
            cost_savings = []
            
            for test_val in test_values:
                # Create test scenario
                test_scenario = base_scenario.copy()
                test_scenario[variable] = test_val
                
                # Update cost factors if needed
                if variable in self.cost_factors:
                    temp_factors = self.cost_factors.copy()
                    temp_factors[variable] = test_val
                    temp_calc = SimulationEconomics(temp_factors)
                else:
                    temp_calc = self
                
                # Calculate costs
                trad_costs = temp_calc.calculate_traditional_costs(test_scenario)
                phyx_costs = temp_calc.calculate_physicsx_costs(test_scenario, "mature")
                roi = temp_calc.calculate_roi_analysis(trad_costs, phyx_costs, test_scenario)
                
                roi_values.append(roi["roi_metrics"]["roi_percentage"])
                cost_savings.append(roi["cost_comparison"]["cost_savings"])
            
            # Calculate sensitivity
            roi_range = max(roi_values) - min(roi_values)
            savings_range = max(cost_savings) - min(cost_savings)
            
            sensitivity_results[variable] = {
                "test_values": test_values,
                "roi_values": [round(v, 1) for v in roi_values],
                "cost_savings_values": [round(v, 2) for v in cost_savings],
                "roi_range": round(roi_range, 1),
                "savings_range": round(savings_range, 2),
                "sensitivity_score": round(roi_range / (max(roi_values) + 0.01) * 100, 1)  # Normalized sensitivity
            }
        
        # Rank variables by sensitivity
        ranked = sorted(
            sensitivity_results.items(),
            key=lambda x: x[1]["sensitivity_score"],
            reverse=True
        )
        
        return {
            "variable_analysis": sensitivity_results,
            "ranked_by_impact": [(var, data["sensitivity_score"]) for var, data in ranked],
            "most_sensitive_variable": ranked[0][0] if ranked else None,
            "least_sensitive_variable": ranked[-1][0] if ranked else None
        }


if __name__ == "__main__":
    # Test the economics calculator
    econ = SimulationEconomics()
    
    # Test aerospace design project
    project = econ.PROJECT_TYPES["aerospace_design"].copy()
    
    print("Aerospace Design Project:")
    print(f"  Simulations: {project['simulations']}")
    print(f"  Timeline: {project['timeline_months']} months")
    print(f"  Engineers: {project['engineer_count']}")
    
    # Calculate traditional costs
    print("\nTraditional CFD Costs:")
    trad = econ.calculate_traditional_costs(project)
    print(f"  Total: ${trad['total_cost']:,.2f}")
    print(f"  Per simulation: ${trad['cost_per_simulation']:.2f}")
    
    # Calculate AI Platform costs
    print("\nAI Platform Costs:")
    phyx = econ.calculate_physicsx_costs(project, "mature")
    print(f"  Total: ${phyx['total_cost']:,.2f}")
    print(f"  Per simulation: ${phyx['cost_per_simulation']:.2f}")
    
    # ROI Analysis
    print("\nROI Analysis:")
    roi = econ.calculate_roi_analysis(trad, phyx, project)
    print(f"  Cost Savings: ${roi['cost_comparison']['cost_savings']:,.2f}")
    print(f"  ROI: {roi['roi_metrics']['roi_percentage']:.1f}%")
    print(f"  Payback: {roi['roi_metrics']['payback_period_months']} months")
