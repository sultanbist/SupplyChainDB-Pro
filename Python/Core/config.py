"""
=========================================================
Project : SupplyChainDB-Pro
Module  : config.py
Purpose : Central configuration settings
=========================================================
"""

from pathlib import Path

# -------------------------------------------------------
# Project Paths
# -------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_FOLDER = PROJECT_ROOT / "Data"

# -------------------------------------------------------
# SQL Server Configuration
# -------------------------------------------------------

SERVER = "SULTAN-BOLIN"

DATABASE = "SupplyChainDW"

DRIVER = "ODBC Driver 17 for SQL Server"

TRUSTED_CONNECTION = "yes"

# -------------------------------------------------------
# ETL Settings
# -------------------------------------------------------

CHUNK_SIZE = 1000