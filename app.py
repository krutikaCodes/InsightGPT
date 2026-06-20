"""
InsightGPT - Version 1
Main Streamlit Application Entry Point

Features:
- Upload CSV file
- Display dataframe preview
- Show dataset dimensions
- Show column names and data types
"""

import streamlit as st
import pandas as pd
from modules.data_handler import load_csv, get_dataset_info

# Page configuration MUST be first
st.set_page_config(
    page_title="InsightGPT",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Title and description
st.title("📊 InsightGPT - Version 1")
st.markdown("**Upload and explore CSV datasets with ease**") 

# Sidebar
st.sidebar.header("Upload Dataset")
uploaded_file = st.sidebar.file_uploader(
    "Choose a CSV file",
    type=["csv"],
    help="Upload a CSV file to begin analysis"
)

# Main content
if uploaded_file is not None:
    try:
        # Load the CSV file
        df = load_csv(uploaded_file)
        
        # Create tabs for different views
        tab1, tab2, tab3 = st.tabs(["Preview", "Dataset Info", "Column Details"])
        
        # Tab 1: Dataframe Preview
        with tab1:
            st.subheader("📋 Dataframe Preview")
            st.dataframe(df, use_container_width=True, hide_index=False)
        
        # Tab 2: Dataset Dimensions and Overview
        with tab2:
            st.subheader("📈 Dataset Dimensions")
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Rows", df.shape[0])
            with col2:
                st.metric("Columns", df.shape[1])
            
            st.markdown("---")
            st.write(f"**Total Size:** {df.shape[0]} rows × {df.shape[1]} columns")
            
            # Display memory usage
            memory_usage = df.memory_usage(deep=True).sum() / 1024**2
            st.write(f"**Memory Usage:** {memory_usage:.2f} MB")
        
        # Tab 3: Column Information
        with tab3:
            st.subheader("🔍 Column Names and Data Types")
            
            info_df = get_dataset_info(df)
            st.dataframe(info_df, use_container_width=True, hide_index=True)
            
            # Download button for info
            csv_info = info_df.to_csv(index=False)
            st.download_button(
                label="Download Column Info as CSV",
                data=csv_info,
                file_name="column_info.csv",
                mime="text/csv"
            )
    
    except Exception as e:
        st.error(f"❌ Error loading file: {str(e)}")
        st.info("Please make sure your file is a valid CSV format.")

else:
    st.info("👈 Please upload a CSV file to get started")
    
    # Display sample information
    with st.expander("ℹ️ About InsightGPT v1"):
        st.markdown("""
        **Features:**
        - 📤 Upload CSV files
        - 👀 Preview data
        - 📊 View dataset dimensions
        - 🔍 Analyze column information
        
        **Supported file types:** CSV
        
        **Sample data:** Use `sample_data/sample_employees.csv` to test!
        """)
