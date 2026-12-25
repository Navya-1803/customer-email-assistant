import logging

from app.config.settings import settings
from app.config.logging_config import setup_logging


def main():

    setup_logging()

    logger = logging.getLogger(__name__)

    logger.info("=" * 55)
    logger.info("       %s", settings.APP_NAME)
    logger.info("=" * 55)

    logger.info("Application initialized successfully!")
    logger.info("Environment: %s", settings.APP_ENV)
    logger.info("Debug Mode: %s", settings.DEBUG)


if __name__ == "__main__":
    main()