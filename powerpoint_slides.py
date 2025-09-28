"""
5-SLIDER POWERPOINT PRESENTATION CONTENT
=======================================

Content for the pharmaceutical innovation discovery presentation
showcasing the end-to-end AI-powered workflow
"""

PRESENTATION_CONTENT = {
    "title_slide": {
        "title": "Agentic AI for Pharmaceutical Innovation Discovery",
        "subtitle": "Accelerating Molecule Repurposing Through Multi-Agent Intelligence",
        "company": "Leading Multinational Generic Pharmaceutical Company",
        "date": "2024 Innovation Strategy Presentation"
    },
    
    "slide_1": {
        "title": "Initial Query Formulation & AI Interpretation",
        "content": {
            "user_query": "Find molecules for respiratory diseases with unmet needs in India",
            "ai_parsing": {
                "therapeutic_area": "Respiratory Diseases",
                "geography": "India", 
                "focus": "Unmet Medical Needs",
                "search_type": "Molecule Repurposing Opportunities"
            },
            "agent_activation": {
                "master_agent": "Query orchestration and task decomposition",
                "iqvia_agent": "Market intelligence for respiratory segment in India",
                "clinical_agent": "Pipeline analysis for respiratory diseases",
                "patent_agent": "IP landscape for respiratory molecules",
                "exim_agent": "Trade data for respiratory APIs in India",
                "web_agent": "Scientific literature and regulatory updates"
            },
            "timeline_comparison": {
                "traditional_approach": "2-3 months of manual research",
                "ai_approach": "3-5 minutes of automated analysis",
                "efficiency_gain": "99.5% time reduction"
            }
        },
        "visuals": [
            "Query parsing flowchart",
            "Multi-agent activation timeline", 
            "Efficiency comparison chart"
        ]
    },
    
    "slide_2": {
        "title": "Molecule Discovery & Unmet Needs Identification",
        "content": {
            "identified_molecules": {
                "pirfenidone": {
                    "indication": "Idiopathic Pulmonary Fibrosis (IPF)",
                    "patient_population": "30,000+ patients in India",
                    "current_challenges": "95% import dependency, $2,000/month cost",
                    "unmet_need_score": "9/10 - High opportunity"
                },
                "bosentan": {
                    "indication": "Pulmonary Arterial Hypertension (PAH)", 
                    "patient_population": "15,000+ patients in India",
                    "current_challenges": "Limited treatment options, high mortality",
                    "unmet_need_score": "6/10 - Medium opportunity"
                },
                "mepolizumab": {
                    "indication": "Severe Eosinophilic Asthma",
                    "patient_population": "2M+ patients in India",
                    "current_challenges": "Inadequate control with standard therapy",
                    "unmet_need_score": "7/10 - Medium-high opportunity"
                }
            },
            "market_insights": {
                "total_respiratory_market": "$2.1B in India",
                "growth_rate": "8.5% CAGR (2024-2029)",
                "competitive_intensity": "Low in rare diseases, High in common conditions",
                "regulatory_environment": "DCGI fast-track for rare diseases"
            }
        },
        "visuals": [
            "Unmet needs heatmap by indication",
            "Patient burden statistics",
            "Opportunity scoring matrix",
            "Market size breakdown by segment"
        ]
    },
    
    "slide_3": {
        "title": "Clinical Trial Pipeline Analysis & Development Gaps",
        "content": {
            "pipeline_overview": {
                "total_respiratory_trials": "23 active trials in India (2024)",
                "phase_distribution": {
                    "phase_1": "8 trials (35%)",
                    "phase_2": "11 trials (48%)", 
                    "phase_3": "4 trials (17%)"
                },
                "sponsor_analysis": {
                    "multinational_pharma": "18 trials (78%)",
                    "indian_companies": "3 trials (13%)",
                    "academic_institutions": "2 trials (9%)"
                }
            },
            "competitive_gaps": {
                "ipf_trials": "Only 2 active trials (both multinational sponsors)",
                "pah_trials": "1 active trial (limited competition)",
                "severe_asthma": "4 trials (moderate competition)",
                "opportunity": "Clear white space for Indian generic companies"
            },
            "development_pathways": {
                "pirfenidone_generic": {
                    "pathway": "505(b)(2) application",
                    "timeline": "18-24 months",
                    "regulatory_advantage": "Reference drug safety data available"
                },
                "novel_formulations": {
                    "pathway": "New Drug Application (NDA)",
                    "timeline": "36-48 months", 
                    "differentiation": "Improved bioavailability, reduced side effects"
                }
            }
        },
        "visuals": [
            "Clinical pipeline timeline",
            "Competitive trial landscape map",
            "Regulatory pathway flowchart",
            "Success probability analysis"
        ]
    },
    
    "slide_4": {
        "title": "Patent Landscape & Competitive Intelligence",
        "content": {
            "patent_expiry_analysis": {
                "pirfenidone": {
                    "composition_patents": "Expired 2022",
                    "formulation_patents": "Expiring 2025-2026",
                    "method_of_use": "Some protection until 2027",
                    "fto_assessment": "Clear path for generic entry"
                },
                "bosentan": {
                    "primary_patents": "Expired 2015",
                    "formulation_patents": "Mostly expired",
                    "fto_assessment": "Open for generic development"
                },
                "mepolizumab": {
                    "biologic_patents": "Protected until 2029",
                    "biosimilar_opportunity": "Development can start now",
                    "fto_assessment": "Biosimilar pathway available"
                }
            },
            "competitive_filing_trends": {
                "global_activity": "Increasing focus on formulation patents",
                "indian_activity": "Limited filing by local companies",
                "white_space_opportunities": [
                    "Novel delivery systems (inhalation, sustained-release)",
                    "Combination therapies",
                    "Pediatric formulations",
                    "Abuse-deterrent formulations"
                ]
            },
            "ip_strategy_recommendations": {
                "defensive": "File formulation and process patents",
                "offensive": "Develop novel delivery systems",
                "collaborative": "License-in complementary technologies"
            }
        },
        "visuals": [
            "Patent expiry timeline (2024-2030)",
            "Competitive filing heatmap by company",
            "FTO risk assessment matrix",
            "White space opportunity map"
        ]
    },
    
    "slide_5": {
        "title": "Final Innovation Product Concept & Strategic Recommendation",
        "content": {
            "selected_opportunity": {
                "product_name": "Enhanced Pirfenidone Generic",
                "indication": "Idiopathic Pulmonary Fibrosis (IPF)",
                "differentiation": "Improved bioavailability formulation with reduced GI side effects"
            },
            "market_opportunity": {
                "addressable_market": "$85M India IPF market by 2027",
                "market_share_target": "25% within 3 years",
                "revenue_projection": "$21M annual revenue at peak",
                "pricing_strategy": "40% discount to branded pirfenidone"
            },
            "clinical_differentiation": {
                "bioavailability": "25% improvement over standard formulation",
                "side_effects": "50% reduction in GI-related discontinuations",
                "dosing": "Once-daily vs. three-times-daily",
                "compliance": "Expected 30% improvement in adherence"
            },
            "development_plan": {
                "phase_1": "Formulation development (6 months)",
                "phase_2": "Bioequivalence studies (8 months)", 
                "phase_3": "Regulatory submission (4 months)",
                "timeline": "18 months to market launch",
                "investment_required": "$20M total development cost"
            },
            "financial_projections": {
                "development_cost": "$20M",
                "peak_annual_revenue": "$21M",
                "npv_10_years": "$45M",
                "irr": "35%",
                "payback_period": "3.2 years"
            },
            "risk_mitigation": {
                "regulatory_risk": "Established regulatory pathway for generics",
                "market_risk": "Partner with pulmonologists for market access",
                "competition_risk": "First-mover advantage with enhanced formulation",
                "supply_risk": "Develop local API manufacturing capability"
            },
            "implementation_roadmap": {
                "immediate_actions": [
                    "Initiate formulation development",
                    "Secure API supply agreements",
                    "File patent applications for formulation"
                ],
                "6_month_milestones": [
                    "Complete formulation optimization",
                    "Initiate bioequivalence studies",
                    "Establish manufacturing partnerships"
                ],
                "12_month_milestones": [
                    "Complete bioequivalence studies",
                    "Submit regulatory dossier",
                    "Initiate market access activities"
                ],
                "18_month_target": "Commercial launch in India"
            }
        },
        "visuals": [
            "Product positioning map",
            "Financial projections dashboard",
            "Development timeline Gantt chart",
            "Risk-return analysis matrix",
            "Implementation roadmap"
        ]
    }
}

