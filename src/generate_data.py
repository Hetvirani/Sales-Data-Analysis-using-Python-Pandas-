import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

# -----------------------------
# Configuration
# -----------------------------
NUM_RECORDS = 1000
START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2024, 12, 31)

REGIONS = ["North", "South", "East", "West"]
PRODUCTS = {
    "Mobile": 15000,
    "Laptop": 55000,
    "Tablet": 20000,
    "Smartwatch": 8000
}

OUTPUT_PATH = "data/sales_data.csv"

def generate_random_date(start, end):
    """Generate random date between two dates"""
    delta = end - start
    random_days = random.randint(0, delta.days)
    return start + timedelta(days=random_days)


def generate_sales_data(num_records):
    """Generate synthetic sales dataset"""
    records = []

    for i in range(1, num_records + 1):
        product = random.choice(list(PRODUCTS.keys()))
        quantity = random.randint(1, 5)

        record = {
            "Order_ID": 100000 + i,
            "Date": generate_random_date(START_DATE, END_DATE),
            "Region": random.choice(REGIONS),
            "Product": product,
            "Quantity": quantity,
            "Price": PRODUCTS[product]
        }

        records.append(record)

    return pd.DataFrame(records)


# -----------------------------
# Main Execution
# -----------------------------
if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)

    df = generate_sales_data(NUM_RECORDS)

    df.to_csv(OUTPUT_PATH, index=False)

    print(f"Generated {len(df)} records at {OUTPUT_PATH}")
