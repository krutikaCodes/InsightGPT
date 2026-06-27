# InsightGPT

An interactive Streamlit-based application for CSV data exploration and analysis with professional Plotly visualizations.

## Version 2 Features

- 📊 **Interactive Dashboard** - Comprehensive data visualization hub
- 📤 **Upload CSV Files** - Easily upload CSV datasets
- 👀 **Preview Data** - View data in an interactive table
- 📈 **KPI Cards** - At-a-glance metrics (rows, columns, memory, etc.)
- 📊 **Histograms** - Distribution analysis for numeric columns
- 📦 **Box Plots** - Statistical summaries and outlier detection
- 🔗 **Correlation Heatmap** - Identify relationships between numeric columns
- 📊 **Bar Charts** - Categorical data analysis with customizable top-N
- 🎯 **Custom Scatter Plots** - Bivariate analysis with optional color coding
- 📊 **Statistics** - Detailed metrics for each column
- 📥 **Export Options** - Download column information as CSV

## Project Structure

```
InsightGPT/
├── app.py                          # Main Streamlit application
├── config.py                       # Configuration settings
├── requirements.txt                # Project dependencies
├── .gitignore                      # Git ignore file
├── README.md                       # This file
│
├── modules/
│   ├── __init__.py                # Package init
│   ├── data_handler.py            # CSV loading & data processing
│   └── visualization.py           # Reusable Plotly components
│
├── sample_data/
│   └── sample_employees.csv       # Sample CSV for testing
│
├── docs/
│   ├── VERSION_2_GUIDE.md         # Dashboard documentation
│   ├── QUICKSTART.md              # Quick start instructions
│   └── VISUALIZATION_REFERENCE.md # Visualization functions reference
│
└── .streamlit/
    └── config.toml                # Streamlit configuration
```

## Installation

1. **Create virtual environment:**
   ```bash
   python -m venv venv
   ```

2. **Activate virtual environment:**
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Usage

### Dashboard Tab
1. **KPI Cards** - Immediate overview of dataset metrics
2. **Numeric Analysis** - Histograms and box plots with statistics
3. **Categorical Analysis** - Bar charts with customizable top categories
4. **Correlation Analysis** - Heatmap showing relationships between numeric columns
5. **Custom Plots** - Create custom scatter plots with optional color coding

### Data Preview Tab
- Browse the complete dataset in an interactive table

### Statistics Tab
- Analyze column information (names, types, null values)
- Export column analysis as CSV

### KPIs Tab
- Comprehensive metrics overview
- Missing data analysis

## Sample Data

A sample employee dataset is included in `sample_data/sample_employees.csv` for testing:
- 10 employee records
- 6 columns: Name, Age, Salary, Department, Years_Experience, Bonus

## Requirements

- Python 3.8+
- Streamlit >= 1.28.0
- Pandas >= 2.0.0
- NumPy >= 1.24.0
- Plotly >= 5.17.0
- Scikit-learn >= 1.3.0

## Modules

### `data_handler.py`
- `load_csv()` - Loads CSV with error handling and encoding fallback
- `get_dataset_info()` - Extracts comprehensive column information

### `visualization.py`
- `create_kpi_cards()` - Generate KPI metrics
- `create_histogram()` - Interactive histogram with customizable bins
- `create_boxplot()` - Statistical box plot
- `create_correlation_heatmap()` - Numeric correlation analysis
- `create_bar_chart()` - Categorical data visualization
- `create_scatter_plot()` - Bivariate analysis with optional grouping
- `get_numeric_columns()` - Extract numeric columns
- `get_categorical_columns()` - Extract categorical columns
- `get_statistics()` - Descriptive statistics for any column

## Professional Design Features

- ✨ **Responsive Layout** - Adapts to different screen sizes
- 🎨 **Consistent Color Scheme** - Professional Plotly themes
- ⚡ **Performance Optimized** - Uses Streamlit caching for fast interactions
- 📊 **Interactive Charts** - Hover, zoom, and pan capabilities
- 🔄 **Reusable Components** - Modular visualization functions

## Future Enhancements

- Data cleaning and transformation tools
- Advanced filtering and sorting
- Machine learning model integration
- Time-series analysis
- Export to multiple formats (Excel, PDF)
- Comparison of multiple datasets
- Data quality scoring
