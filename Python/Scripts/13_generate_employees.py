"""
Generate Employee Master Data for SupplyChainDB-Pro

Author  : Sultan Singh
Project : SupplyChainDB-Pro
"""

# ==========================================================
# Project Bootstrap
# ==========================================================

import bootstrap

# ==========================================================
# Standard Library Imports
# ==========================================================

from pathlib import Path
import random
from datetime import datetime

# ==========================================================
# Third-Party Imports
# ==========================================================

import pandas as pd

# ==========================================================
# Project Imports
# ==========================================================

from Core.logger import get_logger

# ==========================================================
# Configuration
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_FOLDER = PROJECT_ROOT / "Data"

OUTPUT_FILE = DATA_FOLDER / "Employees.csv"

logger = get_logger()

# ==========================================================
# Master Data Pools
# ==========================================================

departments = [
    "Procurement",
    "Warehouse",
    "Sales",
    "Finance",
    "Logistics",
    "Operations",
    "Quality",
]

designations = {
    "Procurement": [
        "Purchase Manager",
        "Buyer",
        "Senior Buyer",
    ],
    "Warehouse": [
        "Warehouse Manager",
        "Inventory Executive",
        "Store Officer",
    ],
    "Sales": [
        "Sales Executive",
        "Area Sales Manager",
    ],
    "Finance": [
        "Finance Executive",
        "Accounts Officer",
    ],
    "Logistics": [
        "Logistics Coordinator",
        "Dispatch Executive",
    ],
    "Quality": [
        "Quality Inspector",
        "QA Executive",
    ],
    "Operations": [
        "Operations Manager",
        "Operations Executive",
    ],
}

first_names = [
    "Amit", "Neha", "Rahul", "Priya", "Vikram",
    "Sneha", "Arjun", "Karan", "Pooja", "Rohit",
    "Anjali", "Suresh", "Meera", "Aditya", "Kavita",
    "Nitin", "Deepa", "Manish", "Ritu", "Sanjay",
    "Alok", "Divya", "Harsh", "Komal", "Yash",
]

last_names = [
    "Sharma", "Verma", "Mehta", "Singh", "Patel",
    "Joshi", "Nair", "Gupta", "Kulkarni", "Desai",
    "Iyer", "Reddy", "Kapoor", "Malhotra", "Chopra",
]

# ==========================================================
# Main Function
# ==========================================================

def generate_employees(num_employees: int = 25):

    logger.info("=" * 60)
    logger.info("EMPLOYEE MASTER DATA GENERATION STARTED")
    logger.info("=" * 60)

    start_time = datetime.now()

    employees = []
    used_names = set()

    for i in range(1, num_employees + 1):

        employee_code = f"EMP{i:03d}"

        # Ensure unique employee name
        while True:
            first = random.choice(first_names)
            last = random.choice(last_names)
            employee_name = f"{first} {last}"

            if employee_name not in used_names:
                used_names.add(employee_name)
                break

        department = random.choice(departments)
        designation = random.choice(designations[department])

        employees.append(
            [
                employee_code,
                employee_name,
                department,
                designation,
            ]
        )

    df = pd.DataFrame(
        employees,
        columns=[
            "EmployeeCode",
            "EmployeeName",
            "Department",
            "Designation",
        ],
    )

    df.to_csv(
        OUTPUT_FILE,
        index=False,
    )

    elapsed = datetime.now() - start_time

    logger.info(f"Generated employee records : {len(df)}")
    logger.info(f"Output file                : {OUTPUT_FILE}")
    logger.info(f"Elapsed Time               : {elapsed}")
    logger.info("=" * 60)
    logger.info("EMPLOYEE MASTER DATA GENERATION COMPLETED")
    logger.info("=" * 60)


# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    generate_employees()