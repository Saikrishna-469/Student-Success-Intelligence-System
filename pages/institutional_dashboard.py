import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
from datetime import datetime, timedelta

@st.cache_data
def load_data():
    """Load student data from CSV or return mock data"""
    try:
        df = pd.read_csv("./data/student_performance_dataset.csv")
        if len(df) == 0:
            raise ValueError("CSV is empty")
        return df
    except:
        # Mock data fallback
        return pd.DataFrame({
            'student_id': ['S001', 'S002', 'S003', 'S004', 'S005', 'S006', 'S007', 'S008'],
            'name': ['John Smith', 'Emily Davis', 'Michael Chen', 'Sarah Johnson', 'David Martinez', 'Jessica Williams', 'Alex Brown', 'Lisa Anderson'],
            'major': ['Engineering', 'Business', 'Computer Science', 'Arts', 'Engineering', 'Business', 'Computer Science', 'Arts'],
            'department': ['Engineering', 'Business', 'Computer Science', 'Arts', 'Engineering', 'Business', 'Computer Science', 'Arts'],
            'gpa': [2.1, 2.4, 2.8, 3.0, 3.2, 3.5, 2.9, 3.1],
            'year': ['Junior', 'Sophomore', 'Senior', 'Junior', 'Senior', 'Junior', 'Sophomore', 'Senior'],
            'graduation_year': [2025, 2026, 2024, 2025, 2024, 2025, 2026, 2024],
            'credits': [78, 65, 110, 95, 120, 88, 72, 105],
        })

def compute_kpis(df):
    """Calculate key performance indicators"""
    total_students = len(df)
    at_risk = len(df[df['gpa'] < 2.5]) if 'gpa' in df.columns else 0
    avg_gpa = df['gpa'].mean() if 'gpa' in df.columns and len(df) > 0 else None
    financial_risk = len(df[df['credits'] < 30]) if 'credits' in df.columns else 0
    
    return {
        'total': total_students,
        'at_risk': at_risk,
        'avg_gpa': avg_gpa,
        'financial_risk': financial_risk
    }

def risk_level_from_gpa(gpa):
    """Determine risk level from GPA"""
    if gpa is None or pd.isna(gpa):
        return "Medium"
    if gpa < 2.5:
        return "High"
    elif gpa < 3.0:
        return "Medium"
    return "Low"

