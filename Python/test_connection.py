from sqlalchemy import text
from db_connection import get_engine

try:
    engine = get_engine()

    with engine.connect() as conn:
        result = conn.execute(text("SELECT DB_NAME()"))

        print("====================================")
        print("Connection Successful")
        print(f"Database : {result.scalar()}")
        print("====================================")

except Exception as ex:
    print("Connection Failed")
    print(ex)