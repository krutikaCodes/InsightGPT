# Visualization Module Reference

## Overview

The `visualization.py` module contains reusable functions for creating professional, interactive Plotly visualizations in InsightGPT.

## Cached Functions

All functions use `@st.cache_data` decorator for performance optimization.

## Functions

### KPI Cards

```python
create_kpi_cards(df)
```

Generates key performance indicators for a dataset.

**Parameters:**
- `df` (DataFrame): Input dataframe

**Returns:**
- `dict`: Dictionary with keys:
  - `total_rows`: Number of rows
  - `total_columns`: Number of columns
  - `numeric_columns`: Count of numeric columns
  - `categorical_columns`: Count of categorical columns
  - `missing_values`: Total missing values
  - `memory_mb`: Memory usage in MB

**Example:**
```python
kpis = create_kpi_cards(df)
st.metric("Rows", kpis['total_rows'])
```

---

### Histograms

```python
create_histogram(df, column, nbins=30)
```

Creates an interactive histogram for numeric columns.

**Parameters:**
- `df` (DataFrame): Input dataframe
- `column` (str): Column name
- `nbins` (int): Number of bins (default: 30)

**Returns:**
- `plotly.graph_objects.Figure`: Histogram figure

**Features:**
- Customizable bin count
- Hover information
- Professional styling

**Example:**
```python
fig = create_histogram(df, 'Age', nbins=20)
st.plotly_chart(fig)
```

---

### Box Plots

```python
create_boxplot(df, column)
```

Creates a statistical box plot for numeric columns.

**Parameters:**
- `df` (DataFrame): Input dataframe
- `column` (str): Column name

**Returns:**
- `plotly.graph_objects.Figure`: Box plot figure

**Features:**
- Shows median, quartiles, and outliers
- Interactive hovering
- Professional red color scheme

**Example:**
```python
fig = create_boxplot(df, 'Salary')
st.plotly_chart(fig)
```

---

### Correlation Heatmap

```python
create_correlation_heatmap(df)
```

Creates a correlation matrix heatmap for numeric columns.

**Parameters:**
- `df` (DataFrame): Input dataframe

**Returns:**
- `plotly.graph_objects.Figure`: Heatmap figure or None

**Features:**
- Red-Blue diverging color scale
- Range: -1 to 1
- Interactive annotations
- Returns None if fewer than 2 numeric columns

**Example:**
```python
fig = create_correlation_heatmap(df)
if fig:
    st.plotly_chart(fig)
```

---

### Bar Charts

```python
create_bar_chart(df, column, top_n=10)
```

Creates a horizontal bar chart for categorical columns.

**Parameters:**
- `df` (DataFrame): Input dataframe
- `column` (str): Column name
- `top_n` (int): Number of top categories to display (default: 10)

**Returns:**
- `plotly.graph_objects.Figure`: Bar chart figure

**Features:**
- Horizontal orientation for readability
- Customizable top-N filtering
- Sorted by value count
- Green color scheme

**Example:**
```python
fig = create_bar_chart(df, 'Department', top_n=5)
st.plotly_chart(fig)
```

---

### Scatter Plots

```python
create_scatter_plot(df, x_col, y_col, color_col=None)
```

Creates an interactive scatter plot with optional color grouping.

**Parameters:**
- `df` (DataFrame): Input dataframe
- `x_col` (str): X-axis column name
- `y_col` (str): Y-axis column name
- `color_col` (str): Optional column for color coding

**Returns:**
- `plotly.graph_objects.Figure`: Scatter plot figure

**Features:**
- Bivariate analysis
- Optional categorical grouping
- Interactive hover information
- Zoom and pan capabilities

**Example:**
```python
fig = create_scatter_plot(df, 'Age', 'Salary', color_col='Department')
st.plotly_chart(fig)
```

---

## Utility Functions

### Get Numeric Columns

```python
get_numeric_columns(df)
```

Returns list of numeric column names.

**Parameters:**
- `df` (DataFrame): Input dataframe

**Returns:**
- `list`: Column names with numeric data types

---

### Get Categorical Columns

```python
get_categorical_columns(df)
```

Returns list of categorical column names.

**Parameters:**
- `df` (DataFrame): Input dataframe

**Returns:**
- `list`: Column names with object (string) data types

---

### Get Statistics

```python
get_statistics(df, column)
```

Generates descriptive statistics for a column.

**Parameters:**
- `df` (DataFrame): Input dataframe
- `column` (str): Column name

**Returns:**
- `dict`: Statistics dictionary

**For Numeric Columns:**
- Mean, Median, Std Dev
- Min, Max
- Q1, Q3

**For Categorical Columns:**
- Unique Values count
- Most Common value
- Null Values count

**Example:**
```python
stats = get_statistics(df, 'Salary')
for key, value in stats.items():
    st.write(f"{key}: {value}")
```

---

## Design Features

### Color Scheme
- Primary: Blue (#3498db)
- Secondary: Red (#e74c3c)
- Success: Green (#2ecc71)
- Neutral: Dark gray (#2c3e50)

### Responsive Design
- All charts use `use_container_width=True`
- Adaptive height based on content
- Mobile-friendly layouts

### Performance
- Functions decorated with `@st.cache_data`
- Cached results reused across interactions
- No redundant calculations

### Interactivity
- Hover tooltips on all charts
- Zoom and pan capabilities
- Download chart as PNG
- Responsive to user selections

## Integration Example

```python
import streamlit as st
from modules.visualization import *

# Load data
df = load_csv(uploaded_file)

# Display KPIs
kpis = create_kpi_cards(df)
st.metric("Rows", kpis['total_rows'])

# Numeric analysis
numeric_cols = get_numeric_columns(df)
selected = st.selectbox("Select column:", numeric_cols)

col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(create_histogram(df, selected))
with col2:
    st.plotly_chart(create_boxplot(df, selected))

# Statistics
stats = get_statistics(df, selected)
st.dataframe(pd.DataFrame(stats.items()))
```

## Tips & Best Practices

1. **Always check for null/empty data** before visualizing
2. **Use `@st.cache_data`** on custom wrapper functions
3. **Handle edge cases** (e.g., single unique value)
4. **Use meaningful column names** for clear labels
5. **Test with diverse datasets** to ensure robustness
