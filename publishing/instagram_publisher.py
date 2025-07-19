import logging
from instagrapi import Client
from config.config import INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD
import requests
from io import BytesIO
from PIL import Image
import tempfile
from pathlib import Path

# Initialize the Instagram client
client = Client()

# Function to publish news to Instagram
def publish_to_instagram(news: dict) -> bool:
    """
    Publish a news post to Instagram.

    Args:
        news (dict): A dictionary containing news item data.

    Returns:
        bool: True if the post was published successfully, False otherwise.
    """
    try:
        # Login to Instagram
        client.login(INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD)

        # Download image or use a placeholder
        image_url = news.get('image_url')
        if image_url:
            response = requests.get(image_url)
            image = Image.open(BytesIO(response.content))
        else:
            image = Image.open('path/to/placeholder.jpg')

        # Prepare the caption
        caption = f"📌 {news.get('title')}\n🧠 {news.get('summary')}\n🔗 {news.get('url')}"
        if len(caption) > 2200:
            caption = caption[:2197] + '...'

        # Save the image to a temporary file
        with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as temp_file:
            image.save(temp_file, format='JPEG')
            temp_file_path = temp_file.name

        # Convert the file path to a Path object
        temp_file_path = Path(temp_file_path)

        # Upload the post
        client.photo_upload(temp_file_path, caption)
        logging.info(f"✅ Post published: {news.get('title')}")
        return True
    except Exception as e:
        logging.error(f"❌ Error publishing post: {e}")
        return False

# Testing is advised to ensure the function publishes posts correctly and handles errors. 