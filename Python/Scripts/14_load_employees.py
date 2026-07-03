"""
Load Employee Master Data into SQL Server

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

CSV_FILE = DATA_FOLDER / "Employees.csv"

# ==========================================================
# Functions
# ==========================================================

def load_employees():

    logger.info("Starting Employee Master Load")

    start_time = datetime.now()

    # ------------------------------------------------------
    # Read Employee File
    # ------------------------------------------------------

    df = pd.read_csv(CSV_FILE)

    logger.info(f"Employee records found : {len(df)}")

    engine = get_engine()

    with engine.begin() as conn:

        # --------------------------------------------------
        # Basic Validation
        # --------------------------------------------------

        df = df.dropna(subset=[
            "EmployeeCode",
            "EmployeeName",
            "Department",
            "Designation"
        ])

        df["CreatedDate"] = datetime.now()
        df["ModifiedDate"] = datetime.now()

        # --------------------------------------------------
        # Prepare Final Dataset
        # --------------------------------------------------

        df = df[
            [
                "EmployeeCode",
                "EmployeeName",
                "Department",
                "Designation",
                "CreatedDate",
                "ModifiedDate"
            ]
        ]

        # --------------------------------------------------
        # Debug Info
        # --------------------------------------------------

        logger.info("Final DataFrame columns:")
        logger.info(list(df.columns))

        logger.info(f"Final record count : {len(df)}")

        # --------------------------------------------------
        # Load Dimension Table
        # --------------------------------------------------

        conn.execute(
            text("DELETE FROM dim.DimEmployee")
        )

        df.to_sql(
            name="DimEmployee",
            con=conn,
            schema="dim",
            if_exists="append",
            index=False
        )

    elapsed = datetime.now() - start_time

    logger.info(f"Loaded {len(df)} employee records.")
    logger.info(f"Completed in {elapsed}")

# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    load_employees()