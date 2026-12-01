
from extract import extract_table
from load import load_table

# Extract customers from Supabase
customers_df = extract_table("customers")

# Load customers into the local warehouse
load_table(customers_df, "customers", "customer_id")