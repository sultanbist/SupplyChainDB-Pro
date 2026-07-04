"""
Project Configuration

Central configuration for SupplyChainDB-Pro
"""

from pathlib import Path

# ==========================================================
# Project Paths
# ==========================================================

# File location:
# SupplyChainDB-Pro/Core/config.py

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FOLDER = PROJECT_ROOT / "Data"
LOG_FOLDER = PROJECT_ROOT / "Logs"
SQL_FOLDER = PROJECT_ROOT / "SQL"

# ==========================================================
# SQL Server Configuration
# ==========================================================

SERVER = "localhost"
DATABASE = "SupplyChainDW"
DRIVER = "ODBC Driver 17 for SQL Server"
TRUSTED_CONNECTION = "yes"