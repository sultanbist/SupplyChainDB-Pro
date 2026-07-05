"""
Generate Customer Master Data

Author : Sultan Singh
Project : SupplyChainDB-Pro
"""

import bootstrap
import random
from datetime import datetime
from pathlib import Path

import pandas as pd

# ==========================================================
# Project Paths
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_FOLDER = PROJECT_ROOT / "Data"
DATA_FOLDER.mkdir(exist_ok=True)

OUTPUT_FILE = DATA_FOLDER / "Customers.csv"

# ==========================================================
# Configuration
# ==========================================================

NUMBER_OF_CUSTOMERS = 150

# ==========================================================
# Master Data
# ==========================================================

customer_types = [
    "OEM",
    "Distributor",
    "Dealer",
    "EPC",
    "Export"
]

industries = [
    "Automotive",
    "Steel",
    "Mining",
    "Cement",
    "Construction",
    "Power",
    "Manufacturing"
]

payment_terms = [
    "Advance",
    "Net 30",
    "Net 45",
    "Net 60"
]

locations = [
    ("India", "Maharashtra", "Pune", "West"),
    ("India", "Gujarat", "Ahmedabad", "West"),
    ("India", "Tamil Nadu", "Chennai", "South"),
    ("India", "Karnataka", "Bengaluru", "South"),
    ("India", "Delhi", "New Delhi", "North"),
    ("India", "West Bengal", "Kolkata", "East"),
    ("India", "Madhya Pradesh", "Indore", "Central"),
    ("UAE", "Dubai", "Dubai", "Export"),
    ("Germany", "Bavaria", "Munich", "Export"),
    ("USA", "Ohio", "Columbus", "Export")
]

company_prefix = [
    "Alpha",
    "Prime",
    "Global",
    "National",
    "United",
    "Modern",
    "Precision",
    "Superior",
    "Industrial",
    "Dynamic"
]

company_suffix = [
    "Engineering",
    "Industries",
    "Manufacturing",
    "Systems",
    "Technologies",
    "Solutions",
    "Components",
    "Equipments"
]

# ==========================================================
# Generate Data
# ==========================================================

customers = []

today = datetime.today().date()

for i in range(1, NUMBER_OF_CUSTOMERS + 1):

    country, state, city, region = random.choice(locations)

    customer = {

        "CustomerCode": f"CUS{i:04d}",

        "CustomerName":
            f"{random.choice(company_prefix)} "
            f"{random.choice(company_suffix)}",

        "CustomerType": random.choice(customer_types),

        "Industry": random.choice(industries),

        "Country": country,

        "State": state,

        "City": city,

        "SalesRegion": region,

        "PaymentTerms": random.choice(payment_terms),

        "CreditLimit": random.randrange(500000, 10000000, 50000),

        "Status": random.choices(
            ["Active", "Inactive"],
            weights=[95, 5]
        )[0],

        "CreatedDate": today,

        "ModifiedDate": today
    }

    customers.append(customer)

df = pd.DataFrame(customers)

df.to_csv(OUTPUT_FILE, index=False)

print("=" * 60)
print("CUSTOMER MASTER GENERATED")
print("=" * 60)
print(df.head())
print()
print(f"Total Customers : {len(df)}")
print(f"File Saved : {OUTPUT_FILE}")