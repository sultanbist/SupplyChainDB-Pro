"""
Generate Employee Master Data for SupplyChainDB-Pro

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

import random

# ==========================================================
# Third-Party Imports
# ==========================================================

import pandas as pd

# ==========================================================
# Project Imports
# ==========================================================

from Core.config import DATA_FOLDER
from Core.logger import get_logger

# ==========================================================
# Logger
# ==========================================================

logger = get_logger()

# ==========================================================
# Configuration
# ==========================================================

OUTPUT_FILE = DATA_FOLDER / "Employees.csv"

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
    "Quality"
]

designations = {
    "Procurement": [
        "Purchase Manager",
        "Buyer",
        "Senior Buyer"
    ],
    "Warehouse": [
        "Warehouse Manager",
        "Inventory Executive",
        "Store Officer"
    ],
    "Sales": [
        "Sales Executive",
        "Area Sales Manager"
    ],
    "Finance": [
        "Finance Executive",
        "Accounts Officer"
    ],
    "Logistics": [
        "Logistics Coordinator",
        "Dispatch Executive"
    ],
    "Quality": [
        "Quality Inspector",
        "QA Executive"
    ],
    "Operations": [
        "Operations Manager",
        "Operations Executive"
    ]
}

first_names = [
    "Amit", "Neha", "Rahul", "Priya", "Vikram",
    "Sneha", "Arjun", "Karan", "Pooja", "Rohit",
    "Anjali", "Suresh", "Meera", "Aditya", "Kavita",
    "Nitin", "Deepa", "Manish", "Ritu", "Sanjay",
    "Alok", "Divya", "Harsh", "Komal", "Yash"
]

last_names = [
    "Sharma", "Verma", "Mehta", "Singh", "Patel",
    "Joshi", "Nair", "Gupta", "Kulkarni", "Desai",
    "Iyer", "Reddy", "Kapoor", "Malhotra", "Chopra"
]

# ==========================================================
# Employee Generation
# ==========================================================

def generate_employees(num_employees: int = 25):
    logger.info("Starting Employee Master Data Generation")

    employees = []

    used_names = set()

    for i in range(1, num_employees + 1):

        employee_code = f"EMP{i:03d}"

        # Ensure unique name
        while True:
            first = random.choice(first_names)
            last = random.choice(last_names)
            name = f"{first} {last}"
            if name not in used_names:
                used_names.add(name)
                break

        department = random.choice(departments)
        designation = random.choice(designations[department])

        employees.append([
            employee_code,
            name,
            department,
            designation
        ])

    df = pd.DataFrame(employees, columns=[
        "EmployeeCode",
        "EmployeeName",
        "Department",
        "Designation"
    ])

    df.to_csv(OUTPUT_FILE, index=False)

    logger.info(f"Generated {len(df)} employee records")
    logger.info(f"Saved to {OUTPUT_FILE}")

# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    generate_employees()