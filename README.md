# RetailMart Data Pipeline

A data engineering pipeline built for RetailMart Pvt. Ltd. to clean, transform, and load daily sales data for business reporting.

## Tech Stack
- Python 3
- Pandas
- NumPy
- SQLite3

## Project Structure
```
assignement/
│
├── pipeline.py          # Main data pipeline (all 6 tasks)
├── create_data.py       # Script to generate sample CSV files
├── sales_data.csv       # Raw sales transactions
├── products.csv         # Product details
├── stores.csv           # Store information
└── retail_sales.db      # SQLite database (auto-generated)
```

## How to Run

1. Install dependencies:
```
pip install pandas numpy
```

2. Generate sample data:
```
python create_data.py
```

3. Run the pipeline:
```
python pipeline.py
```

## Pipeline Steps
- **Task 1** — Load CSVs into DataFrames, check missing values
- **Task 2** — Remove duplicates, fill/drop nulls, fix data types
- **Task 3** — Merge datasets, calculate revenue, group by city
- **Task 4** — Load to SQLite, query top 3 products
- **Task 5** — Revenue per store per day, summary report
- **Task 6** — Full pipeline wrapped in `run_pipeline()` with error handling



