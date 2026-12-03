
from src.logger import logger
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from src.config import SOURCE_DB, WAREHOUSE_DB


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


import time
from sqlalchemy.exc import SQLAlchemyError


def connect_with_retry(engine, attempts=3, delay=2):
    for attempt in range(1, attempts + 1):
        try:
            return engine.connect()

        except SQLAlchemyError:
            logger.warning(
                f"Database connection attempt "
                f"{attempt}/{attempts} failed"
            )

            if attempt == attempts:
                logger.exception(
                    "Database connection failed after retries"
                )
                raise

            time.sleep(delay)

