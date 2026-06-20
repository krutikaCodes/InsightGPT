# Quick Start Guide

## Get Started in 3 Steps

### Step 1: Set Up Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
streamlit run app.py
```

The app will open automatically at `http://localhost:8501`

---

## Testing the App

1. **Use the sample data:**
   - In the sidebar, click "Browse files"
   - Navigate to `sample_data/sample_employees.csv`
   - Click "Open"

2. **Explore the tabs:**
   - **Preview**: See the full dataset in a table
   - **Dataset Info**: View row and column counts
   - **Column Details**: Analyze column data types and null values

3. **Download Results:**
   - Click "Download Column Info as CSV" to export column analysis

---

## Tips

- The app supports any CSV file
- Large files may take a moment to load
- Data is not stored; each session is independent
- Use the sample data first to familiarize yourself with the interface

---

## Need Help?

See [VERSION_1_GUIDE.md](VERSION_1_GUIDE.md) for detailed documentation.
