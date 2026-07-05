"""
Load Inventory Snapshot into SQL Server

Author  : Sultan Singh
Project : SupplyChainDB-Pro

Loads:
Inventory.csv
    ↓
FactInventorySnapshot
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

# ==========================================================
# Third-Party Imports
# ==========================================================

import pandas as pd
from sqlalchemy import text

# ==========================================================
# Project Imports
# ==========================================================

from Core.database import get_engine
from Core.logger import get_logger

# ==========================================================
# Configuration
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_FOLDER = PROJECT_ROOT / "Data"

CSV_FILE = DATA_FOLDER / "Inventory.csv"

logger = get_logger()

# ==========================================================
# Main Function
# ==========================================================

def load_inventory():

    logger.info("=" * 60)
    logger.info("INVENTORY SNAPSHOT LOAD STARTED")
    logger.info("=" * 60)

    start_time = datetime.now()

    # ------------------------------------------------------
    # Read Inventory CSV
    # ------------------------------------------------------

    df = pd.read_csv(CSV_FILE)

    logger.info(f"Inventory records found : {len(df)}")

    engine = get_engine()

    with engine.begin() as conn:

        # --------------------------------------------------
        # Product Lookup
        # --------------------------------------------------

        product_lookup = pd.read_sql(
            text("""
                SELECT
                    ProductKey,
                    ProductCode
                FROM dim.DimProduct
            """),
            conn,
        )

        product_lookup = dict(
            zip(
                product_lookup["ProductCode"],
                product_lookup["ProductKey"],
            )
        )

        # --------------------------------------------------
        # Warehouse Lookup
        # --------------------------------------------------

        warehouse_lookup = pd.read_sql(
            text("""
                SELECT
                    WarehouseKey,
                    WarehouseCode
                FROM dim.DimWarehouse
            """),
            conn,
        )

        warehouse_lookup = dict(
            zip(
                warehouse_lookup["WarehouseCode"],
                warehouse_lookup["WarehouseKey"],
            )
        )

        # --------------------------------------------------
        # Map Business Keys
        # --------------------------------------------------

        df["ProductKey"] = df["ProductCode"].map(product_lookup)
        df["WarehouseKey"] = df["WarehouseCode"].map(warehouse_lookup)

        # --------------------------------------------------
        # Remove Invalid Records
        # --------------------------------------------------

        invalid_records = df[
            df["ProductKey"].isna()
            | df["WarehouseKey"].isna()
        ]

        if not invalid_records.empty:
            logger.warning(
                f"Skipped {len(invalid_records)} inventory records due to missing dimension keys."
            )

        df = df.dropna(
            subset=[
                "ProductKey",
                "WarehouseKey",
            ]
        )

        # --------------------------------------------------
        # Prepare Final Dataset
        # --------------------------------------------------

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
                "InventoryValue",
            ]
        ].copy()

        df.rename(
            columns={
                "LastStockUpdate": "SnapshotDate"
            },
            inplace=True,
        )

        df["ProductKey"] = df["ProductKey"].astype(int)
        df["WarehouseKey"] = df["WarehouseKey"].astype(int)

        logger.info(f"Valid inventory records : {len(df)}")

        # --------------------------------------------------
        # Load Fact Table
        # --------------------------------------------------

        logger.info("Clearing fact.FactInventorySnapshot...")

        conn.execute(
            text("TRUNCATE TABLE fact.FactInventorySnapshot")
        )

        logger.info("Loading fact.FactInventorySnapshot...")

        df.to_sql(
            name="FactInventorySnapshot",
            con=conn,
            schema="fact",
            if_exists="append",
            index=False,
            chunksize=1000,
        )

    elapsed = datetime.now() - start_time

    logger.info("=" * 60)
    logger.info("INVENTORY SNAPSHOT LOAD COMPLETED")
    logger.info(f"Records Processed : {len(df)}")
    logger.info(f"Elapsed Time      : {elapsed}")
    logger.info("=" * 60)


# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    load_inventory()