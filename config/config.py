import os
from dotenv import load_dotenv
import logging

# Load environment variables from .env file
load_dotenv()

# Example function to get environment variable or raise an error

def get_env_or_error(name: str) -> str:
    """
    Retrieve an environment variable or raise an error if not found.

    Args:
        name (str): The name of the environment variable.

    Returns:
        str: The value of the environment variable.

    Raises:
        KeyError: If the environment variable is not found.
    """
    value = os.getenv(name)
    if value is None:
        logging.error(f"Environment variable '{name}' is missing.")
        raise KeyError(f"Environment variable '{name}' is missing.")
    return value

# Expose essential environment variables as global variables
TELEGRAM_API_ID = get_env_or_error('TELEGRAM_API_ID')
TELEGRAM_API_HASH = get_env_or_error('TELEGRAM_API_HASH')
TELEGRAM_BOT_TOKEN = get_env_or_error('TELEGRAM_BOT_TOKEN')
OPENAI_API_KEY = get_env_or_error('OPENAI_API_KEY')

# Database configuration
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///news.db')

# Optional environment variables for social media integration
# TWITTER_API_KEY = os.getenv('TWITTER_API_KEY')
# TWITTER_API_SECRET = os.getenv('TWITTER_API_SECRET')
# TWITTER_ACCESS_TOKEN = os.getenv('TWITTER_ACCESS_TOKEN')
# TWITTER_ACCESS_TOKEN_SECRET = os.getenv('TWITTER_ACCESS_TOKEN_SECRET')
# INSTAGRAM_USERNAME = os.getenv('INSTAGRAM_USERNAME')
# INSTAGRAM_PASSWORD = os.getenv('INSTAGRAM_PASSWORD')
# THREADS_WEBHOOK_URL = os.getenv('THREADS_WEBHOOK_URL')


# Testing is advised for the get_env_or_error function to ensure it correctly raises errors for missing variables. 