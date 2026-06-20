# InsightGPT v1 Documentation

## Overview

InsightGPT v1 is a Streamlit-based application designed to help users quickly explore and understand their CSV datasets.

## Features

### 1. CSV File Upload
- Users can upload CSV files through an intuitive sidebar interface
- Supports standard CSV format
- Error handling for corrupted or invalid files

### 2. Data Preview
- Interactive data table displaying the complete dataset
- Searchable and sortable columns
- Responsive design that adapts to different screen sizes

### 3. Dataset Dimensions
- Shows total number of rows and columns
- Displays metrics in an easy-to-read format
- Quick overview of dataset size

### 4. Column Analysis
- Lists all column names
- Shows data types for each column
- Displays count of non-null values
- Shows count and percentage of null values
- Option to download column information as CSV

## Module Structure

### `modules/data_handler.py`

**Functions:**
- `load_csv(uploaded_file)` - Loads CSV file and returns pandas DataFrame
- `get_dataset_info(df)` - Extracts column information from DataFrame

## Usage Guide

1. **Starting the App**
   ```bash
   streamlit run app.py
   ```

2. **Upload a Dataset**
   - Click "Browse files" in the sidebar
   - Select your CSV file
   - Wait for the file to load

3. **Explore Your Data**
   - **Preview Tab**: Scroll through your data
   - **Dataset Info Tab**: View dimensions
   - **Column Details Tab**: Analyze column properties

4. **Export Information**
   - Click "Download Column Info as CSV" to export column analysis

## Sample Data

The `sample_data/sample_employees.csv` file contains:
- 10 employee records
- 6 columns: Name, Age, Salary, Department, Years_Experience, Bonus

Use this to test the application before uploading your own data.

## Future Enhancements

- Data filtering and sorting
- Statistical summaries
- Data visualization
- Data cleaning tools
- Export to multiple formats
