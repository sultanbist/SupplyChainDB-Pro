"""
=========================================================
Project : SupplyChainDB-Pro
Module  : database.py
Purpose : SQL Server Database Connection Utilities
=========================================================
"""

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from Core.config import SERVER, DATABASE, DRIVER, TRUSTED_CONNECTION
import urllib.parse


def get_connection_string() -> str:
    """
    Build the SQLAlchemy connection string.
    """

    connection = (
        f"DRIVER={{{DRIVER}}};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        f"Trusted_Connection={TRUSTED_CONNECTION};"
    )

    return (
        "mssql+pyodbc:///?odbc_connect="
        + urllib.parse.quote_plus(connection)
    )


def get_engine() -> Engine:
    """
    Return a SQLAlchemy Engine.
    """

    return create_engine(
        get_connection_string(),
        fast_executemany=True,
        future=True
    )


def test_connection() -> bool:
    """
    Test SQL Server connectivity.
    """

    try:
        engine = get_engine()

        with engine.connect() as conn:
            conn.exec_driver_sql("SELECT 1")

        print("✅ Database connection successful.")
        return True

    except Exception as ex:
        print(f"❌ Database connection failed.\n{ex}")
        return False