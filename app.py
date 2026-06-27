"""
InsightGPT - Version 2
Main Streamlit Application Entry Point

Features:
- Upload CSV file
- Display dataframe preview
- Show dataset dimensions
- Show column names and data types
- Interactive dashboard with Plotly visualizations
- KPI cards
- Histograms and box plots
- Correlation heatmap
- Bar charts for categorical data
"""

import streamlit as st
import pandas as pd
from modules.data_handler import load_csv, get_dataset_info
from modules.visualization import (
    create_kpi_cards, create_histogram, create_boxplot,
    create_correlation_heatmap, create_bar_chart,
    get_numeric_columns, get_categorical_columns, get_statistics
)

# Page configuration MUST be first
st.set_page_config(
    page_title="InsightGPT",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful UI
st.markdown("""
<style>
    /* Main theme */
    :root {
        --primary: #6366f1;
        --secondary: #ec4899;
        --accent: #14b8a6;
        --warning: #f59e0b;
        --danger: #ef4444;
    }
    
    /* Hide Streamlit footer and header */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Title styling */
    .main-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #6366f1, #ec4899, #14b8a6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
    }
    
    .subtitle {
        font-size: 1.3rem;
        color: #cbd5e1;
        font-weight: 500;
    }
    
    /* KPI Cards */
    .kpi-card {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border: 2px solid #334155;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }
    
    .kpi-card:hover {
        border-color: #6366f1;
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(99, 102, 241, 0.2);
    }
    
    .kpi-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #6366f1;
        margin: 10px 0;
    }
    
    .kpi-label {
        font-size: 0.9rem;
        color: #94a3b8;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #1e293b;
        border: 2px solid #334155;
        border-radius: 8px;
        padding: 15px 25px;
        color: #cbd5e1;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #6366f1, #ec4899);
        color: #ffffff;
        border: 2px solid transparent;
    }
    
    /* Section headers */
    .section-header {
        font-size: 1.5rem;
        font-weight: 700;
        color: #f1f5f9;
        margin: 20px 0 15px 0;
        padding-bottom: 10px;
        border-bottom: 3px solid #6366f1;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background-color: #1e293b;
        border: 2px solid #334155;
        border-radius: 8px;
        padding: 15px;
    }
    
    /* Dataframe styling */
    .stDataFrame {
        border: 2px solid #334155;
        border-radius: 8px;
        overflow: hidden;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1, #ec4899);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 12px 25px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(99, 102, 241, 0.4);
    }
    
    /* Info boxes */
    .stInfo {
        background-color: #064e3b;
        border-left: 4px solid #10b981;
        border-radius: 8px;
    }
    
    .stWarning {
        background-color: #78350f;
        border-left: 4px solid #f59e0b;
        border-radius: 8px;
    }
    
    .stError {
        background-color: #7c2d12;
        border-left: 4px solid #ef4444;
        border-radius: 8px;
    }
    
    /* Metric card */
    .stMetric {
        background: linear-gradient(135deg, #1e293b, #0f172a);
        border: 2px solid #334155;
        border-radius: 12px;
        padding: 20px;
        transition: all 0.3s ease;
    }
    
    .stMetric:hover {
        border-color: #6366f1;
        box-shadow: 0 8px 25px rgba(99, 102, 241, 0.15);
    }
    
    /* Sidebar */
    .stSidebar {
        background-color: #0f172a;
    }
    
    .stSidebar [data-testid="stSidebarNav"] {
        background-color: #0f172a;
    }
    
    /* Selectbox and other inputs */
    .stSelectbox, .stSlider, .stFileUploader {
        margin: 15px 0;
    }
    
    /* Animation */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .main {
        animation: fadeIn 0.5s ease-in;
    }
</style>
""", unsafe_allow_html=True)

# Title and description with custom styling
st.markdown('<h1 class="main-title">📊 InsightGPT</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">✨ Interactive Data Analysis Dashboard - Visualize, Analyze, Explore</p>', unsafe_allow_html=True)
st.markdown("---") 

# Sidebar
st.sidebar.header("📤 Upload Your Dataset")
st.sidebar.markdown("---")
uploaded_file = st.sidebar.file_uploader(
    "Choose a CSV file",
    type=["csv"],
    help="Upload a CSV file to begin analysis"
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
### 💡 Quick Tips
- **Start here:** Upload a CSV file
- **Explore:** Browse the Dashboard
- **Analyze:** Check Statistics & KPIs
- **Sample:** Use sample_employees.csv
""")

st.sidebar.markdown("---")
st.sidebar.markdown("""
<div style='text-align: center; color: #94a3b8;'>
    <small>InsightGPT v2.0 | Powered by Streamlit & Plotly</small>
</div>
""", unsafe_allow_html=True)

# Main content
if uploaded_file is not None:
    try:
        # Load the CSV file
        df = load_csv(uploaded_file)
        
        # Create main tabs
        tab1, tab2, tab3, tab4 = st.tabs(["📊 Dashboard", "📋 Data Preview", "📈 Statistics", "📌 KPIs"])
        
        # ============ TAB 1: INTERACTIVE DASHBOARD ============
        with tab1:
            st.markdown('<h2 class="section-header">📊 Interactive Dashboard</h2>', unsafe_allow_html=True)
            
            # KPI Cards Row
            st.markdown('<h3 class="section-header">🎯 Key Performance Indicators</h3>', unsafe_allow_html=True)
            kpis = create_kpi_cards(df)
            
            kpi_col1, kpi_col2, kpi_col3, kpi_col4, kpi_col5, kpi_col6 = st.columns(6, gap="medium")
            
            kpi_data = [
                ("📊", "Total Rows", f"{kpis['total_rows']:,}", "#6366f1"),
                ("📈", "Columns", kpis['total_columns'], "#ec4899"),
                ("🔢", "Numeric", kpis['numeric_columns'], "#14b8a6"),
                ("📝", "Categorical", kpis['categorical_columns'], "#f59e0b"),
                ("⚠️", "Missing", f"{kpis['missing_values']:,}", "#ef4444"),
                ("💾", "Memory", f"{kpis['memory_mb']:.2f} MB", "#8b5cf6")
            ]
            
            for col, (emoji, label, value, color) in zip(
                [kpi_col1, kpi_col2, kpi_col3, kpi_col4, kpi_col5, kpi_col6],
                kpi_data
            ):
                with col:
                    st.markdown(f"""
                    <div class="kpi-card" style="border-color: {color};">
                        <div style="font-size: 2rem;">{emoji}</div>
                        <div class="kpi-value" style="color: {color};">{value}</div>
                        <div class="kpi-label">{label}</div>
                    </div>
                    """, unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Dashboard sections
            dashboard_tab1, dashboard_tab2, dashboard_tab3, dashboard_tab4 = st.tabs(
                ["📊 Numeric Analysis", "📋 Categorical Analysis", "🔗 Correlation", "🎯 Custom Plots"]
            )
            
            # Numeric Analysis
            with dashboard_tab1:
                st.markdown('<h3 class="section-header">Numeric Columns Analysis</h3>', unsafe_allow_html=True)
                numeric_cols = get_numeric_columns(df)
                
                if numeric_cols:
                    selected_numeric = st.selectbox(
                        "🔢 Select numeric column:",
                        numeric_cols,
                        key="numeric_select"
                    )
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.plotly_chart(
                            create_histogram(df, selected_numeric),
                            use_container_width=True
                        )
                    
                    with col2:
                        st.plotly_chart(
                            create_boxplot(df, selected_numeric),
                            use_container_width=True
                        )
                    
                    # Statistics
                    st.markdown('<h4 style="color: #f1f5f9;">📈 Column Statistics</h4>', unsafe_allow_html=True)
                    stats = get_statistics(df, selected_numeric)
                    stats_df = pd.DataFrame(stats.items(), columns=['Metric', 'Value'])
                    st.dataframe(stats_df, use_container_width=True, hide_index=True)
                else:
                    st.info("ℹ️ No numeric columns found in dataset.")
            
            # Categorical Analysis
            with dashboard_tab2:
                st.markdown('<h3 class="section-header">Categorical Columns Analysis</h3>', unsafe_allow_html=True)
                categorical_cols = get_categorical_columns(df)
                
                if categorical_cols:
                    selected_categorical = st.selectbox(
                        "📝 Select categorical column:",
                        categorical_cols,
                        key="categorical_select"
                    )
                    
                    top_n = st.slider("Number of top categories to display:", 5, 20, 10, key="cat_slider")
                    
                    st.plotly_chart(
                        create_bar_chart(df, selected_categorical, top_n),
                        use_container_width=True
                    )
                    
                    # Statistics
                    st.markdown('<h4 style="color: #f1f5f9;">📊 Column Statistics</h4>', unsafe_allow_html=True)
                    stats = get_statistics(df, selected_categorical)
                    stats_df = pd.DataFrame(stats.items(), columns=['Metric', 'Value'])
                    st.dataframe(stats_df, use_container_width=True, hide_index=True)
                else:
                    st.info("ℹ️ No categorical columns found in dataset.")
            
            # Correlation Analysis
            with dashboard_tab3:
                st.markdown('<h3 class="section-header">Correlation Analysis</h3>', unsafe_allow_html=True)
                numeric_cols = get_numeric_columns(df)
                
                if len(numeric_cols) >= 2:
                    corr_fig = create_correlation_heatmap(df)
                    if corr_fig:
                        st.plotly_chart(corr_fig, use_container_width=True)
                else:
                    st.info("ℹ️ At least 2 numeric columns are required for correlation analysis.")
            
            # Custom Plots
            with dashboard_tab4:
                st.markdown('<h3 class="section-header">Custom Scatter Plot</h3>', unsafe_allow_html=True)
                numeric_cols = get_numeric_columns(df)
                categorical_cols = get_categorical_columns(df)
                
                if len(numeric_cols) >= 2:
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        x_col = st.selectbox("📍 X-axis:", numeric_cols, key="scatter_x")
                    
                    with col2:
                        y_col = st.selectbox("📍 Y-axis:", numeric_cols, index=1 if len(numeric_cols) > 1 else 0, key="scatter_y")
                    
                    with col3:
                        color_col = st.selectbox(
                            "🎨 Color by (optional):",
                            [None] + categorical_cols,
                            key="scatter_color"
                        )
                    
                    from modules.visualization import create_scatter_plot
                    scatter_fig = create_scatter_plot(df, x_col, y_col, color_col)
                    st.plotly_chart(scatter_fig, use_container_width=True)
                else:
                    st.info("ℹ️ At least 2 numeric columns are required for scatter plots.")
        
        # ============ TAB 2: DATA PREVIEW ============
        with tab2:
            st.markdown('<h2 class="section-header">📋 Dataframe Preview</h2>', unsafe_allow_html=True)
            st.dataframe(df, use_container_width=True, hide_index=False)
        
        # ============ TAB 3: STATISTICS ============
        with tab3:
            st.markdown('<h2 class="section-header">🔍 Detailed Statistics</h2>', unsafe_allow_html=True)
            
            info_df = get_dataset_info(df)
            st.dataframe(info_df, use_container_width=True, hide_index=True)
            
            # Download button for info
            csv_info = info_df.to_csv(index=False)
            st.download_button(
                label="📥 Download Column Info as CSV",
                data=csv_info,
                file_name="column_info.csv",
                mime="text/csv"
            )
        
        # ============ TAB 4: KPIs ============
        with tab4:
            st.markdown('<h2 class="section-header">📌 Key Metrics Overview</h2>', unsafe_allow_html=True)
            
            kpis = create_kpi_cards(df)
            
            metric_col1, metric_col2 = st.columns(2)
            
            with metric_col1:
                st.markdown('<h4 style="color: #f1f5f9; margin-top: 0;">📊 Dataset Size</h4>', unsafe_allow_html=True)
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, #1e293b, #0f172a); 
                            border: 2px solid #6366f1; border-radius: 12px; 
                            padding: 20px; margin: 10px 0;'>
                    <div style='font-size: 1.3rem; color: #f1f5f9; margin: 10px 0;'>
                        <strong>📈 Rows:</strong> {kpis['total_rows']:,}
                    </div>
                    <div style='font-size: 1.3rem; color: #f1f5f9;'>
                        <strong>📊 Columns:</strong> {kpis['total_columns']}
                    </div>
                </div>
                <div style='background: linear-gradient(135deg, #1e293b, #0f172a); 
                            border: 2px solid #8b5cf6; border-radius: 12px; 
                            padding: 20px; margin: 10px 0;'>
                    <div style='font-size: 1.3rem; color: #f1f5f9;'>
                        <strong>💾 Memory Usage:</strong> {kpis['memory_mb']:.2f} MB
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with metric_col2:
                st.markdown('<h4 style="color: #f1f5f9; margin-top: 0;">📝 Data Composition</h4>', unsafe_allow_html=True)
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, #1e293b, #0f172a); 
                            border: 2px solid #14b8a6; border-radius: 12px; 
                            padding: 20px; margin: 10px 0;'>
                    <div style='font-size: 1.3rem; color: #f1f5f9; margin: 10px 0;'>
                        <strong>🔢 Numeric Columns:</strong> {kpis['numeric_columns']}
                    </div>
                    <div style='font-size: 1.3rem; color: #f1f5f9;'>
                        <strong>📋 Categorical Columns:</strong> {kpis['categorical_columns']}
                    </div>
                </div>
                <div style='background: linear-gradient(135deg, #1e293b, #0f172a); 
                            border: 2px solid #ef4444; border-radius: 12px; 
                            padding: 20px; margin: 10px 0;'>
                    <div style='font-size: 1.3rem; color: #f1f5f9;'>
                        <strong>⚠️ Missing Values:</strong> {kpis['missing_values']:,}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            # Missing data visualization
            st.markdown("---")
            st.markdown('<h4 style="color: #f1f5f9;">📊 Missing Data Analysis</h4>', unsafe_allow_html=True)
            missing_data = pd.DataFrame({
                'Column': df.columns,
                'Missing Count': df.isnull().sum(),
                'Missing %': (df.isnull().sum() / len(df) * 100).round(2)
            })
            missing_data = missing_data[missing_data['Missing Count'] > 0]
            
            if len(missing_data) > 0:
                st.dataframe(missing_data, use_container_width=True, hide_index=True)
            else:
                st.success("✅ No missing values found in dataset!")
    
    except Exception as e:
        st.error(f"❌ Error loading file: {str(e)}")
        st.info("Please make sure your file is a valid CSV format.")

else:
    st.markdown("""
    <div style='text-align: center; padding: 50px 20px;'>
        <div style='font-size: 4rem; margin-bottom: 20px;'>📤</div>
        <h2 style='color: #cbd5e1; margin-bottom: 20px;'>Upload Your Dataset to Get Started</h2>
        <p style='color: #94a3b8; font-size: 1.1rem;'>Select a CSV file from the sidebar to unlock powerful data analysis capabilities</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Display sample information
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #1e293b, #0f172a); 
                    border: 2px solid #6366f1; border-radius: 12px; 
                    padding: 25px; text-align: center;'>
            <div style='font-size: 2.5rem; margin-bottom: 10px;'>📊</div>
            <h3 style='color: #f1f5f9; margin: 10px 0;'>Dashboard</h3>
            <p style='color: #94a3b8;'>Interactive Plotly visualizations with KPI metrics</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #1e293b, #0f172a); 
                    border: 2px solid #ec4899; border-radius: 12px; 
                    padding: 25px; text-align: center;'>
            <div style='font-size: 2.5rem; margin-bottom: 10px;'>📈</div>
            <h3 style='color: #f1f5f9; margin: 10px 0;'>Analytics</h3>
            <p style='color: #94a3b8;'>Histograms, box plots & correlation analysis</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #1e293b, #0f172a); 
                    border: 2px solid #14b8a6; border-radius: 12px; 
                    padding: 25px; text-align: center;'>
            <div style='font-size: 2.5rem; margin-bottom: 10px;'>🔍</div>
            <h3 style='color: #f1f5f9; margin: 10px 0;'>Insights</h3>
            <p style='color: #94a3b8;'>Detailed statistics & missing value analysis</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    with st.expander("ℹ️ Features & How to Use", expanded=True):
        st.markdown("""
        ### 🎯 InsightGPT v2 Features
        
        **Dashboard Tab**
        - 📊 KPI Cards - Quick overview of dataset metrics
        - 📈 Numeric Analysis - Histograms and box plots
        - 📋 Categorical Analysis - Bar charts with top-N filtering
        - 🔗 Correlation - Heatmap of numeric relationships
        - 🎨 Custom Plots - Create scatter plots with color coding
        
        **Data Preview Tab**
        - Browse complete dataset in interactive table
        
        **Statistics Tab**
        - Column analysis with data types
        - Export as CSV
        
        **KPIs Tab**
        - Comprehensive metrics overview
        - Missing data analysis
        
        ### 🚀 Getting Started
        
        1. **Upload CSV**: Use the sidebar file uploader
        2. **Select Tab**: Choose your analysis type
        3. **Explore**: Use dropdowns and sliders to customize
        4. **Export**: Download results as needed
        
        ### 📝 Sample Data
        
        **Use `sample_data/sample_employees.csv`** to test all features:
        - 10 employee records
        - 6 columns: Name, Age, Salary, Department, Years_Experience, Bonus
        
        ---
        
        **Supported File Types:** CSV  
        **Max File Size:** ~100MB  
        **Encoding:** UTF-8 or Latin-1  
        
        **Try it now:** Upload a CSV file to see all features in action.
        """)
        
       