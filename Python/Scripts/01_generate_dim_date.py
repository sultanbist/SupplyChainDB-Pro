"""
Generate Date Dimension

Author  : Sultan Singh
Project : SupplyChainDB-Pro
"""

# ==========================================================
# Project Bootstrap
# ==========================================================

import bootstrap

# ==========================================================
# Standard Library Imports
# ==========================================================

from pathlib import Path
from datetime import datetime
import os

# ==========================================================
# Third-Party Imports
# ==========================================================

import pandas as pd

# ==========================================================
# Configuration
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_FOLDER = PROJECT_ROOT / "Data"

OUTPUT_FILE = DATA_FOLDER / "DimDate.csv"

START_DATE = "2024-01-01"
END_DATE = "2028-12-31"

# ==========================================================
# Main Function
# ==========================================================

def generate_dim_date():

    start_time = datetime.now()

    # ------------------------------------------------------
    # Generate Date Range
    # ------------------------------------------------------

    dates = pd.date_range(
        start=START_DATE,
        end=END_DATE
    )

    records = []

    for date in dates:

        records.append({

            "DateKey": int(date.strftime("%Y%m%d")),
            "FullDate": date.strftime("%Y-%m-%d"),

            "Day": date.day,
            "Month": date.month,
            "MonthName": date.strftime("%B"),

            "Quarter": date.quarter,
            "Year": date.year,

            "DayOfWeek": date.isoweekday(),
            "WeekdayName": date.strftime("%A"),
            "WeekOfYear": date.isocalendar().week,

            "IsWeekend": 1 if date.weekday() >= 5 else 0

        })

    # ------------------------------------------------------
    # Create DataFrame
    # ------------------------------------------------------

    df = pd.DataFrame(records)

    # ------------------------------------------------------
    # Export CSV
    # ------------------------------------------------------

    os.makedirs(DATA_FOLDER, exist_ok=True)

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    elapsed = datetime.now() - start_time

    print("-" * 60)
    print("DATE DIMENSION GENERATED")
    print("-" * 60)
    print(f"Rows created : {len(df)}")
    print(f"Output file  : {OUTPUT_FILE}")
    print(f"Elapsed Time : {elapsed}")
    print("-" * 60)


# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    generate_dim_date()