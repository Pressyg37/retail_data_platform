
import pandas as pd
from sqlalchemy import text

from db import source_engine


def extract_table(table_name):
    query = text(f"SELECT * FROM shop.{table_name}")

    with source_engine.connect() as connection:
        dataframe = pd.read_sql(query, connection)

    print(f"Extracted {len(dataframe)} rows from {table_name}")

    return dataframe
