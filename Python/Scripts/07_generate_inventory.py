"""
Generate Inventory Master Data

Author : Sultan Singh
Project : SupplyChainDB-Pro
"""
import bootstrap
from pathlib import Path
from datetime import datetime
import random

import pandas as pd

# ==========================================================
# Project Paths
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FOLDER = PROJECT_ROOT / "Data"

PRODUCT_FILE = DATA_FOLDER / "Products.csv"

OUTPUT_FILE = DATA_FOLDER / "Inventory.csv"

# ==========================================================
# Warehouse Master
# ==========================================================

WAREHOUSES = [
    ("WH001", "Central Warehouse"),
    ("WH002", "West Warehouse"),
    ("WH003", "South Warehouse")
]

# ==========================================================
# Read Product Master
# ==========================================================

products = pd.read_csv(PRODUCT_FILE)

inventory = []

today = datetime.today().date()

# ==========================================================
# Generate Inventory
# ==========================================================

for _, product in products.iterrows():

    for warehouse_code, warehouse_name in WAREHOUSES:

        available_stock = random.randint(100, 1000)

        reserved_stock = random.randint(0, 100)

        safety_stock = random.randint(50, 150)

        reorder_level = safety_stock + random.randint(25, 150)

        unit_cost = product["StandardCost"]

        inventory_value = round(
            available_stock * unit_cost,
            2
        )

        inventory.append({

            "ProductCode": product["ProductCode"],

            "WarehouseCode": warehouse_code,

            "AvailableStock": available_stock,

            "ReservedStock": reserved_stock,

            "SafetyStock": safety_stock,

            "ReorderLevel": reorder_level,

            "UnitCost": unit_cost,

            "InventoryValue": inventory_value,

            "LastStockUpdate": today

        })

df = pd.DataFrame(inventory)

df.to_csv(OUTPUT_FILE, index=False)

print("=" * 60)
print("INVENTORY MASTER GENERATED")
print("=" * 60)
print(df.head())
print()
print(f"Total Records : {len(df)}")
print(f"File Saved : {OUTPUT_FILE}")