import os
import sys
sys.path.append(os.path.dirname(__file__))

from extract import extract
from transform import transform
from load import load
from logger import get_logger

logger = get_logger("pipeline")

def run_pipeline():
    logger.info("=" * 50)
    logger.info("ETL PIPELINE STARTED")
    logger.info("=" * 50)

    try:
        data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'results.txt')
        
        logger.info("Starting extraction...")
        raw_df = extract(data_path)
        logger.info(f"Extraction complete — shape: {raw_df.shape}")

        logger.info("Starting transformation...")
        transformed = transform(raw_df)
        for table, df in transformed.items():
            logger.info(f"Transformed '{table}' — {df.shape[0]} rows")

        logger.info("Starting load...")
        load(transformed)
        logger.info("Load complete")

        logger.info("=" * 50)
        logger.info("ETL PIPELINE COMPLETED SUCCESSFULLY")
        logger.info("=" * 50)

    except Exception as e:
        logger.error(f"Pipeline failed: {e}", exc_info=True)
        raise

if __name__ == "__main__":
    run_pipeline()