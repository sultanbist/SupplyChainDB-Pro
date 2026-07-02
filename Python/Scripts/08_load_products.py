"""
Load Product Master into SQL Server

Author : Sultan Singh
Project : SupplyChainDB-Pro
"""


# ==========================================================
# Project Bootstrap
# Makes the "Core" package available regardless of
# where the script is executed from.
# ==========================================================

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# ==========================================================
# Imports
# ==========================================================

from datetime import datetime

import pandas as pd
from sqlalchemy import text

from Core.config import DATA_FOLDER
from Core.database import get_engine
from Core.logger import get_logger

# ==========================================================
# Logger
# ==========================================================

logger = get_logger()

# ==========================================================
# File Paths
# ==========================================================

CSV_FILE = DATA_FOLDER / "Products.csv"


def main():
    """Load Product Master data into DimProduct."""

    start_time = datetime.now()

    logger.info("=" * 60)
    logger.info("PRODUCT ETL STARTED")
    logger.info("=" * 60)

    try:

        # --------------------------------------------------
        # Validate Input File
        # --------------------------------------------------

        if not CSV_FILE.exists():
            raise FileNotFoundError(f"{CSV_FILE} not found.")

        # --------------------------------------------------
        # Read CSV
        # --------------------------------------------------

        df = pd.read_csv(CSV_FILE)

        logger.info(f"Rows Read : {len(df)}")

        # --------------------------------------------------
        # Database Load
        # --------------------------------------------------

        engine = get_engine()

        with engine.begin() as connection:

            # Remove existing data
            connection.execute(
                text("DELETE FROM dim.DimProduct")
            )

            # Reset identity
            connection.execute(
                text("DBCC CHECKIDENT ('dim.DimProduct', RESEED, 0)")
            )

            # Load Product Master
            df.to_sql(
                "DimProduct",
                con=connection,
                schema="dim",
                if_exists="append",
                index=False,
                method="multi"
            )

        end_time = datetime.now()

        logger.info("=" * 60)
        logger.info("ETL COMPLETED SUCCESSFULLY")
        logger.info("=" * 60)
        logger.info(f"Rows Loaded : {len(df)}")
        logger.info(f"Start Time  : {start_time}")
        logger.info(f"End Time    : {end_time}")
        logger.info(f"Duration    : {end_time - start_time}")

    except Exception as ex:

        logger.error("=" * 60)
        logger.error("ETL FAILED")
        logger.error("=" * 60)
        logger.exception(ex)


if __name__ == "__main__":
    main()