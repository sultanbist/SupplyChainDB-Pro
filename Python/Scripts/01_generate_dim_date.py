import bootstrap
from datetime import datetime
import pandas as pd

# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------

START_DATE = "2024-01-01"
END_DATE = "2028-12-31"

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = PROJECT_ROOT / "Data" / "DimDate.csv"

# ---------------------------------------------------------
# Generate Date Range
# ---------------------------------------------------------

dates = pd.date_range(start=START_DATE, end=END_DATE)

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

# ---------------------------------------------------------
# Create DataFrame
# ---------------------------------------------------------

df = pd.DataFrame(records)

# ---------------------------------------------------------
# Export CSV
# ---------------------------------------------------------

import os

# Ensure output directory exists
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

df.to_csv(OUTPUT_FILE, index=False)

print("--------------------------------------------")
print("DimDate generated successfully!")
print(f"Rows created : {len(df)}")
print(f"Output file  : {OUTPUT_FILE}")
print("--------------------------------------------")