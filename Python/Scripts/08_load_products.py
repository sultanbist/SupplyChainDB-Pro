"""
Load Product Master into SQL Server (Stage -> MERGE -> Dimension)

Author  : Sultan Singh
Project : SupplyChainDB-Pro
"""

import bootstrap
from pathlib import Path
from datetime import datetime

import pandas as pd
from sqlalchemy import text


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

CSV_FILE = DATA_FOLDER / "Products.csv"


# ==========================================================
# Main
# ==========================================================

def main():

    start_time = datetime.now()

    logger.info("=" * 60)
    logger.info("PRODUCT ETL STARTED")
    logger.info("=" * 60)

    try:

        # --------------------------------------------------
        # Validate Input File
        # --------------------------------------------------

        if not CSV_FILE.exists():
            raise FileNotFoundError(f"Input file not found: {CSV_FILE}")

        # --------------------------------------------------
        # Read CSV
        # --------------------------------------------------

        df = pd.read_csv(CSV_FILE)

        logger.info(f"Rows Read : {len(df)}")

        if df.empty:
            raise ValueError("Product CSV is empty.")

        # --------------------------------------------------
        # Database Connection
        # --------------------------------------------------

        engine = get_engine()

        with engine.begin() as connection:

            # Clear staging
            connection.execute(
                text("TRUNCATE TABLE stage.ProductStaging")
            )

            # Load staging
            df.to_sql(
                name="ProductStaging",
                con=connection,
                schema="stage",
                if_exists="append",
                index=False,
                method="multi",
            )

            logger.info("Loaded data into stage.ProductStaging")

            # Execute MERGE
            connection.execute(
                text("EXEC etl.usp_LoadDimProduct")
            )

            logger.info("MERGE completed successfully")

        end_time = datetime.now()

        logger.info("=" * 60)
        logger.info("PRODUCT ETL COMPLETED SUCCESSFULLY")
        logger.info("=" * 60)
        logger.info(f"Rows Processed : {len(df)}")
        logger.info(f"Start Time     : {start_time}")
        logger.info(f"End Time       : {end_time}")
        logger.info(f"Duration       : {end_time - start_time}")

    except Exception as ex:

        logger.error("=" * 60)
        logger.error("PRODUCT ETL FAILED")
        logger.error("=" * 60)
        logger.exception(ex)


if __name__ == "__main__":
    main()