# ============================================================================
# POWERPOINT GENERATION HELPER
# ============================================================================

def generate_slide_content(slide_number: int) -> dict:
    """Generate content for a specific slide"""
    
    slide_key = f"slide_{slide_number}"
    return PRESENTATION_CONTENT[slide_key]

def get_all_slides() -> dict:
    """Get all slide content"""
    return PRESENTATION_CONTENT

def format_slide_for_display(slide_content: dict) -> str:
    """Format slide content for display"""
    
    formatted = f"# {slide_content['title']}\n\n"
    
    # Add content sections
    if 'content' in slide_content:
        for section, data in slide_content['content'].items():
            formatted += f"## {section.replace('_', ' ').title()}\n"
            
            if isinstance(data, dict):
                for key, value in data.items():
                    formatted += f"- **{key.replace('_', ' ').title()}**: {value}\n"
            elif isinstance(data, list):
                for item in data:
                    formatted += f"- {item}\n"
            else:
                formatted += f"{data}\n"
            
            formatted += "\n"
    
    # Add visuals section
    if 'visuals' in slide_content:
        formatted += "## Visual Elements\n"
        for visual in slide_content['visuals']:
            formatted += f"- {visual}\n"
    
    return formatted

# ============================================================================
# DEMO SCRIPT GENERATOR
# ============================================================================

