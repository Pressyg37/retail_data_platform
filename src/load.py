
from sqlalchemy import MetaData, Table
from sqlalchemy.dialects.postgresql import insert

from db import warehouse_engine


def load_table(dataframe, table_name, primary_key):
    if dataframe.empty:
        print(f"No records to load into staging.{table_name}")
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
    statement = insert(table).values(records)

    update_values = {
        column.name: getattr(statement.excluded, column.name)
        for column in table.columns
        if column.name != primary_key
    }

    statement = statement.on_conflict_do_update(
        index_elements=[table.c[primary_key]],
        set_=update_values
    )

    # Execute inside a transaction
    with warehouse_engine.begin() as connection:
        connection.execute(statement)

    print(
        f"Upserted {len(dataframe)} rows into staging.{table_name}"
    )
