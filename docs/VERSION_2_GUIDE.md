# InsightGPT v2 - Dashboard Guide

## Overview

InsightGPT v2 introduces a comprehensive interactive dashboard with professional Plotly visualizations for advanced data exploration and analysis.

## Main Features

### 1. KPI Cards Dashboard
Displays six key metrics at a glance:
- **📊 Total Rows** - Dataset size
- **📈 Columns** - Number of variables
- **🔢 Numeric** - Count of numeric columns
- **📝 Categorical** - Count of text/categorical columns
- **⚠️ Missing** - Total missing values
- **💾 Memory** - Dataset memory usage in MB

## Tab Structure

### Dashboard Tab (Primary)

#### Numeric Analysis Sub-Tab
**Features:**
- Dropdown to select numeric columns
- Interactive Histogram with customizable bins
- Box Plot for statistical analysis
- Summary statistics (Mean, Median, Std Dev, Min, Max, Q1, Q3)

**Use Cases:**
- Distribution analysis
- Outlier detection
- Statistical summaries
- Variable range investigation

#### Categorical Analysis Sub-Tab
**Features:**
- Dropdown to select categorical columns
- Slider to choose top-N categories (5-20)
- Horizontal bar chart with value counts
- Summary statistics (unique values, mode, nulls)

**Use Cases:**
- Category frequency analysis
- Data quality assessment
- Category importance ranking

#### Correlation Analysis Sub-Tab
**Features:**
- Correlation heatmap for all numeric columns
- Color-coded from -1 (negative) to +1 (positive)
- Interactive cell highlighting

**Requirements:**
- Minimum 2 numeric columns

**Use Cases:**
- Identify relationships between variables
- Detect multicollinearity
- Feature selection for modeling

#### Custom Plots Sub-Tab
**Features:**
- Scatter plot with user-selected axes
- Optional color coding by categorical variable
- Zoom and pan capabilities

**Use Cases:**
- Bivariate relationship exploration
- Pattern identification
- Segment visualization

### Data Preview Tab
- Complete dataset view
- Sortable columns
- Search functionality
- Responsive table

### Statistics Tab
- Column information table:
  - Column Name
  - Data Type
  - Non-Null Count
  - Null Count
  - Null Percentage
- Export column info as CSV

### KPIs Tab
- Expanded KPI overview
- Dataset size details
- Data composition breakdown
- Missing data analysis table
- Success indicator when no missing values

## Workflow Examples

### Workflow 1: Data Quality Check
1. Upload CSV file
2. Go to KPIs tab
3. Check missing data analysis
4. Review total missing values
5. Identify columns with data quality issues

### Workflow 2: Distribution Analysis
1. Upload CSV file
2. Go to Dashboard → Numeric Analysis
3. Select numeric column
4. View histogram for shape
5. Check box plot for outliers
6. Review statistics table

### Workflow 3: Correlation Analysis
1. Upload CSV file
2. Go to Dashboard → Correlation
3. Identify strong correlations (dark red/blue)
4. Plan feature selection strategy
5. Export column info if needed

### Workflow 4: Category Deep-Dive
1. Upload CSV file
2. Go to Dashboard → Categorical Analysis
3. Select category column
4. Adjust top-N slider
5. Analyze frequency distribution
6. Check unique value count

## Color Scheme

| Element | Color | Hex Code |
|---------|-------|----------|
| Histograms | Blue | #3498db |
| Box Plots | Red | #e74c3c |
| Bar Charts | Green | #2ecc71 |
| Correlation Positive | Dark Red | - |
| Correlation Negative | Light Blue | - |
| Neutral | Dark Gray | #2c3e50 |

## Performance Features

- **Caching**: All visualizations are cached for instant interactions
- **Responsive**: Charts adapt to screen size automatically
- **Interactive**: Hover, zoom, and pan on all Plotly charts
- **Export**: Download any chart as PNG directly from Plotly toolbar

## Keyboard Shortcuts

| Action | Shortcut |
|--------|----------|
| Save Screenshot | Click camera icon on chart |
| Download Data | Use Plotly menu on chart |
| Reset Zoom | Double-click on chart |
| Pan View | Click and drag chart |

## Tips & Tricks

### Numeric Analysis
- Use **histograms to detect skewness**
- **Box plots show outliers** as individual points
- High standard deviation indicates **wide data spread**

### Categorical Analysis
- **Adjust top-N slider** to see long tail categories
- **Imbalanced categories** suggest data quality issues
- **High unique values** might indicate ID or other unique fields

### Correlation Analysis
- **Values close to ±1** indicate strong relationships
- **Values close to 0** indicate weak relationships
- Symmetric matrix - review once

### Scatter Plots
- **Tight clusters** indicate strong relationships
- **Spread patterns** suggest weak or no relationship
- **Color coding** reveals hidden segments or patterns

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Histogram looks uniform | Data might be random or categorical |
| All correlations are ~0 | Variables are independent |
| Missing columns in dropdown | Column is wrong data type |
| Chart won't load | File might be too large - try subset |
| Scatter plot with 1 point | Only one unique value in column |

## Data Requirements

- **Format**: CSV files only
- **Size**: Recommended < 100MB
- **Encoding**: UTF-8 or Latin-1
- **Structure**: First row should contain headers

## Supported Data Types

| Type | Visualization |
|------|----------------|
| int, float | Histogram, Box Plot, Scatter |
| bool | Bar Chart, Filter only |
| object/string | Bar Chart, Scatter (color) |
| datetime | Limited support |

## Next Steps

- Experiment with the sample data
- Try uploading your own datasets
- Use the custom scatter plot for advanced analysis
- Download column info for documentation

## Support Files

- **sample_data/sample_employees.csv** - Starter dataset
- **docs/VISUALIZATION_REFERENCE.md** - Technical documentation
- **docs/QUICKSTART.md** - Quick setup guide
