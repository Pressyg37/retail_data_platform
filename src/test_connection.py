
from sqlalchemy import text

from db import source_engine


try:
    with source_engine.connect() as connection:
        result = connection.execute(
            text("SELECT COUNT(*) FROM shop.customers;")
        )

        customer_count = result.scalar()

        print("Source database connection successful!")
        print(f"Customers in source: {customer_count}")

except Exception as error:
    print("Source database connection failed.")
    print(error)

from db import warehouse_engine

try:
    with warehouse_engine.connect() as connection:
        result = connection.exec_driver_sql(
            "SELECT current_database()"
        )
        print("Warehouse connection successful!")
        print("Database:", result.scalar())

except Exception as error:
    print("Warehouse connection failed:", error)