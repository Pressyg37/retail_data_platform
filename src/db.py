
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from config import SOURCE_DB, WAREHOUSE_DB


def create_db_engine(db_config):
    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username=db_config["user"],
        password=db_config["password"],
        host=db_config["host"],
        port=int(db_config["port"]),
        database=db_config["database"],
    )

    return create_engine(connection_url)


# Create source and warehouse engines
source_engine = create_db_engine(SOURCE_DB)
warehouse_engine = create_db_engine(WAREHOUSE_DB)
