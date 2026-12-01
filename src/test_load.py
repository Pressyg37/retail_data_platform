

from extract import extract_table
from load import load_table

# Extract categories
categories_df = extract_table("categories")

# Upsert categories into the warehouse
load_table(categories_df, "categories", "category_id")
