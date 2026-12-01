

from extract import extract_table
from load import load_table

addresses_df = extract_table("addresses")
load_table(addresses_df, "addresses", "address_id")