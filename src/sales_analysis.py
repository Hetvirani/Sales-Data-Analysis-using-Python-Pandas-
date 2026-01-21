import pandas as pd
import numpy as np
import os

# -----------------------------
# Load Data
# -----------------------------
DATA_PATH = "data/sales_data.csv"
OUTPUT_DIR = "output"

os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# -----------------------------
# Data Validation
# -----------------------------
def validate_data(df):
    if df.empty:
        raise ValueError("Dataset is empty")

    required_columns = {
        "Order_ID", "Date", "Region",
        "Product", "Quantity", "Price"
    }

    missing_cols = required_columns - set(df.columns)
    if missing_cols:
        raise ValueError(f"Missing columns: {missing_cols}")

validate_data(df)

# -----------------------------
# Data Cleaning
# -----------------------------
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df.dropna(inplace=True)

df["Quantity"] = df["Quantity"].astype(int)
df["Price"] = df["Price"].astype(float)

# -----------------------------
# Feature Engineering
# -----------------------------
df["Total_Sales"] = df["Quantity"] * df["Price"]
df["Month"] = df["Date"].dt.to_period("M")

# -----------------------------
# Analysis Functions
# -----------------------------
def revenue_by_region(df):
    return df.groupby("Region")["Total_Sales"].sum()


def revenue_by_product(df):
    return df.groupby("Product")["Total_Sales"].sum()


def monthly_trend(df):
    return df.groupby("Month")["Total_Sales"].sum()


# -----------------------------
# Generate Reports
# -----------------------------
region_sales = revenue_by_region(df)
product_sales = revenue_by_product(df)
monthly_sales = monthly_trend(df)

region_sales.to_csv(f"{OUTPUT_DIR}/region_sales.csv")
product_sales.to_csv(f"{OUTPUT_DIR}/product_sales.csv")
monthly_sales.to_csv(f"{OUTPUT_DIR}/monthly_sales.csv")

summary = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Total Orders",
        "Unique Products",
        "Unique Regions"
    ],
    "Value": [
        df["Total_Sales"].sum(),
        df["Order_ID"].nunique(),
        df["Product"].nunique(),
        df["Region"].nunique()
    ]
})

summary.to_csv(f"{OUTPUT_DIR}/summary_report.csv", index=False)

print("Analysis completed successfully.")
