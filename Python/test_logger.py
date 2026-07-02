from Core.logger import get_logger

logger = get_logger()

logger.info("Reading Products.csv")
logger.warning("Duplicate ProductCode found")
logger.error("Unable to connect to database")
logger.info("ETL Completed Successfully")