def render(navigate_to):
    """Render Institutional Dashboard"""
    
    # Header
    st.markdown("""
    <div class="header-container">
        <div class="header-title">🎓 Student Success Intelligence</div>
        <div class="header-subtitle">Comprehensive Student Analytics Dashboard</div>
    </div>
    """, unsafe_allow_html=True)

    # Navigation
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("📊 Home", use_container_width=True):
            navigate_to("institutional")
    with col2:
        if st.button("📈 Reports", use_container_width=True):
            st.info("📋 Reports page coming soon!")
    with col3:
        if st.button("🔔 Alerts", use_container_width=True):
            navigate_to("alerts")
    with col4:
        if st.button("👤 Profile", use_container_width=True):
            navigate_to("profile")

    st.divider()

    # Load data
    df = load_data()
    kpis = compute_kpis(df)

    # KPI Cards
    st.markdown("### Key Performance Indicators")
    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

    with kpi_col1:
        st.markdown(f"""
        <div class="kpi-card navy">
            <div class="kpi-label">Total Students</div>
            <div class="kpi-value">{kpis['total']:,}</div>
            <div class="kpi-subtext">Active enrollment</div>
        </div>
        """, unsafe_allow_html=True)

    with kpi_col2:
        st.markdown(f"""
        <div class="kpi-card red">
            <div class="kpi-label">At-Risk Students</div>
            <div class="kpi-value">{kpis['at_risk']}</div>
            <div class="kpi-subtext">Requires intervention</div>
        </div>
        """, unsafe_allow_html=True)

    with kpi_col3:
        avg_gpa_text = f"{kpis['avg_gpa']:.2f}" if kpis['avg_gpa'] is not None else "N/A"
        st.markdown(f"""
        <div class="kpi-card gold">
            <div class="kpi-label">Average GPA</div>
            <div class="kpi-value">{avg_gpa_text}</div>
            <div class="kpi-subtext">Institutional average</div>
        </div>
        """, unsafe_allow_html=True)

    with kpi_col4:
        st.markdown(f"""
        <div class="kpi-card orange">
            <div class="kpi-label">Financial Risk</div>
            <div class="kpi-value">{kpis['financial_risk']}</div>
            <div class="kpi-subtext">Outstanding balances</div>
        </div>
        """, unsafe_allow_html=True)

    # Filters
    st.markdown("### Filters")
    col1, col2, col3 = st.columns([2, 2, 3])

    with col1:
        departments = ["All Departments"] + (sorted(df['department'].dropna().unique().tolist()) if 'department' in df.columns else [])
        selected_dept = st.selectbox("Department", departments, key="dept_filter")

        programs = ["All Programs"] + (sorted(df['major'].dropna().unique().tolist()) if 'major' in df.columns else [])
        selected_program = st.selectbox("Program", programs, key="program_filter")

    with col2:
        risk_levels = ["All Levels", "High", "Medium", "Low"]
        selected_risk = st.selectbox("Risk Level", risk_levels, key="risk_filter")

        # Year range slider
        if 'graduation_year' in df.columns and not df['graduation_year'].dropna().empty:
            y_min, y_max = int(df['graduation_year'].min()), int(df['graduation_year'].max())
            year_range = st.slider("Graduation Year Range", min_value=y_min, max_value=y_max, value=(y_min, y_max), step=1, key="year_range")
        else:
            year_range = None

    with col3:
        st.write("")
        st.caption("Use the filters to refine the dataset across department, program, risk level, and a graduation year range.")

    st.markdown("---")

    # Apply filters to data
    filtered_df = df.copy()

    if selected_dept != "All Departments" and 'department' in filtered_df.columns:
        filtered_df = filtered_df[filtered_df['department'] == selected_dept]

    if selected_program != "All Programs" and 'major' in filtered_df.columns:
        filtered_df = filtered_df[filtered_df['major'] == selected_program]

    if selected_risk != "All Levels":
        if 'gpa' in filtered_df.columns:
            filtered_df['risk_level'] = filtered_df['gpa'].apply(risk_level_from_gpa)
            filtered_df = filtered_df[filtered_df['risk_level'] == selected_risk]
        else:
            st.info("Risk filtering is unavailable because the dataset has no 'gpa' column.")

    if year_range and 'graduation_year' in filtered_df.columns:
        yr_min, yr_max = year_range
        filtered_df = filtered_df[(filtered_df['graduation_year'] >= yr_min) & (filtered_df['graduation_year'] <= yr_max)]

    # Charts Row 1
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.markdown("### 📈 Retention Trend (Last 5 Years)")
        # Mock retention data
        retention_data = pd.DataFrame({
            'Year': [2020, 2021, 2022, 2023, 2024],
            'Retention Rate (%)': [78, 81, 84, 86, 89]
        })
        fig_retention = px.line(
            retention_data, 
            x='Year', 
            y='Retention Rate (%)',
            markers=True,
            line_shape='linear',
            color_discrete_sequence=['#002855'],
            height=300
        )
        fig_retention.update_layout(
            hovermode='x unified',
            margin=dict(l=0, r=0, t=30, b=0),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Arial, sans-serif", color="#002855")
        )
        fig_retention.update_traces(marker=dict(size=8, color='#F5B700'))
        st.plotly_chart(fig_retention, use_container_width=True)

    with chart_col2:
        st.markdown("### 📊 Risk Factor by Department")
        if 'department' in filtered_df.columns and 'gpa' in filtered_df.columns:
            dept_risk = filtered_df[filtered_df['gpa'] < 2.5].groupby('department').size().sort_values(ascending=False).head(10)
            fig_dept = px.bar(
                x=dept_risk.index,
                y=dept_risk.values,
                labels={'x': 'Department', 'y': 'At-Risk Students'},
                color_discrete_sequence=['#002855'],
                height=300
            )
            fig_dept.update_layout(
                hovermode='x unified',
                margin=dict(l=0, r=0, t=30, b=0),
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family="Arial, sans-serif", color="#002855"),
                xaxis_tickangle=-45
            )
            st.plotly_chart(fig_dept, use_container_width=True)

    # Charts Row 2
    st.markdown("### 🎯 Risk Level Distribution")
    if 'gpa' in filtered_df.columns:
        filtered_df['risk_category'] = filtered_df['gpa'].apply(risk_level_from_gpa)
        risk_dist = filtered_df['risk_category'].value_counts()
        
        colors = {'High': '#EF4444', 'Medium': '#F59E0B', 'Low': '#10B981'}
        fig_risk = px.pie(
            values=risk_dist.values,
            names=risk_dist.index,
            color=risk_dist.index,
            color_discrete_map=colors,
            height=300
        )
        fig_risk.update_layout(
            margin=dict(l=0, r=0, t=30, b=0),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Arial, sans-serif", color="#002855")
        )
        st.plotly_chart(fig_risk, use_container_width=True)

    st.divider()

    # Action Button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("➡️ View Advisor Dashboard", use_container_width=True, key="to_advisor"):
            navigate_to("advisor")
