
from src.logger import logger
import pandas as pd
from sqlalchemy import text
from src.db import source_engine, connect_with_retry


TABLES = {
    "categories",
    "customers",
    "addresses",
    "products",
    "orders",
    "order_items",
    "payments"
}


def build_query(table_name, watermark=None):
    if table_name not in TABLES:
        raise ValueError(f"Invalid table name: {table_name}")

    query = f"SELECT * FROM shop.{table_name}"
    params = {}

    if watermark is not None:
        query += " WHERE updated_at >= :watermark"
        params["watermark"] = watermark

    return text(query), params


def extract_table(table_name, watermark=None):
    query, params = build_query(table_name, watermark)

    with connect_with_retry(source_engine) as connection:
        dataframe = pd.read_sql(
            query,
            connection,
            params=params
        )

    logger.info(
        f"Extracted {len(dataframe)} rows from {table_name}"
    )

    return dataframe


def extract_table_chunks(
    table_name,
    watermark=None,
    chunksize=1000
):
    query, params = build_query(table_name, watermark)

    total_rows = 0

    with connect_with_retry(source_engine) as connection:
        chunks = pd.read_sql(
            query,
            connection,
            params=params,
            chunksize=chunksize
        )

        for chunk in chunks:
            total_rows += len(chunk)

            logger.info(
                f"Extracted chunk of {len(chunk)} rows "
                f"from {table_name}"
            )

            yield chunk

    logger.info(
        f"Finished extracting {total_rows} rows "
        f"from {table_name}"
    )

