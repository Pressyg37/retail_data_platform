
from src.logger import logger
from sqlalchemy import MetaData, Table
from sqlalchemy.dialects.postgresql import insert

from src.db import warehouse_engine, connect_with_retry


def load_table(dataframe, table_name, primary_key):
    if dataframe.empty:
        logger.info(f"No records to load into staging.{table_name}")
        return

    # Replace missing values with None
    dataframe = dataframe.astype(object).where(
        dataframe.notna(), None
    )

    # Load the existing warehouse table structure
    table = Table(
        table_name,
        MetaData(),
        schema="staging",
        autoload_with=warehouse_engine
    )

    records = dataframe.to_dict(orient="records")

    # Prepare PostgreSQL upsert
    statement = insert(table)

    update_values = {
        column.name: statement.excluded[column.name]
        for column in table.columns
        if column.name != primary_key
    }

    statement = statement.on_conflict_do_update(
        index_elements=[table.c[primary_key]],
        set_=update_values
    )

    # Load records in batches of 500
    batch_size = 500

    # Execute inside a transaction
    with warehouse_engine.begin() as connection:
        for start in range(0, len(records), batch_size):
            batch = records[start:start + batch_size]

            connection.execute(statement, batch)

    logger.info(
        f"Upserted {len(records)} rows into staging.{table_name}"
    )
