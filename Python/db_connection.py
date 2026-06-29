"""
==============================================================
File Name : db_connection.py
Project   : SupplyChainDB-Pro
Purpose   : Reusable SQL Server database connection
Author    : Sultan Singh
==============================================================
"""

from sqlalchemy import create_engine
from urllib.parse import quote_plus


SERVER = "localhost"
DATABASE = "SupplyChainDW"
DRIVER = "ODBC Driver 17 for SQL Server"


def get_engine():
    """
    Returns a SQLAlchemy Engine for SQL Server.
    """

    connection_string = (
        f"DRIVER={{{DRIVER}}};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        "Trusted_Connection=yes;"
    )

    engine = create_engine(
        f"mssql+pyodbc:///?odbc_connect={quote_plus(connection_string)}"
    )

    return engine