
from src.extract import extract_table, extract_table_chunks
from src.load import load_table
from src.logger import logger
from src.watermark import load_watermark, save_watermark


tables = {
    "categories": "category_id",
    "customers": "customer_id",
    "addresses": "address_id",
    "products": "product_id",
    "orders": "order_id",
    "order_items": "order_item_id",
    "payments": "payment_id"
}

incremental_tables = {
    "orders",
    "order_items",
    "payments"
}


def process_table(table_name, primary_key):
    logger.info(f"Processing {table_name}")

    watermark = None

    if table_name in incremental_tables:
        watermark = load_watermark(table_name)

    # Special handling for the largest table
    if table_name == "order_items":
        total_rows = 0
        max_updated_at = None

        for chunk in extract_table_chunks(
            table_name,
            watermark=watermark,
            chunksize=1000
        ):
            load_table(chunk, table_name, primary_key)

            total_rows += len(chunk)

            chunk_max = chunk["updated_at"].max()

            if max_updated_at is None or chunk_max > max_updated_at:
                max_updated_at = chunk_max

        if max_updated_at is not None:
            save_watermark(table_name, max_updated_at)

        logger.info(
            f"Completed {table_name}: {total_rows} rows processed"
        )

    else:
        dataframe = extract_table(
            table_name,
            watermark=watermark
        )

        load_table(dataframe, table_name, primary_key)

        if (
            table_name in incremental_tables
            and not dataframe.empty
        ):
            save_watermark(
                table_name,
                dataframe["updated_at"].max()
            )

        logger.info(
            f"Completed {table_name}: "
            f"{len(dataframe)} rows processed"
        )


def run_pipeline():
    logger.info("========== Pipeline started ==========")

    failed_tables = []

    for table_name, primary_key in tables.items():
        try:
            process_table(table_name, primary_key)

        except Exception:
            logger.exception(
                f"Failed to process {table_name}"
            )
            failed_tables.append(table_name)

    if failed_tables:
        logger.error(
            f"Pipeline completed with failures: {failed_tables}"
        )
    else:
        logger.info("All tables processed successfully")

    logger.info("========== Pipeline finished ==========")


if __name__ == "__main__":
    run_pipeline()
