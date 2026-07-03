import sys
import os
import random
from datetime import datetime, timedelta
import pyodbc

# =====================================================
# FIX: PROJECT ROOT PATH (CORE IMPORT SUPPORT)
# =====================================================
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)
sys.path.append(PROJECT_ROOT)

from Core.config import SERVER, DATABASE, DRIVER, TRUSTED_CONNECTION

# =====================================================
# DB CONNECTION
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
# CONFIG
# =====================================================
NUM_ROWS = 20

start_date = datetime(2024, 1, 1)

# =====================================================
# CLEAN STAGING TABLE (optional but keeps test clean)
# =====================================================
cursor.execute("DELETE FROM stage.SalesStaging")
conn.commit()

# =====================================================
# INSERT QUERY
# =====================================================
insert_query = """
INSERT INTO stage.SalesStaging (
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
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
"""

success = 0

# =====================================================
# GENERATE + INSERT DATA
# =====================================================
for i in range(1, NUM_ROWS + 1):

    date = start_date + timedelta(days=random.randint(0, 200))
    date_key = int(date.strftime("%Y%m%d"))

    product_key = random.randint(1, 10)
    customer_key = random.randint(1, 10)
    warehouse_key = random.randint(1, 5)
    employee_key = random.randint(1, 5)

    ordered_qty = random.randint(1, 20)
    shipped_qty = random.randint(0, ordered_qty)

    unit_price = round(random.uniform(50, 500), 2)

    sales_amount = round(ordered_qty * unit_price, 2)
    discount = round(sales_amount * random.uniform(0.0, 0.1), 2)
    profit = round(sales_amount * random.uniform(0.1, 0.3), 2)

    order_number = f"SO_{1000 + i}"

    try:
        cursor.execute(insert_query, (
            date_key,
            product_key,
            customer_key,
            warehouse_key,
            employee_key,
            order_number,
            ordered_qty,
            shipped_qty,
            unit_price,
            sales_amount,
            discount,
            profit
        ))
        success += 1

    except Exception as e:
        print(f"❌ Error inserting {order_number}: {e}")

# =====================================================
# COMMIT
# =====================================================
conn.commit()

print("\n==============================")
print("🚀 SALES GENERATION COMPLETE")
print("==============================")
print(f"✅ Rows inserted into stage: {success}")

cursor.close()
conn.close()