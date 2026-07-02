"""
Load Customer Master into SQL Server

Author : Sultan Singh
Project : SupplyChainDB-Pro
"""
import bootstrap
from pathlib import Path
from datetime import datetime

import pandas as pd
from sqlalchemy import text

from db_connection import get_engine

# ==========================================================
# Project Paths
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FOLDER = PROJECT_ROOT / "Data"

CSV_FILE = DATA_FOLDER / "Customers.csv"


def main():

    start_time = datetime.now()

    print("=" * 60)
    print("CUSTOMER ETL STARTED")
    print("=" * 60)

    try:

        # --------------------------------------------------
        # Verify Source File
        # --------------------------------------------------

        if not CSV_FILE.exists():
            raise FileNotFoundError(f"{CSV_FILE} not found.")

        # --------------------------------------------------
        # Read CSV
        # --------------------------------------------------

        df = pd.read_csv(CSV_FILE)

        print(f"Rows Read : {len(df)}")

        # --------------------------------------------------
        # Database Connection
        # --------------------------------------------------

        engine = get_engine()

        with engine.begin() as connection:

            # Remove Existing Records
            connection.execute(
                text("DELETE FROM dim.DimCustomer")
            )

            # Reset Identity
            connection.execute(
                text("DBCC CHECKIDENT ('dim.DimCustomer', RESEED, 0)")
            )

            # Load Data
            df.to_sql(
                "DimCustomer",
                con=connection,
                schema="dim",
                if_exists="append",
                index=False,
                method="multi"
            )

        end_time = datetime.now()

        print()
        print("=" * 60)
        print("ETL COMPLETED SUCCESSFULLY")
        print("=" * 60)
        print(f"Rows Loaded : {len(df)}")
        print(f"Start Time  : {start_time}")
        print(f"End Time    : {end_time}")
        print(f"Duration    : {end_time - start_time}")

    except Exception as ex:

        print()
        print("=" * 60)
        print("ETL FAILED")
        print("=" * 60)
        print(ex)


if __name__ == "__main__":
    main()