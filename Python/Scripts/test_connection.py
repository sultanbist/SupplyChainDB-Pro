import os
import sys

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, ".."))

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from sqlalchemy import text
from Core.database import get_engine, test_connection
from Core.config import SERVER, DATABASE

print("=" * 60)
print("Testing SQL Server Connection")
print("=" * 60)

print(f"Server   : {SERVER}")
print(f"Database : {DATABASE}")

if not test_connection():
    raise SystemExit("Connection failed.")

engine = get_engine()

with engine.connect() as conn:
    print(f"\nConnected Database : {conn.execute(text('SELECT DB_NAME()')).scalar()}")
    print(f"Login User         : {conn.execute(text('SELECT SUSER_NAME()')).scalar()}")
    print(f"Default Schema     : {conn.execute(text('SELECT SCHEMA_NAME()')).scalar()}")

    print("\nTables:\n")

    rows = conn.execute(text("""
        SELECT TABLE_SCHEMA, TABLE_NAME
        FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_TYPE='BASE TABLE'
        ORDER BY TABLE_SCHEMA, TABLE_NAME;
    """))

    for schema, table in rows:
        print(f"{schema}.{table}")