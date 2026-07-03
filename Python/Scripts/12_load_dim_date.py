"""
Load Date Dimension into SQL Server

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

CSV_FILE = DATA_FOLDER / "DimDate.csv"

# ==========================================================
# Functions
# ==========================================================

def load_dim_date():

    logger.info("Starting Date Dimension Load")

    start_time = datetime.now()

    # ------------------------------------------------------
    # Read CSV
    # ------------------------------------------------------

    df = pd.read_csv(CSV_FILE)

    logger.info(f"Date records found : {len(df)}")

    # ------------------------------------------------------
    # Keep only columns required by SQL table
    # ------------------------------------------------------

    df = df[
        [
            "DateKey",
            "FullDate",
            "Day",
            "Month",
            "MonthName",
            "Quarter",
            "Year",
            "WeekdayName",
            "IsWeekend"
        ]
    ]

    # ------------------------------------------------------
    # Convert Data Types
    # ------------------------------------------------------

    df["FullDate"] = pd.to_datetime(df["FullDate"]).dt.date

    df["DateKey"] = df["DateKey"].astype(int)
    df["Day"] = df["Day"].astype(int)
    df["Month"] = df["Month"].astype(int)
    df["Quarter"] = df["Quarter"].astype(int)
    df["Year"] = df["Year"].astype(int)
    df["IsWeekend"] = df["IsWeekend"].astype(bool)

    # ------------------------------------------------------
    # Load Data
    # ------------------------------------------------------

    engine = get_engine()

    with engine.begin() as conn:

        conn.execute(
            text("DELETE FROM dim.DimDate")
        )

        try:

            # --------------------------------------------------
            # Debug Load
            # (Intentionally NOT using method='multi')
            # --------------------------------------------------

            df.to_sql(
                name="DimDate",
                con=conn,
                schema="dim",
                if_exists="append",
                index=False
            )

        except Exception as ex:

            logger.exception("Failed to load DimDate.")
            raise

    elapsed = datetime.now() - start_time

    logger.info(f"Loaded {len(df)} date records.")
    logger.info(f"Completed in {elapsed}")

# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    load_dim_date()