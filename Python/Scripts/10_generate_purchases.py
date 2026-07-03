"""
Generate Purchase Transactions

Author : Sultan Singh
Project : SupplyChainDB-Pro
"""

# ==========================================================
# Project Bootstrap
# ==========================================================

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# ==========================================================
# Standard Library Imports
# ==========================================================

from datetime import datetime, timedelta
import random

# ==========================================================
# Third-Party Imports
# ==========================================================

import pandas as pd

# ==========================================================
# Project Imports
# ==========================================================

from Core.config import DATA_FOLDER
from Core.logger import get_logger

# ==========================================================
# Logger
# ==========================================================

logger = get_logger()

# ==========================================================
# Configuration
# ==========================================================

PRODUCT_FILE = DATA_FOLDER / "Products.csv"
SUPPLIER_FILE = DATA_FOLDER / "Suppliers.csv"
OUTPUT_FILE = DATA_FOLDER / "Purchases.csv"

NUMBER_OF_PURCHASES = 500

WAREHOUSES = [
    "WH001",
    "WH002",
    "WH003"
]

START_DATE = datetime(2025, 1, 1)
END_DATE = datetime.today()

# ==========================================================
# Functions
# ==========================================================

def generate_purchases():

    logger.info("Starting Purchase Transaction Generation")

    start_time = datetime.now()

    # ------------------------------------------------------
    # Read Master Data
    # ------------------------------------------------------

    products = pd.read_csv(PRODUCT_FILE)
    suppliers = pd.read_csv(SUPPLIER_FILE)

    logger.info(f"Products loaded  : {len(products)}")
    logger.info(f"Suppliers loaded : {len(suppliers)}")

    purchases = []

    # ------------------------------------------------------
    # Generate Purchase Transactions
    # ------------------------------------------------------

    for i in range(1, NUMBER_OF_PURCHASES + 1):

        product = products.sample(1).iloc[0]
        supplier = suppliers.sample(1).iloc[0]

        purchase_date = START_DATE + timedelta(
            days=random.randint(
                0,
                (END_DATE - START_DATE).days
            )
        )

        ordered_quantity = random.randint(10, 500)

        if random.random() <= 0.90:

            received_quantity = ordered_quantity
            purchase_status = "Completed"

        else:

            received_quantity = random.randint(
                max(1, int(ordered_quantity * 0.70)),
                ordered_quantity - 1
            )

            purchase_status = "Partial"

        unit_cost = round(float(product["StandardCost"]), 2)

        purchases.append({

            "PurchaseNumber": f"PO{100000 + i}",

            "PurchaseDate": purchase_date.date(),

            "SupplierCode": supplier["SupplierCode"],

            "ProductCode": product["ProductCode"],

            "WarehouseCode": random.choice(WAREHOUSES),

            "OrderedQuantity": ordered_quantity,

            "ReceivedQuantity": received_quantity,

            "UnitCost": unit_cost,

            "LeadTimeDays": random.randint(2, 14),

            "PurchaseStatus": purchase_status

        })

    # ------------------------------------------------------
    # Save Purchase File
    # ------------------------------------------------------

    df = pd.DataFrame(purchases)

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    elapsed = datetime.now() - start_time

    logger.info(f"Generated {len(df)} purchase transactions.")
    logger.info(f"Purchase file saved : {OUTPUT_FILE}")
    logger.info(f"Completed in {elapsed}")

# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    generate_purchases()