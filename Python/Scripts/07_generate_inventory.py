"""
Generate Inventory Master Data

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
import random

# ==========================================================
# Third-Party Imports
# ==========================================================

import pandas as pd

# ==========================================================
# Project Imports
# ==========================================================

from Core.logger import get_logger

# ==========================================================
# Configuration
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_FOLDER = PROJECT_ROOT / "Data"

PRODUCT_FILE = DATA_FOLDER / "Products.csv"
OUTPUT_FILE = DATA_FOLDER / "Inventory.csv"

logger = get_logger()

# ==========================================================
# Warehouse Master
# ==========================================================

WAREHOUSES = [
    ("WH001", "Central Warehouse"),
    ("WH002", "West Warehouse"),
    ("WH003", "South Warehouse"),
]

# ==========================================================
# Main Function
# ==========================================================

def generate_inventory():

    logger.info("=" * 60)
    logger.info("INVENTORY MASTER GENERATION STARTED")
    logger.info("=" * 60)

    start_time = datetime.now()

    # ------------------------------------------------------
    # Read Product Master
    # ------------------------------------------------------

    products = pd.read_csv(PRODUCT_FILE)

    logger.info(f"Products loaded : {len(products)}")

    inventory = []

    today = datetime.today().date()

    # ------------------------------------------------------
    # Generate Inventory
    # ------------------------------------------------------

    for _, product in products.iterrows():

        for warehouse_code, warehouse_name in WAREHOUSES:

            available_stock = random.randint(100, 1000)
            reserved_stock = random.randint(0, 100)
            safety_stock = random.randint(50, 150)
            reorder_level = safety_stock + random.randint(25, 150)

            unit_cost = product["StandardCost"]

            inventory_value = round(
                available_stock * unit_cost,
                2,
            )

            inventory.append(
                {
                    "ProductCode": product["ProductCode"],
                    "WarehouseCode": warehouse_code,
                    "AvailableStock": available_stock,
                    "ReservedStock": reserved_stock,
                    "SafetyStock": safety_stock,
                    "ReorderLevel": reorder_level,
                    "UnitCost": unit_cost,
                    "InventoryValue": inventory_value,
                    "LastStockUpdate": today,
                }
            )

    # ------------------------------------------------------
    # Save CSV
    # ------------------------------------------------------

    df = pd.DataFrame(inventory)

    df.to_csv(
        OUTPUT_FILE,
        index=False,
    )

    elapsed = datetime.now() - start_time

    logger.info(f"Generated inventory records : {len(df)}")
    logger.info(f"Output file                 : {OUTPUT_FILE}")
    logger.info(f"Elapsed Time                : {elapsed}")
    logger.info("=" * 60)
    logger.info("INVENTORY MASTER GENERATION COMPLETED")
    logger.info("=" * 60)


# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    generate_inventory()