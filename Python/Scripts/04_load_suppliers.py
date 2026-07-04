"""
Load Supplier Master into SQL Server (Stage -> MERGE -> Dimension)

Author  : Sultan Singh
Project : SupplyChainDB-Pro
"""

import bootstrap
from pathlib import Path
from datetime import datetime

import pandas as pd
from sqlalchemy import text

from Core.database import get_engine


# ==========================================================
# Project Paths
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FOLDER = PROJECT_ROOT / "Data"

CSV_FILE = DATA_FOLDER / "Suppliers.csv"


# ==========================================================
# Main
# ==========================================================

def main():

    start_time = datetime.now()

    print("=" * 60)
    print("SUPPLIER ETL STARTED")
    print("=" * 60)

    try:

        # --------------------------------------------------
        # Validate Input File
        # --------------------------------------------------

        if not CSV_FILE.exists():
            raise FileNotFoundError(f"Input file not found: {CSV_FILE}")

        df = pd.read_csv(CSV_FILE)

        print(f"Rows Read : {len(df)}")

        if df.empty:
            raise ValueError("Supplier CSV is empty.")

        # --------------------------------------------------
        # Database Connection
        # --------------------------------------------------

        engine = get_engine()

        with engine.begin() as connection:

            # ----------------------------------------------
            # Clear staging table
            # ----------------------------------------------

            connection.execute(text("TRUNCATE TABLE stage.SupplierStaging"))

            # ----------------------------------------------
            # Load staging table
            # ----------------------------------------------

            df.to_sql(
                name="SupplierStaging",
                con=connection,
                schema="stage",
                if_exists="append",
                index=False,
                method="multi",
            )

            print("✓ Loaded data into stage.SupplierStaging")

            # ----------------------------------------------
            # Execute MERGE Procedure
            # ----------------------------------------------

            connection.execute(
                text("EXEC etl.usp_LoadDimSupplier")
            )

            print("✓ MERGE completed successfully")

        end_time = datetime.now()

        print()
        print("=" * 60)
        print("SUPPLIER ETL COMPLETED SUCCESSFULLY")
        print("=" * 60)
        print(f"Rows Processed : {len(df)}")
        print(f"Start Time     : {start_time}")
        print(f"End Time       : {end_time}")
        print(f"Duration       : {end_time - start_time}")

    except Exception as ex:

        print()
        print("=" * 60)
        print("SUPPLIER ETL FAILED")
        print("=" * 60)
        print(ex)


if __name__ == "__main__":
    main()