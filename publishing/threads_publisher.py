import logging
import requests
from config.config import THREADS_WEBHOOK_URL

# Function to publish news to Threads
def publish_to_threads(news: dict) -> bool:
    """
    Publish a news post to Threads via webhook.

    Args:
        news (dict): A dictionary containing news item data.

    Returns:
        bool: True if the HTTP request returns 200, else False.
    """
    try:
        # Format the payload
        payload = {
            "text": f"📌 {news.get('title')}\n🧠 {news.get('summary')}\n🔗 {news.get('url')}"
        }

        # Send the POST request
        response = requests.post(THREADS_WEBHOOK_URL, json=payload, timeout=10)

        # Log the response
        if response.status_code == 200:
            logging.info(f"✅ Post sent to Threads: {news.get('title')}")
            return True
        else:
            logging.error(f"❌ Failed to send post to Threads: {response.status_code} {response.text}")
            return False
    except Exception as e:
        logging.error(f"❌ Error sending post to Threads: {e}")
        return False

# Testing is advised to ensure the function sends posts correctly and handles errors. 