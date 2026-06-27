"""
Visualization Module
Reusable functions for creating interactive Plotly charts and KPI cards
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import streamlit as st


@st.cache_data
def create_kpi_cards(df):
    """
    Create KPI metrics for the dataset.
    
    Args:
        df (pandas.DataFrame): Input dataframe
    
    Returns:
        dict: Dictionary with KPI metrics
    """
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    
    kpis = {
        'total_rows': df.shape[0],
        'total_columns': df.shape[1],
        'numeric_columns': len(numeric_cols),
        'categorical_columns': df.select_dtypes(include=['object']).shape[1],
        'missing_values': df.isnull().sum().sum(),
        'memory_mb': df.memory_usage(deep=True).sum() / 1024**2
    }
    return kpis


@st.cache_data
def create_histogram(df, column, nbins=30):
    """
    Create an interactive histogram for a numeric column.
    
    Args:
        df (pandas.DataFrame): Input dataframe
        column (str): Column name
        nbins (int): Number of bins
    
    Returns:
        plotly.graph_objects.Figure: Histogram figure
    """
    fig = px.histogram(
        df,
        x=column,
        nbins=nbins,
        title=f"📊 Distribution of {column}",
        labels={column: column},
        color_discrete_sequence=['#06b6d4']
    )
    
    fig.update_layout(
        template='plotly_dark',
        showlegend=False,
        hovermode='x unified',
        plot_bgcolor='rgba(30, 41, 59, 0.5)',
        paper_bgcolor='rgba(15, 23, 42, 0)',
        height=450,
        font=dict(size=12, color='#f1f5f9'),
        title_font_size=16,
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    fig.update_traces(marker_line_color='#2c3e50')
    
    return fig


@st.cache_data
def create_boxplot(df, column):
    """
    Create an interactive box plot for a numeric column.
    
    Args:
        df (pandas.DataFrame): Input dataframe
        column (str): Column name
    
    Returns:
        plotly.graph_objects.Figure: Box plot figure
    """
    fig = px.box(
        df,
        y=column,
        title=f"📦 Box Plot of {column}",
        labels={column: column},
        color_discrete_sequence=['#f87171']
    )
    
    fig.update_layout(
        template='plotly_dark',
        showlegend=False,
        hovermode='y unified',
        plot_bgcolor='rgba(30, 41, 59, 0.5)',
        paper_bgcolor='rgba(15, 23, 42, 0)',
        height=450,
        font=dict(size=12, color='#f1f5f9'),
        title_font_size=16,
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig


@st.cache_data
def create_correlation_heatmap(df):
    """
    Create an interactive correlation heatmap for numeric columns.
    
    Args:
        df (pandas.DataFrame): Input dataframe
    
    Returns:
        plotly.graph_objects.Figure: Heatmap figure
    """
    numeric_df = df.select_dtypes(include=[np.number])
    
    if numeric_df.shape[1] < 2:
        return None
    
    corr_matrix = numeric_df.corr()
    
    fig = px.imshow(
        corr_matrix,
        labels=dict(color="Correlation"),
        x=corr_matrix.columns,
        y=corr_matrix.columns,
        color_continuous_scale='Viridis',
        zmin=-1,
        zmax=1,
        title="🔗 Correlation Matrix Heatmap"
    )
    
    fig.update_layout(
        template='plotly_dark',
        plot_bgcolor='rgba(30, 41, 59, 0.5)',
        paper_bgcolor='rgba(15, 23, 42, 0)',
        height=550,
        xaxis_tickangle=-45,
        font=dict(size=11, color='#f1f5f9'),
        title_font_size=16,
        margin=dict(l=100, r=100, t=80, b=100)
    )
    
    return fig


@st.cache_data
def create_bar_chart(df, column, top_n=10):
    """
    Create an interactive bar chart for a categorical column.
    
    Args:
        df (pandas.DataFrame): Input dataframe
        column (str): Column name
        top_n (int): Number of top categories to display
    
    Returns:
        plotly.graph_objects.Figure: Bar chart figure
    """
    value_counts = df[column].value_counts().head(top_n)
    
    fig = px.bar(
        x=value_counts.values,
        y=value_counts.index,
        orientation='h',
        title=f"📊 Top {top_n} Values in {column}",
        labels={'x': 'Count', 'y': column},
        color=value_counts.values,
        color_continuous_scale='Spectral'
    )
    
    fig.update_layout(
        template='plotly_dark',
        showlegend=False,
        hovermode='y unified',
        plot_bgcolor='rgba(30, 41, 59, 0.5)',
        paper_bgcolor='rgba(15, 23, 42, 0)',
        height=450,
        yaxis={'categoryorder': 'total ascending'},
        font=dict(size=12, color='#f1f5f9'),
        title_font_size=16,
        margin=dict(l=150, r=50, t=80, b=50)
    )
    
    return fig


@st.cache_data
def create_scatter_plot(df, x_col, y_col, color_col=None):
    """
    Create an interactive scatter plot.
    
    Args:
        df (pandas.DataFrame): Input dataframe
        x_col (str): X-axis column name
        y_col (str): Y-axis column name
        color_col (str): Optional column for color coding
    
    Returns:
        plotly.graph_objects.Figure: Scatter plot figure
    """
    fig = px.scatter(
        df,
        x=x_col,
        y=y_col,
        color=color_col,
        title=f"🎯 {x_col} vs {y_col}",
        labels={x_col: x_col, y_col: y_col},
        color_discrete_sequence=px.colors.qualitative.Plotly
    )
    
    fig.update_layout(
        template='plotly_dark',
        hovermode='closest',
        plot_bgcolor='rgba(30, 41, 59, 0.5)',
        paper_bgcolor='rgba(15, 23, 42, 0)',
        height=450,
        font=dict(size=12, color='#f1f5f9'),
        title_font_size=16,
        margin=dict(l=50, r=50, t=80, b=50)
    )
    
    return fig


def get_numeric_columns(df):
    """Get list of numeric columns from dataframe."""
    return df.select_dtypes(include=[np.number]).columns.tolist()


def get_categorical_columns(df):
    """Get list of categorical columns from dataframe."""
    return df.select_dtypes(include=['object']).columns.tolist()


@st.cache_data
def get_statistics(df, column):
    """
    Get descriptive statistics for a column.
    
    Args:
        df (pandas.DataFrame): Input dataframe
        column (str): Column name
    
    Returns:
        dict: Statistics dictionary
    """
    if df[column].dtype in [np.number]:
        stats = {
            'Mean': df[column].mean(),
            'Median': df[column].median(),
            'Std Dev': df[column].std(),
            'Min': df[column].min(),
            'Max': df[column].max(),
            'Q1': df[column].quantile(0.25),
            'Q3': df[column].quantile(0.75)
        }
    else:
        stats = {
            'Unique Values': df[column].nunique(),
            'Most Common': df[column].mode()[0] if not df[column].mode().empty else 'N/A',
            'Null Values': df[column].isnull().sum()
        }
    
    return stats
