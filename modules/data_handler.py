"""
Data Handler Module
Handles CSV file operations and data analysis
"""

import pandas as pd
import streamlit as st


@st.cache_data
def load_csv(uploaded_file):
    """
    Load a CSV file and return a pandas DataFrame.
    
    Args:
        uploaded_file: Streamlit uploaded file object
    
    Returns:
        pandas.DataFrame: Loaded data
    """
    try:
        df = pd.read_csv(uploaded_file, encoding='utf-8')
        return df
    except UnicodeDecodeError:
        # Try with different encoding
        df = pd.read_csv(uploaded_file, encoding='latin-1')
        return df
    except Exception as e:
        raise ValueError(f"Failed to load CSV: {str(e)}")


@st.cache_data
def get_dataset_info(df):
    """
    Extract column information from a DataFrame.
    
    Args:
        df (pandas.DataFrame): Input dataframe
    
    Returns:
        pandas.DataFrame: DataFrame with column names, data types, and null counts
    """
    info_data = {
        'Column Name': list(df.columns),
        'Data Type': [str(dtype) for dtype in df.dtypes],
        'Non-Null Count': df.count().values.tolist(),
        'Null Count': df.isnull().sum().values.tolist(),
        'Null %': [(val / len(df) * 100) for val in df.isnull().sum().values]
    }
    
    return pd.DataFrame(info_data)
