"""
Load Date Dimension into SQL Server (Stage -> MERGE -> Dimension)

Author : Sultan Singh
Project : SupplyChainDB-Pro
"""

# ==========================================================
# Project Bootstrap
# ==========================================================

import bootstrap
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
# Logger
# ==========================================================

logger = get_logger()

# ==========================================================
# Project Paths
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_FOLDER = PROJECT_ROOT / "Data"

CSV_FILE = DATA_FOLDER / "DimDate.csv"

# ==========================================================
# Main
# ==========================================================

def load_dim_date():

    start_time = datetime.now()

    logger.info("=" * 60)
    logger.info("DATE DIMENSION ETL STARTED")
    logger.info("=" * 60)

    try:

        # --------------------------------------------------
        # Validate Source File
        # --------------------------------------------------

        if not CSV_FILE.exists():
            raise FileNotFoundError(f"Input file not found: {CSV_FILE}")

        # --------------------------------------------------
        # Read CSV
        # --------------------------------------------------

        df = pd.read_csv(CSV_FILE)

        logger.info(f"Rows Read : {len(df)}")

        if df.empty:
            raise ValueError("DimDate CSV is empty.")

        # --------------------------------------------------
        # Keep Required Columns
        # --------------------------------------------------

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

        # --------------------------------------------------
        # Data Type Conversion
        # --------------------------------------------------

        df["FullDate"] = pd.to_datetime(df["FullDate"]).dt.date
        df["DateKey"] = df["DateKey"].astype(int)
        df["Day"] = df["Day"].astype(int)
        df["Month"] = df["Month"].astype(int)
        df["Quarter"] = df["Quarter"].astype(int)
        df["Year"] = df["Year"].astype(int)
        df["IsWeekend"] = df["IsWeekend"].astype(bool)

        # --------------------------------------------------
        # Database Load
        # --------------------------------------------------

        engine = get_engine()

        with engine.begin() as connection:

            # Clear staging
            connection.execute(
                text("TRUNCATE TABLE stage.DateStaging")
            )

            # Load staging in batches
            df.to_sql(
                name="DateStaging",
                con=connection,
                schema="stage",
                if_exists="append",
                index=False,
                chunksize=200
            )

            logger.info("Loaded data into stage.DateStaging")

            # Execute MERGE procedure
            connection.execute(
                text("EXEC etl.usp_LoadDimDate")
            )

            logger.info("MERGE completed successfully")

        end_time = datetime.now()

        logger.info("=" * 60)
        logger.info("DATE DIMENSION ETL COMPLETED SUCCESSFULLY")
        logger.info("=" * 60)
        logger.info(f"Rows Processed : {len(df)}")
        logger.info(f"Start Time     : {start_time}")
        logger.info(f"End Time       : {end_time}")
        logger.info(f"Duration       : {end_time - start_time}")

    except Exception as ex:

        logger.error("=" * 60)
        logger.error("DATE DIMENSION ETL FAILED")
        logger.error("=" * 60)
        logger.exception(ex)


# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    load_dim_date()