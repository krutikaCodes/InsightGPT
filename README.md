# InsightGPT

A Streamlit-based application for CSV data exploration and analysis.

## Version 1 Features

- 📤 **Upload CSV Files** - Easily upload CSV datasets
- 👀 **Preview Data** - View data in an interactive table
- 📊 **Dataset Dimensions** - See rows and columns count
- 🔍 **Column Analysis** - Analyze column names, data types, and null values

## Project Structure

```
InsightGPT/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Project dependencies
├── README.md                 # This file
├── modules/
│   ├── __init__.py          # Package init
│   └── data_handler.py      # Data loading and processing
├── sample_data/
│   └── sample_employees.csv # Sample CSV for testing
└── docs/                    # Documentation folder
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

1. Click **"Browse files"** in the sidebar
2. Select a CSV file from your computer
3. View the data preview, dimensions, and column information in different tabs
4. Download column info as CSV if needed

## Sample Data

A sample employee dataset is included in `sample_data/sample_employees.csv` for testing.

## Requirements

- Python 3.8+
- Streamlit >= 1.28.0
- Pandas >= 2.0.0
- NumPy >= 1.24.0
