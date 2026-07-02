"""
Load Inventory Snapshot into SQL Server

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

from datetime import datetime

# ==========================================================
# Third-Party Imports
# ==========================================================

import pandas as pd
from sqlalchemy import text

# ==========================================================
# Project Imports
# ==========================================================

from Core.config import DATA_FOLDER
from Core.database import get_engine
from Core.logger import get_logger

# ==========================================================
# Logger
# ==========================================================

logger = get_logger()

# ==========================================================
# Configuration
# ==========================================================

CSV_FILE = DATA_FOLDER / "Inventory.csv"

# ==========================================================
# Functions
# ==========================================================

def load_inventory():

    logger.info("Starting Inventory Snapshot Load")

    start_time = datetime.now()

    # Read Inventory File
    df = pd.read_csv(CSV_FILE)

    logger.info(f"Inventory records found : {len(df)}")

    engine = get_engine()

    with engine.begin() as conn:

        # Product Lookup
        product_lookup = pd.read_sql(
            text("""
                SELECT ProductKey,
                       ProductCode
                FROM dim.DimProduct
            """),
            conn
        )

        product_lookup = dict(
            zip(
                product_lookup["ProductCode"],
                product_lookup["ProductKey"]
            )
        )

        # Warehouse Lookup
        warehouse_lookup = pd.read_sql(
            text("""
                SELECT WarehouseKey,
                       WarehouseCode
                FROM dim.DimWarehouse
            """),
            conn
        )

        warehouse_lookup = dict(
            zip(
                warehouse_lookup["WarehouseCode"],
                warehouse_lookup["WarehouseKey"]
            )
        )

        # Map Business Keys
        df["ProductKey"] = df["ProductCode"].map(product_lookup)
        df["WarehouseKey"] = df["WarehouseCode"].map(warehouse_lookup)

        # Remove Invalid Records
        invalid_records = df[
            df["ProductKey"].isna() |
            df["WarehouseKey"].isna()
        ]

        if not invalid_records.empty:
            logger.warning(f"Skipped {len(invalid_records)} invalid records.")

        df = df.dropna(
            subset=[
                "ProductKey",
                "WarehouseKey"
            ]
        )

        # Prepare Final Dataset
        df = df[
            [
                "ProductKey",
                "WarehouseKey",
                "LastStockUpdate",
                "AvailableStock",
                "ReservedStock",
                "SafetyStock",
                "ReorderLevel",
                "UnitCost",
                "InventoryValue"
            ]
        ]

        df.rename(
            columns={
                "LastStockUpdate": "SnapshotDate"
            },
            inplace=True
        )

        df["ProductKey"] = df["ProductKey"].astype(int)
        df["WarehouseKey"] = df["WarehouseKey"].astype(int)

        # Load Fact Table
        conn.execute(
            text("TRUNCATE TABLE fact.FactInventorySnapshot")
        )

        df.to_sql(
            name="FactInventorySnapshot",
            con=conn,
            schema="fact",
            if_exists="append",
            index=False,
            method="multi",
            chunksize=1000
        )

    elapsed = datetime.now() - start_time

    logger.info(f"Loaded {len(df)} inventory records.")
    logger.info(f"Completed in {elapsed}")

# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    load_inventory()