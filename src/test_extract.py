
from extract import extract_table

customers_df = extract_table("customers")

print(customers_df.head())
print(f"Columns: {customers_df.columns.tolist()}")
