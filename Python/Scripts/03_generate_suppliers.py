"""
Generate Supplier Master Data

Author: Sultan Singh
Project: SupplyChainDB-Pro
"""
import bootstrap
import random
from datetime import datetime
from pathlib import Path
import pandas as pd

# -----------------------------
# Configuration
# -----------------------------

NUMBER_OF_SUPPLIERS = 100

# -----------------------------
# Master Data
# -----------------------------

supplier_categories = [
    "Steel",
    "Electronics",
    "Packaging",
    "Fasteners",
    "Bearings",
    "Rubber",
    "Chemicals",
    "Paint",
    "Castings",
    "Logistics"
]

payment_terms = [
    "Advance",
    "Net 15",
    "Net 30",
    "Net 45",
    "Net 60"
]

countries = [
    "India",
    "Germany",
    "China",
    "Japan",
    "USA"
]

states = {
    "India": [
        ("Maharashtra", "Pune"),
        ("Tamil Nadu", "Chennai"),
        ("Gujarat", "Ahmedabad"),
        ("Karnataka", "Bengaluru")
    ],
    "Germany": [
        ("Bavaria", "Munich")
    ],
    "China": [
        ("Guangdong", "Shenzhen")
    ],
    "Japan": [
        ("Tokyo", "Tokyo")
    ],
    "USA": [
        ("Ohio", "Columbus")
    ]
}

# -----------------------------
# Generate Data
# -----------------------------

suppliers = []

today = datetime.today().date()

for i in range(1, NUMBER_OF_SUPPLIERS + 1):

    country = random.choice(countries)
    state, city = random.choice(states[country])

    supplier = {

        "SupplierCode": f"SUP{i:04d}",

        "SupplierName": f"{city} Industrial Supplies {i}",

        "SupplierCategory": random.choice(supplier_categories),

        "Country": country,

        "State": state,

        "City": city,

        "PaymentTerms": random.choice(payment_terms),

        "LeadTimeDays": random.randint(5, 45),

        "Rating": round(random.uniform(3.0, 5.0), 1),

        "Status": random.choices(
            ["Active", "Inactive"],
            weights=[95, 5]
        )[0],

        "CreatedDate": today,

        "ModifiedDate": today

    }

    suppliers.append(supplier)

# -----------------------------
# DataFrame
# -----------------------------

df = pd.DataFrame(suppliers)

# -----------------------------
# Save CSV
# -----------------------------

# Project root
project_root = Path(__file__).resolve().parent.parent

# Data folder
data_folder = project_root / "Data"

# Create Data folder if it doesn't exist
data_folder.mkdir(exist_ok=True)

# Output file
output_path = data_folder / "Suppliers.csv"

df.to_csv(output_path, index=False)

print(f"\nFile Saved: {output_path}")

df.to_csv(output_path, index=False)

print("=" * 50)
print("Supplier Master Generated Successfully")
print("=" * 50)
print(df.head())
print(f"\nTotal Suppliers : {len(df)}")
print(f"\nFile Saved : {output_path}")