# Sales Data Analysis using Python (Pandas)

## Overview
This project implements a simple end-to-end data analysis pipeline using Python and Pandas.
It generates synthetic sales transaction data programmatically and analyzes it to extract
useful business insights such as revenue trends and performance by region and product.

## Project Structure

```text
sales-data-analysis/
├── data/        # Generated sales dataset (CSV)
├── src/         # Python scripts for data generation and analysis
├── output/      # Generated analysis reports
├── README.md
├── requirements.txt
└── .gitignore
```

## Tech Stack
- Python
- Pandas
- NumPy

## Functionality
- Automatically generates synthetic sales data
- Validates and cleans the dataset
- Performs feature engineering
- Analyzes sales by region, product, and month
- Exports results as CSV reports

## How to Run
1. Install dependencies  
   pip install -r requirements.txt

2. Generate sales data  
   python src/generate_data.py

3. Run analysis pipeline  
   python src/sales_analysis.py

## Output
The analysis results are saved in the `output` directory as CSV files, including
regional sales, product sales, monthly trends, and a summary report.

## Author
Het Virani
