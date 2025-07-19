import logging
from pathlib import Path

# Ensure the log directory exists
Path('logs').mkdir(exist_ok=True)

# Configure logging

def configure_logging():
    """
    Set up logging configuration for the application.
    """
    logging.basicConfig(
        level=logging.DEBUG,
        format='[%(asctime)s] [%(levelname)s] %(name)s: %(message)s',
        handlers=[
            logging.FileHandler('logs/bot.log'),
            logging.StreamHandler()
        ]
    )

# Create a logger instance
logger = logging.getLogger(__name__)

# Testing is advised by calling configure_logging() in main.py and logging a test message using logger.info("Test logging") 