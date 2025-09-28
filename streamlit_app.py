"""
STREAMLIT FRONTEND FOR AGENTIC AI PHARMACEUTICAL INNOVATION PLATFORM
===================================================================

A conversational AI interface for pharmaceutical innovation discovery
Built with Streamlit, CrewAI, and multi-agent orchestration
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import time
import random
from typing import Dict, List, Any
import base64
from io import BytesIO
import matplotlib.pyplot as plt
import seaborn as sns

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="PharmaAI Innovation Discovery",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# CUSTOM CSS STYLING
# ============================================================================

st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .agent-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 0.5rem 0;
    }
    .metric-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #1f77b4;
        margin: 0.5rem 0;
    }
    .success-message {
        background: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #c3e6cb;
    }
    .warning-message {
        background: #fff3cd;
        color: #856404;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #ffeaa7;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# MOCK DATA AND AGENT SIMULATION
# ============================================================================

class MockAgentSystem:
    """Simulates the multi-agent system for pharmaceutical innovation discovery"""
    
    def __init__(self):
        self.agents = {
            "master": "Master Orchestrator Agent",
            "iqvia": "IQVIA Market Intelligence Agent",
            "exim": "EXIM Trade Intelligence Agent", 
            "patent": "Patent Landscape Agent",
            "clinical": "Clinical Trials Agent",
            "internal": "Internal Knowledge Agent",
            "web": "Web Intelligence Agent",
            "report": "Report Generator Agent"
        }
        
    def simulate_agent_response(self, agent_type: str, query: str) -> Dict[str, Any]:
        """Simulate intelligent agent responses based on pharmaceutical query analysis"""
        
        # Analyze query for therapeutic area, geography, and focus
        query_lower = query.lower()
        
        # Identify therapeutic area
        therapeutic_area = "general"
        if any(word in query_lower for word in ["respiratory", "lung", "asthma", "copd", "ipf"]):
            therapeutic_area = "respiratory"
        elif any(word in query_lower for word in ["oncology", "cancer", "tumor", "chemotherapy"]):
            therapeutic_area = "oncology"
        elif any(word in query_lower for word in ["cardiovascular", "heart", "cardiac", "hypertension"]):
            therapeutic_area = "cardiovascular"
        elif any(word in query_lower for word in ["cns", "neurological", "alzheimer", "parkinson"]):
            therapeutic_area = "cns"
        elif any(word in query_lower for word in ["diabetes", "metabolic", "obesity"]):
            therapeutic_area = "metabolic"
        
        # Identify geography
        geography = "global"
        if any(word in query_lower for word in ["india", "indian"]):
            geography = "india"
        elif any(word in query_lower for word in ["europe", "eu", "european"]):
            geography = "europe"
        elif any(word in query_lower for word in ["us", "usa", "america", "united states"]):
            geography = "us"
        elif any(word in query_lower for word in ["china", "chinese"]):
            geography = "china"
        
        # Identify focus area
        focus = "general"
        if any(word in query_lower for word in ["unmet needs", "unmet", "gaps"]):
            focus = "unmet_needs"
        elif any(word in query_lower for word in ["patent", "ip", "expiry", "cliff"]):
            focus = "patent_analysis"
        elif any(word in query_lower for word in ["generic", "biosimilar"]):
            focus = "generic_opportunity"
        elif any(word in query_lower for word in ["pediatric", "children"]):
            focus = "pediatric"
        
        # Generate contextually relevant responses
        return self._generate_contextual_response(agent_type, therapeutic_area, geography, focus, query)
    
    def _generate_contextual_response(self, agent_type: str, therapeutic_area: str, geography: str, focus: str, query: str) -> Dict[str, Any]:
        """Generate contextually relevant pharmaceutical responses"""
        
        # Therapeutic area specific data
        therapeutic_data = {
            "respiratory": {
                "market_size_base": 2100, "growth_rate": 8.5, "competition": "Medium",
                "key_players": ["GSK", "AstraZeneca", "Boehringer Ingelheim", "Roche", "Novartis"],
                "unmet_needs": 8, "active_trials": 23, "patent_risk": "Medium"
            },
            "oncology": {
                "market_size_base": 15000, "growth_rate": 12.3, "competition": "High",
                "key_players": ["Roche", "Pfizer", "Merck", "BMS", "Novartis"],
                "unmet_needs": 9, "active_trials": 156, "patent_risk": "High"
            },
            "cardiovascular": {
                "market_size_base": 5500, "growth_rate": 6.2, "competition": "High",
                "key_players": ["Pfizer", "Novartis", "Sanofi", "Amgen", "Bayer"],
                "unmet_needs": 6, "active_trials": 89, "patent_risk": "Medium"
            },
            "cns": {
                "market_size_base": 8200, "growth_rate": 7.8, "competition": "Medium",
                "key_players": ["Biogen", "Roche", "Pfizer", "J&J", "Novartis"],
                "unmet_needs": 9, "active_trials": 67, "patent_risk": "Low"
            },
            "metabolic": {
                "market_size_base": 4800, "growth_rate": 9.1, "competition": "High",
                "key_players": ["Novo Nordisk", "Sanofi", "Eli Lilly", "Merck", "AstraZeneca"],
                "unmet_needs": 7, "active_trials": 78, "patent_risk": "Medium"
            },
            "general": {
                "market_size_base": 3000, "growth_rate": 7.0, "competition": "Medium",
                "key_players": ["Pfizer", "Novartis", "Roche", "GSK", "Merck"],
                "unmet_needs": 7, "active_trials": 45, "patent_risk": "Medium"
            }
        }
        
        # Geography multipliers
        geo_multipliers = {
            "india": {"market_mult": 0.4, "growth_bonus": 2.0, "trials_mult": 0.3},
            "europe": {"market_mult": 1.2, "growth_bonus": 0.5, "trials_mult": 1.1},
            "us": {"market_mult": 2.0, "growth_bonus": 0.0, "trials_mult": 1.5},
            "china": {"market_mult": 0.8, "growth_bonus": 3.0, "trials_mult": 0.6},
            "global": {"market_mult": 1.0, "growth_bonus": 0.0, "trials_mult": 1.0}
        }
        
        base_data = therapeutic_data[therapeutic_area]
        geo_data = geo_multipliers[geography]
        
        if agent_type == "iqvia":
            market_size = int(base_data["market_size_base"] * geo_data["market_mult"])
            growth_rate = base_data["growth_rate"] + geo_data["growth_bonus"]
            
            # Adjust for focus area
            if focus == "unmet_needs":
                unmet_score = min(10, base_data["unmet_needs"] + 1)
            elif focus == "generic_opportunity":
                unmet_score = max(5, base_data["unmet_needs"] - 1)
            else:
                unmet_score = base_data["unmet_needs"]
            
            return {
                "market_size": f"${market_size}M",
                "cagr": f"{growth_rate:.1f}%",
                "competition_level": base_data["competition"],
                "key_players": base_data["key_players"],
                "unmet_needs_score": unmet_score,
                "therapeutic_area": therapeutic_area.title(),
                "geography": geography.title(),
                "focus_area": focus.replace("_", " ").title()
            }
            
        elif agent_type == "clinical":
            trials_count = int(base_data["active_trials"] * geo_data["trials_mult"])
            
            # Realistic phase distribution
            phase_3 = max(1, trials_count // 8)
            phase_2 = max(2, trials_count // 3)
            phase_1 = trials_count - phase_2 - phase_3
            
            if focus == "unmet_needs":
                success_prob = "25.5%"
                timeline = "6-8 years"
            elif focus == "generic_opportunity":
                success_prob = "75.2%"
                timeline = "2-3 years"
            else:
                success_prob = "45.8%"
                timeline = "4-6 years"
            
            return {
                "active_trials": trials_count,
                "phase_distribution": {
                    "Phase I": phase_1,
                    "Phase II": phase_2,
                    "Phase III": phase_3
                },
                "success_probability": success_prob,
                "timeline_to_market": timeline,
                "therapeutic_focus": therapeutic_area.title(),
                "regional_trials": f"{geography.title()} region"
            }
            
        elif agent_type == "patent":
            if focus == "patent_analysis" or "patent" in query.lower():
                patent_status = "Expiring 2025-2026"
                fto_risk = "Low"
                filings = 8
                opportunities = 6
            elif focus == "generic_opportunity":
                patent_status = "Expired 2022"
                fto_risk = "Low"
                filings = 3
                opportunities = 8
            else:
                patent_status = "Mixed portfolio"
                fto_risk = base_data["patent_risk"]
                filings = 12
                opportunities = 4
            
            return {
                "patent_status": patent_status,
                "fto_risk": fto_risk,
                "competitive_filings": filings,
                "white_space_opportunities": opportunities,
                "therapeutic_area": therapeutic_area.title(),
                "key_insight": f"Patent landscape analysis for {therapeutic_area} in {geography}"
            }
            
        elif agent_type == "exim":
            if geography == "india":
                import_vol = "450 MT/year"
                export_pot = "120 MT/year"
                cost_adv = "38%"
                supply_risk = "Medium"
            elif geography == "china":
                import_vol = "200 MT/year"
                export_pot = "800 MT/year"
                cost_adv = "45%"
                supply_risk = "Low"
            else:
                import_vol = "300 MT/year"
                export_pot = "180 MT/year"
                cost_adv = "25%"
                supply_risk = "Low"
            
            return {
                "import_volume": import_vol,
                "export_potential": export_pot,
                "cost_advantage": cost_adv,
                "supply_risk": supply_risk,
                "therapeutic_area": therapeutic_area.title(),
                "geography": geography.title(),
                "trade_insight": f"Supply chain analysis for {therapeutic_area} APIs"
            }
        
        return {"status": f"Contextual analysis for {agent_type} agent", "query_analysis": f"{therapeutic_area} + {geography} + {focus}"}

# ============================================================================
# MAIN APPLICATION INTERFACE
# ============================================================================

def main():
    """Main Streamlit application"""
    
    # Initialize session state
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    if 'agent_system' not in st.session_state:
        st.session_state.agent_system = MockAgentSystem()
    
    # Header
    st.markdown('<h1 class="main-header">💊 PharmaAI Innovation Discovery Platform</h1>', unsafe_allow_html=True)
    st.markdown("**Accelerating pharmaceutical innovation through AI-powered multi-agent intelligence**")
    
    # Sidebar Configuration
    with st.sidebar:
        st.header("🔧 Configuration")
        
        # Agent Status
        st.subheader("Agent Status")
        agents_status = {
            "Master Agent": "🟢 Active",
            "IQVIA Agent": "🟢 Active", 
            "Clinical Trials Agent": "🟢 Active",
            "Patent Agent": "🟢 Active",
            "EXIM Agent": "🟢 Active",
            "Web Intelligence": "🟢 Active",
            "Report Generator": "🟢 Active"
        }
        
        for agent, status in agents_status.items():
            st.write(f"**{agent}:** {status}")
        
        st.divider()
        
        # Query Templates
        st.subheader("📝 Query Templates")
        query_templates = [
            "Find respiratory molecules with unmet needs in India",
            "Identify oncology patent cliffs in next 3 years",
            "Analyze cardiovascular biosimilar opportunities in EU",
            "Discover CNS molecules for pediatric formulations",
            "Find diabetes drugs for rare disease repurposing"
        ]
        
        selected_template = st.selectbox("Choose a template:", ["Custom Query"] + query_templates)
        
        st.divider()
        
        # Data Sources
        st.subheader("📊 Connected Data Sources")
        data_sources = [
            "IQVIA Market Intelligence",
            "ClinicalTrials.gov",
            "USPTO Patent Database", 
            "EXIM Trade Data",
            "PubMed Scientific Literature",
            "Internal Document Repository"
        ]
        
        for source in data_sources:
            st.write(f"✅ {source}")
    
    # Main Content Area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("🤖 AI Innovation Assistant")
        
        # Query Input
        if selected_template != "Custom Query":
            user_query = st.text_area(
                "Enter your pharmaceutical innovation query:",
                value=selected_template,
                height=100,
                help="Ask about molecules, markets, patents, clinical trials, or innovation opportunities"
            )
        else:
            user_query = st.text_area(
                "Enter your pharmaceutical innovation query:",
                height=100,
                placeholder="e.g., Find molecules for respiratory diseases with unmet needs in India",
                help="Ask about molecules, markets, patents, clinical trials, or innovation opportunities"
            )
        
        # Query Processing
        col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 2])
        
        with col_btn1:
            if st.button("🚀 Analyze", type="primary"):
                process_query(user_query)
        
        with col_btn2:
            if st.button("🔄 Clear"):
                st.session_state.chat_history = []
                st.rerun()
        
        # Chat History Display
        if st.session_state.chat_history:
            st.subheader("💬 Analysis Results")
            
            for i, interaction in enumerate(st.session_state.chat_history):
                with st.expander(f"Query {i+1}: {interaction['query'][:50]}...", expanded=(i == len(st.session_state.chat_history)-1)):
                    display_analysis_results(interaction)
    
    with col2:
        st.header("📈 Real-time Insights")
        
        # Key Metrics Dashboard
        display_metrics_dashboard()
        
        # Recent Activity
        st.subheader("🕒 Recent Activity")
        recent_activities = [
            "Patent analysis completed for Molecule X",
            "Market data updated for Respiratory segment",
            "Clinical trial pipeline refreshed",
            "New unmet need identified in Oncology"
        ]
        
        for activity in recent_activities:
            st.write(f"• {activity}")
        
        # Quick Actions
        st.subheader("⚡ Quick Actions")
        if st.button("📊 Generate Market Report"):
            st.success("Market report generation initiated!")
        
        if st.button("🔍 Patent Landscape Scan"):
            st.success("Patent landscape scan started!")
        
        if st.button("📋 Export Analysis"):
            generate_sample_report()

def process_query(query: str):
    """Process user query through the multi-agent system"""
    
    # Add to chat history
    interaction = {
        "query": query,
        "timestamp": datetime.now(),
        "results": {}
    }
    
    # Simulate agent processing
    agents_to_run = ["iqvia", "clinical", "patent", "exim"]
    
    for agent in agents_to_run:
        # Get agent response
        agent_response = st.session_state.agent_system.simulate_agent_response(agent, query)
        interaction["results"][agent] = agent_response
    
    # Add to session state
    st.session_state.chat_history.append(interaction)
    
    st.success("✅ Analysis completed! Results displayed below.")

def display_analysis_results(interaction: Dict[str, Any]):
    """Display the results of an agent analysis"""
    
    st.write(f"**Query:** {interaction['query']}")
    st.write(f"**Timestamp:** {interaction['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Create tabs for different agent results
    if interaction["results"]:
        tab1, tab2, tab3, tab4 = st.tabs(["📊 Market Intelligence", "🧪 Clinical Trials", "⚖️ Patent Landscape", "🌍 Trade Intelligence"])
        
        with tab1:
            if "iqvia" in interaction["results"]:
                display_iqvia_results(interaction["results"]["iqvia"], interaction["timestamp"])
        
        with tab2:
            if "clinical" in interaction["results"]:
                display_clinical_results(interaction["results"]["clinical"], interaction["timestamp"])
        
        with tab3:
            if "patent" in interaction["results"]:
                display_patent_results(interaction["results"]["patent"], interaction["timestamp"])
        
        with tab4:
            if "exim" in interaction["results"]:
                display_exim_results(interaction["results"]["exim"])
        
        # Generate Innovation Opportunity Summary
        st.subheader("🎯 Innovation Opportunity Summary")
        generate_opportunity_summary(interaction["results"])

def display_iqvia_results(results: Dict[str, Any], timestamp):
    """Display IQVIA market intelligence results"""
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Market Size", results["market_size"])
    
    with col2:
        st.metric("Growth Rate (CAGR)", results["cagr"])
    
    with col3:
        st.metric("Unmet Needs Score", f"{results['unmet_needs_score']}/10")
    
    # Competition Analysis
    st.write("**Key Market Players:**")
    for player in results["key_players"][:3]:
        st.write(f"• {player}")
    
    # Market Opportunity Chart
    fig = go.Figure(data=go.Bar(
        x=['Current Market', 'Projected (5Y)', 'Addressable Market'],
        y=[100, 150, 200],
        marker_color=['#1f77b4', '#ff7f0e', '#2ca02c']
    ))
    fig.update_layout(title="Market Opportunity Analysis", height=300)
    st.plotly_chart(fig, use_container_width=True, key=f"market_chart_{timestamp}")

def display_clinical_results(results: Dict[str, Any], timestamp):
    """Display clinical trials analysis results"""
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Active Trials", results["active_trials"])
        st.metric("Success Probability", results["success_probability"])
    
    with col2:
        st.metric("Timeline to Market", results["timeline_to_market"])
    
    # Phase Distribution Chart
    phases = list(results["phase_distribution"].keys())
    counts = list(results["phase_distribution"].values())
    
    fig = px.pie(values=counts, names=phases, title="Clinical Trial Phase Distribution")
    st.plotly_chart(fig, use_container_width=True, key=f"clinical_chart_{timestamp}")

def display_patent_results(results: Dict[str, Any], timestamp):
    """Display patent landscape analysis results"""
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write(f"**Patent Status:** {results['patent_status']}")
        st.write(f"**FTO Risk:** {results['fto_risk']}")
    
    with col2:
        st.metric("Competitive Filings", results["competitive_filings"])
        st.metric("White Space Opportunities", results["white_space_opportunities"])
    
    # Patent Timeline Visualization
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=[2024, 2025, 2026, 2027, 2028],
        y=[10, 8, 5, 3, 1],
        mode='lines+markers',
        name='Patent Barriers',
        line=dict(color='red', width=3)
    ))
    fig.update_layout(title="Patent Barrier Timeline", xaxis_title="Year", yaxis_title="Patent Barriers")
    st.plotly_chart(fig, use_container_width=True, key=f"patent_chart_{timestamp}")

def display_exim_results(results: Dict[str, Any]):
    """Display EXIM trade intelligence results"""
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Import Volume", results["import_volume"])
        st.metric("Cost Advantage", results["cost_advantage"])
    
    with col2:
        st.metric("Export Potential", results["export_potential"])
        st.write(f"**Supply Risk:** {results['supply_risk']}")

def generate_opportunity_summary(results: Dict[str, Any]):
    """Generate an intelligent, contextual opportunity summary"""
    
    # Extract key data
    iqvia_data = results.get("iqvia", {})
    clinical_data = results.get("clinical", {})
    patent_data = results.get("patent", {})
    exim_data = results.get("exim", {})
    
    # Calculate intelligent opportunity score
    market_score = iqvia_data.get("unmet_needs_score", 5)
    
    # Clinical score based on trial activity and success probability
    clinical_trials = clinical_data.get("active_trials", 0)
    if clinical_trials < 10:
        clinical_score = 8  # Low competition, high opportunity
    elif clinical_trials < 50:
        clinical_score = 6  # Moderate competition
    else:
        clinical_score = 4  # High competition
    
    # Patent score based on FTO risk
    fto_risk = patent_data.get("fto_risk", "Medium")
    if fto_risk == "Low":
        patent_score = 9
    elif fto_risk == "Medium":
        patent_score = 6
    else:
        patent_score = 3
    
    # Trade score based on cost advantage
    cost_adv = exim_data.get("cost_advantage", "25%")
    cost_value = int(cost_adv.replace("%", ""))
    if cost_value > 35:
        trade_score = 8
    elif cost_value > 25:
        trade_score = 6
    else:
        trade_score = 4
    
    overall_score = (market_score + clinical_score + patent_score + trade_score) / 4
    
    # Generate contextual insights
    therapeutic_area = iqvia_data.get("therapeutic_area", "General")
    geography = iqvia_data.get("geography", "Global")
    market_size = iqvia_data.get("market_size", "N/A")
    growth_rate = iqvia_data.get("cagr", "N/A")
    
    # Determine opportunity type
    if overall_score >= 8:
        opportunity_level = "🟢 HIGH PRIORITY"
        recommendation = "Immediate development recommended"
    elif overall_score >= 6:
        opportunity_level = "🟡 MEDIUM PRIORITY"
        recommendation = "Further analysis warranted"
    else:
        opportunity_level = "🔴 LOW PRIORITY"
        recommendation = "Consider alternative opportunities"
    
    # Generate specific insights based on data
    key_insights = []
    
    if market_score >= 8:
        key_insights.append(f"High unmet medical need in {therapeutic_area} ({market_score}/10)")
    
    if clinical_trials < 20:
        key_insights.append(f"Limited competitive activity ({clinical_trials} active trials)")
    
    if fto_risk == "Low":
        key_insights.append("Clear patent freedom-to-operate pathway")
    
    if cost_value > 30:
        key_insights.append(f"Significant cost advantage potential ({cost_adv})")
    
    # Generate actionable recommendations
    recommendations = []
    
    if overall_score >= 7:
        recommendations.extend([
            f"Initiate {therapeutic_area.lower()} market entry feasibility study",
            f"Conduct detailed competitive analysis in {geography.lower()} market",
            "Develop regulatory strategy and timeline"
        ])
    
    if fto_risk == "Low":
        recommendations.append("Fast-track patent filing for formulation improvements")
    
    if cost_value > 30:
        recommendations.append("Evaluate local manufacturing and supply chain setup")
    
    if clinical_trials < 15:
        recommendations.append("Consider first-mover advantage positioning")
    
    # Display enhanced summary
    st.markdown(f"""
    <div class="success-message">
    <h4>🎯 Innovation Opportunity Assessment</h4>
    <h3>{opportunity_level} - Score: {overall_score:.1f}/10</h3>
    
    <strong>Market Context:</strong>
    <ul>
    <li><strong>{therapeutic_area}</strong> market in <strong>{geography}</strong></li>
    <li>Market Size: <strong>{market_size}</strong> with <strong>{growth_rate}</strong> CAGR</li>
    <li>Unmet Needs Score: <strong>{market_score}/10</strong></li>
    </ul>
    
    <strong>Key Strategic Insights:</strong>
    <ul>
    """ + "".join([f"<li>{insight}</li>" for insight in key_insights]) + f"""
    </ul>
    
    <strong>Strategic Recommendation:</strong>
    <p><strong>{recommendation}</strong></p>
    
    <strong>Next Steps:</strong>
    <ul>
    """ + "".join([f"<li>{rec}</li>" for rec in recommendations]) + """
    </ul>
    
    <strong>Investment Rationale:</strong>
    <p>Based on multi-factor analysis across market dynamics, competitive landscape, 
    IP positioning, and supply chain advantages, this opportunity presents 
    """ + ("strong potential for differentiated product development" if overall_score >= 7 
          else "moderate potential requiring further validation" if overall_score >= 5
          else "limited potential in current market conditions") + """.</p>
    </div>
    """, unsafe_allow_html=True)

def display_metrics_dashboard():
    """Display real-time metrics dashboard"""
    
    # Key Performance Indicators
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(
            label="Opportunities Identified",
            value="47",
            delta="12 this week"
        )
    
    with col2:
        st.metric(
            label="Patents Analyzed", 
            value="1,234",
            delta="89 today"
        )
    
    # Market Trends Chart
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='ME')
    values = [random.randint(80, 120) for _ in range(len(dates))]
    
    fig = px.line(x=dates, y=values, title="Market Intelligence Trend")
    fig.update_layout(height=200, showlegend=False)
    st.plotly_chart(fig, use_container_width=True, key="metrics_dashboard_chart")

def generate_sample_report():
    """Generate a sample PDF report"""
    
    # Create sample data
    report_data = {
        "Analysis Date": datetime.now().strftime("%Y-%m-%d"),
        "Query": "Sample pharmaceutical innovation analysis",
        "Market Size": "$2.1B",
        "Growth Rate": "8.5% CAGR",
        "Competition Level": "Medium",
        "Patent Risk": "Low",
        "Recommendation": "Proceed with development"
    }
    
    # Convert to DataFrame for download
    df = pd.DataFrame([report_data])
    
    # Create download button
    csv = df.to_csv(index=False)
    b64 = base64.b64encode(csv.encode()).decode()
    href = f'<a href="data:file/csv;base64,{b64}" download="pharma_analysis_report.csv">📥 Download Report</a>'
    st.markdown(href, unsafe_allow_html=True)
    
    st.success("✅ Report generated successfully!")

# ============================================================================
# SAMPLE QUERIES AND DEMO MODE
# ============================================================================

def show_demo_mode():
    """Show demo mode with pre-populated results"""
    
    st.header("🎬 Demo Mode")
    st.write("Experience the platform with pre-loaded pharmaceutical innovation scenarios")
    
    demo_scenarios = {
        "Respiratory Diseases in India": {
            "query": "Find molecules for respiratory diseases with unmet needs in India",
            "market_size": "$2.1B",
            "growth_rate": "8.5%",
            "key_opportunity": "Pirfenidone for IPF treatment"
        },
        "Oncology Patent Cliffs": {
            "query": "Identify oncology molecules with patent expiries in next 3 years",
            "market_size": "$15.7B",
            "growth_rate": "12.3%", 
            "key_opportunity": "Generic pembrolizumab biosimilar"
        },
        "CNS Pediatric Formulations": {
            "query": "Find CNS molecules suitable for pediatric formulations",
            "market_size": "$890M",
            "growth_rate": "6.7%",
            "key_opportunity": "Methylphenidate extended-release pediatric"
        }
    }
    
    for scenario, data in demo_scenarios.items():
        with st.expander(f"📊 {scenario}"):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Market Size", data["market_size"])
            
            with col2:
                st.metric("Growth Rate", data["growth_rate"])
            
            with col3:
                st.write(f"**Key Opportunity:**")
                st.write(data["key_opportunity"])
            
            if st.button(f"Run Analysis: {scenario}"):
                process_query(data["query"])

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    
    # Navigation
    page = st.sidebar.selectbox("Navigate", ["🏠 Main Platform", "🎬 Demo Mode", "📚 Documentation"])
    
    if page == "🏠 Main Platform":
        main()
    elif page == "🎬 Demo Mode":
        show_demo_mode()
    elif page == "📚 Documentation":
        st.header("📚 Platform Documentation")
        st.markdown("""
        ## Agentic AI Pharmaceutical Innovation Platform
        
        ### Overview
        This platform leverages multi-agent AI to accelerate pharmaceutical innovation discovery by integrating:
        - Market intelligence (IQVIA)
        - Clinical trial data (ClinicalTrials.gov)
        - Patent landscape analysis (USPTO)
        - Trade intelligence (EXIM data)
        - Scientific literature (PubMed)
        - Internal knowledge repositories
        
        ### Agent Architecture
        - **Master Agent**: Orchestrates queries and synthesizes results
        - **IQVIA Agent**: Market size, competition, and commercial insights
        - **Clinical Trials Agent**: Pipeline analysis and development opportunities
        - **Patent Agent**: IP landscape and freedom-to-operate analysis
        - **EXIM Agent**: Trade flows and supply chain intelligence
        - **Web Intelligence Agent**: Real-time scientific and regulatory updates
        - **Report Generator**: Professional PDF and Excel report creation
        
        ### Usage Instructions
        1. Enter your pharmaceutical innovation query
        2. AI agents analyze multiple data sources in parallel
        3. Results are synthesized into actionable insights
        4. Download comprehensive reports for stakeholder sharing
        
        ### Sample Queries
        - "Find respiratory molecules with unmet needs in India"
        - "Identify oncology patent cliffs in next 3 years"
        - "Analyze cardiovascular biosimilar opportunities in EU"
        - "Discover CNS molecules for pediatric formulations"
        """)
