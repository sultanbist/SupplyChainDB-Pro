import sys
import os
import pyodbc
from datetime import datetime

# =====================================================
# FIX: ADD PROJECT ROOT TO PYTHON PATH
# (THIS SOLVES "No module named Core")
# =====================================================
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)
sys.path.append(PROJECT_ROOT)

# =====================================================
# CORE IMPORT
# =====================================================
from Core.config import SERVER, DATABASE, DRIVER, TRUSTED_CONNECTION

# =====================================================
# DATABASE CONNECTION
# =====================================================
conn_str = (
    f"DRIVER={DRIVER};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    f"TRUSTED_CONNECTION={TRUSTED_CONNECTION};"
)

conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

print("✅ Connected to SupplyChainDW")

# =====================================================
# SAFE CONVERSION HELPERS
# =====================================================
def safe_int(v):
    try:
        if v is None:
            return 0
        return int(v)
    except:
        return 0


def safe_float(v):
    try:
        if v is None:
            return 0.0
        return float(v)
    except:
        return 0.0

# =====================================================
# SOURCE: STAGING TABLE (CORRECT FLOW)
# =====================================================
source_query = """
SELECT
    DateKey,
    ProductKey,
    CustomerKey,
    WarehouseKey,
    EmployeeKey,
    SalesOrderNumber,
    OrderedQty,
    ShippedQty,
    UnitPrice,
    SalesAmount,
    DiscountAmount,
    Profit
FROM stage.SalesStaging
"""

cursor.execute(source_query)
rows = cursor.fetchall()

print(f"📊 Records fetched from staging: {len(rows)}")

# STOP IF NO DATA
if len(rows) == 0:
    print("⚠️ No data found in stage.SalesStaging. ETL stopped.")
    cursor.close()
    conn.close()
    exit()

# =====================================================
# TARGET INSERT (FACT TABLE)
# =====================================================
insert_query = """
INSERT INTO fact.FactSales (
    DateKey,
    ProductKey,
    CustomerKey,
    WarehouseKey,
    EmployeeKey,
    SalesOrderNumber,
    OrderedQty,
    ShippedQty,
    UnitPrice,
    SalesAmount,
    DiscountAmount,
    Profit,
    CreatedDate
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
"""

success = 0
fail = 0

for r in rows:
    try:
        cursor.execute(insert_query, (
            r.DateKey,
            r.ProductKey,
            r.CustomerKey,
            r.WarehouseKey,
            r.EmployeeKey,
            r.SalesOrderNumber,
            safe_int(r.OrderedQty),
            safe_int(r.ShippedQty),
            safe_float(r.UnitPrice),
            safe_float(r.SalesAmount),
            safe_float(r.DiscountAmount),
            safe_float(r.Profit),
            datetime.now()
        ))
        success += 1

    except Exception as e:
        fail += 1
        print(f"❌ Error in Order {r.SalesOrderNumber}: {e}")

# =====================================================
# COMMIT TRANSACTION
# =====================================================
conn.commit()

print("\n==============================")
print("🚀 FACT SALES LOAD COMPLETE")
print("==============================")
print(f"✅ Success: {success}")
print(f"❌ Failed: {fail}")

# =====================================================
# CLEANUP
# =====================================================
cursor.close()
conn.close()

print("🔒 Connection closed")