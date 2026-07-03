"""
Load Purchase Transactions into SQL Server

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

CSV_FILE = DATA_FOLDER / "Purchases.csv"

# ==========================================================
# Functions
# ==========================================================

def load_purchases():

    logger.info("Starting Purchase Transaction Load")

    start_time = datetime.now()

    # ------------------------------------------------------
    # Read Purchase File
    # ------------------------------------------------------

    df = pd.read_csv(CSV_FILE)

    logger.info(f"Purchase records found : {len(df)}")

    engine = get_engine()

    with engine.begin() as conn:

        # --------------------------------------------------
        # Product Lookup
        # --------------------------------------------------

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

        # --------------------------------------------------
        # Supplier Lookup
        # --------------------------------------------------

        supplier_lookup = pd.read_sql(
            text("""
                SELECT SupplierKey,
                       SupplierCode
                FROM dim.DimSupplier
            """),
            conn
        )

        supplier_lookup = dict(
            zip(
                supplier_lookup["SupplierCode"],
                supplier_lookup["SupplierKey"]
            )
        )

        # --------------------------------------------------
        # Warehouse Lookup
        # --------------------------------------------------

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

        # --------------------------------------------------
        # Date Lookup
        # --------------------------------------------------

        date_lookup = pd.read_sql(
            text("""
                SELECT DateKey,
                       FullDate
                FROM dim.DimDate
            """),
            conn
        )

        date_lookup["FullDate"] = pd.to_datetime(
            date_lookup["FullDate"]
        ).dt.date

        date_lookup = dict(
            zip(
                date_lookup["FullDate"],
                date_lookup["DateKey"]
            )
        )

        # --------------------------------------------------
        # Map Business Keys
        # --------------------------------------------------

        df["PurchaseDate"] = pd.to_datetime(df["PurchaseDate"]).dt.date

        df["DateKey"] = df["PurchaseDate"].map(date_lookup)
        df["ProductKey"] = df["ProductCode"].map(product_lookup)
        df["SupplierKey"] = df["SupplierCode"].map(supplier_lookup)
        df["WarehouseKey"] = df["WarehouseCode"].map(warehouse_lookup)

        # --------------------------------------------------
        # Validate Keys
        # --------------------------------------------------

        logger.info(f"Missing DateKey      : {df['DateKey'].isna().sum()}")
        logger.info(f"Missing ProductKey   : {df['ProductKey'].isna().sum()}")
        logger.info(f"Missing SupplierKey  : {df['SupplierKey'].isna().sum()}")
        logger.info(f"Missing WarehouseKey : {df['WarehouseKey'].isna().sum()}")

        df = df.dropna(
            subset=[
                "DateKey",
                "ProductKey",
                "SupplierKey",
                "WarehouseKey"
            ]
        )

        # --------------------------------------------------
        # Calculated Columns
        # --------------------------------------------------

        df["EmployeeKey"] = 1

        df["RejectedQty"] = (
            df["OrderedQuantity"] - df["ReceivedQuantity"]
        )

        df["PurchaseAmount"] = (
            df["ReceivedQuantity"] * df["UnitCost"]
        ).round(2)

        df["CreatedDate"] = datetime.now()

        # --------------------------------------------------
        # Final Structure
        # --------------------------------------------------

        df = df[
            [
                "DateKey",
                "ProductKey",
                "SupplierKey",
                "WarehouseKey",
                "EmployeeKey",
                "PurchaseNumber",
                "OrderedQuantity",
                "ReceivedQuantity",
                "RejectedQty",
                "UnitCost",
                "PurchaseAmount",
                "CreatedDate"
            ]
        ].rename(columns={
            "PurchaseNumber": "PurchaseOrderNumber",
            "OrderedQuantity": "OrderedQty",
            "ReceivedQuantity": "ReceivedQty"
        })

        for col in [
            "DateKey",
            "ProductKey",
            "SupplierKey",
            "WarehouseKey",
            "EmployeeKey"
        ]:
            df[col] = df[col].astype(int)

        logger.info("Final DataFrame columns:")
        logger.info(list(df.columns))
        logger.info(f"Final record count : {len(df)}")

        # --------------------------------------------------
        # Load Fact Table
        # --------------------------------------------------

        conn.execute(
            text("TRUNCATE TABLE fact.FactPurchase")
        )

        try:
            df.to_sql(
                name="FactPurchase",
                con=conn,
                schema="fact",
                if_exists="append",
                index=False
            )

            logger.info(f"Loaded {len(df)} purchase records.")

        except Exception as e:
            logger.error("Purchase load failed")
            logger.error(str(e))
            raise

    elapsed = datetime.now() - start_time

    logger.info(f"Completed in {elapsed}")

# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    load_purchases()