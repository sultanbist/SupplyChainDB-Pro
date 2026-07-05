"""
Load Employee Master Data into SQL Server

Author  : Sultan Singh
Project : SupplyChainDB-Pro

Loads:
CSV
    ↓
Stage.EmployeeStaging
    ↓
etl.usp_LoadDimEmployee (MERGE)
    ↓
dim.DimEmployee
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

CSV_FILE = DATA_FOLDER / "Employees.csv"

logger = get_logger()

# ==========================================================
# Main Function
# ==========================================================

def load_employees():

    logger.info("=" * 60)
    logger.info("EMPLOYEE MASTER LOAD STARTED")
    logger.info("=" * 60)

    start_time = datetime.now()

    # ------------------------------------------------------
    # Read CSV
    # ------------------------------------------------------

    df = pd.read_csv(CSV_FILE)

    logger.info(f"Employee records found : {len(df)}")

    # ------------------------------------------------------
    # Basic Validation
    # ------------------------------------------------------

    df = df.dropna(
        subset=[
            "EmployeeCode",
            "EmployeeName",
            "Department",
            "Designation",
        ]
    )

    current_time = datetime.now()

    df["CreatedDate"] = current_time
    df["ModifiedDate"] = current_time

    # ------------------------------------------------------
    # Keep Required Columns
    # ------------------------------------------------------

    df = df[
        [
            "EmployeeCode",
            "EmployeeName",
            "Department",
            "Designation",
            "CreatedDate",
            "ModifiedDate",
        ]
    ]

    logger.info(f"Valid employee records : {len(df)}")

    engine = get_engine()

    # ------------------------------------------------------
    # Load Stage
    # ------------------------------------------------------

    with engine.begin() as conn:

        logger.info("Clearing Stage.EmployeeStaging...")

        conn.execute(text("TRUNCATE TABLE Stage.EmployeeStaging"))

        logger.info("Loading Stage.EmployeeStaging...")

        df.to_sql(
            name="EmployeeStaging",
            con=conn,
            schema="Stage",
            if_exists="append",
            index=False,
            chunksize=1000,
        )

        logger.info("Executing etl.usp_LoadDimEmployee...")

        conn.execute(text("EXEC etl.usp_LoadDimEmployee"))

    elapsed = datetime.now() - start_time

    logger.info("=" * 60)
    logger.info("EMPLOYEE MASTER LOAD COMPLETED")
    logger.info(f"Records Processed : {len(df)}")
    logger.info(f"Elapsed Time      : {elapsed}")
    logger.info("=" * 60)


# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    load_employees()