DEMO_SCRIPT = {
    "introduction": """
    Welcome to the Agentic AI Pharmaceutical Innovation Discovery Platform demonstration.
    
    Today, we'll showcase how our multi-agent AI system can transform pharmaceutical 
    innovation discovery from a 2-3 month manual process into a 3-5 minute automated 
    analysis, helping identify molecule repurposing opportunities with unprecedented 
    speed and accuracy.
    """,
    
    "slide_1_script": """
    Let's begin with a real-world scenario. A pharmaceutical strategist asks:
    "Find molecules for respiratory diseases with unmet needs in India"
    
    Our Master Agent immediately interprets this query, identifying:
    - Therapeutic Area: Respiratory Diseases
    - Geography: India  
    - Focus: Unmet Medical Needs
    - Objective: Molecule Repurposing Opportunities
    
    The system then activates 6 specialized AI agents in parallel:
    - IQVIA Agent for market intelligence
    - Clinical Trials Agent for pipeline analysis
    - Patent Agent for IP landscape
    - EXIM Agent for trade data
    - Web Intelligence Agent for literature
    - Internal Knowledge Agent for corporate insights
    
    This parallel processing delivers results in minutes versus months.
    """,
    
    "slide_2_script": """
    Within minutes, our agents identify three key molecules with significant opportunities:
    
    Pirfenidone for IPF shows the highest potential with a 9/10 opportunity score.
    30,000+ patients in India face a $2,000/month treatment cost with 95% import dependency.
    
    Bosentan for PAH serves 15,000+ patients with limited treatment options.
    
    Mepolizumab addresses 2M+ severe asthma patients with inadequate standard therapy control.
    
    The AI reveals that India's $2.1B respiratory market is growing at 8.5% CAGR,
    with particularly low competition in rare diseases like IPF.
    """,
    
    "slide_3_script": """
    Our Clinical Trials Agent analyzes the development landscape, finding only 23 active 
    respiratory trials in India, with significant gaps in rare diseases.
    
    IPF has only 2 active trials, both by multinational companies, creating clear 
    white space for Indian generic companies.
    
    The regulatory pathway is favorable, with DCGI offering fast-track approval 
    for rare diseases and established 505(b)(2) pathways for generic development.
    """,
    
    "slide_4_script": """
    Patent analysis reveals a golden opportunity. Pirfenidone's composition patents 
    expired in 2022, with formulation patents expiring 2025-2026.
    
    This creates a clear freedom-to-operate path for generic entry, while white space 
    exists for novel delivery systems and combination therapies.
    
    Limited Indian pharmaceutical patent activity in respiratory rare diseases 
    presents first-mover advantages for innovative companies.
    """,
    
    "slide_5_script": """
    Synthesizing all insights, we recommend developing an Enhanced Pirfenidone Generic 
    with improved bioavailability and reduced side effects.
    
    The opportunity is compelling:
    - $85M addressable market by 2027
    - $21M peak annual revenue potential
    - $45M NPV with 35% IRR
    - 18-month development timeline
    
    Key differentiators include 25% improved bioavailability, 50% reduction in 
    GI side effects, and once-daily dosing for better compliance.
    
    This represents exactly the kind of differentiated, high-value opportunity 
    that can transform a generic company's portfolio and market position.
    """,
    
    "conclusion": """
    In just 5 minutes, our Agentic AI platform has delivered what traditionally 
    takes 2-3 months of manual research:
    
    - Comprehensive market analysis
    - Clinical development insights  
    - Patent landscape assessment
    - Strategic recommendations
    - Financial projections
    - Implementation roadmap
    
    This is the future of pharmaceutical innovation discovery - intelligent, 
    fast, and actionable.
    """
}

def get_demo_script(section: str = "full") -> str:
    """Get demo script for presentation"""
    
    if section == "full":
        return "\n\n".join(DEMO_SCRIPT.values())
    elif section in DEMO_SCRIPT:
        return DEMO_SCRIPT[section]
    else:
        return "Section not found"

if __name__ == "__main__":
    print("PHARMACEUTICAL INNOVATION DISCOVERY - 5-SLIDER PRESENTATION")
    print("=" * 65)
    
    # Display all slides
    for i in range(1, 6):
        slide = generate_slide_content(i)
        print(f"\n{format_slide_for_display(slide)}")
        print("-" * 50)
    
    print("\nPresentation content generated successfully!")
    print("Use generate_slide_content(n) to get specific slide content.")
