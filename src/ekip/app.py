from ekip.config.settings import settings
from ekip.logger.logging import logger
from ekip.utils.common import ensure_directory


def bootstrap():
    """
    Initialize the EKIP application.
    """

    logger.info("=" * 60)
    logger.info("Starting Enterprise Knowledge Intelligence Platform")
    logger.info("=" * 60)

    # Create required directories
    ensure_directory(settings.DATA_DIR)
    ensure_directory(settings.INCOMING_DIR)
    ensure_directory(settings.RAW_DATA_DIR)
    ensure_directory(settings.PROCESSED_DATA_DIR)
    ensure_directory(settings.ARCHIVE_DIR)
    ensure_directory(settings.TEMP_DIR)
    ensure_directory(settings.VECTOR_STORE_DIR)

    logger.info("Directories verified.")

    logger.info(f"Environment : {settings.ENVIRONMENT}")
    logger.info(f"LLM Provider : {settings.LLM_PROVIDER}")
    logger.info(f"Embedding Model : {settings.EMBEDDING_MODEL}")

    logger.info("Application initialized successfully.")


if __name__ == "__main__":
    bootstrap()