import tweepy
import logging
from config.config import TWITTER_API_KEY, TWITTER_API_SECRET, TWITTER_ACCESS_TOKEN, TWITTER_ACCESS_TOKEN_SECRET

# Initialize the Tweepy client
client = tweepy.Client(
    consumer_key=TWITTER_API_KEY,
    consumer_secret=TWITTER_API_SECRET,
    access_token=TWITTER_ACCESS_TOKEN,
    access_token_secret=TWITTER_ACCESS_TOKEN_SECRET
)

# Function to publish news to Twitter
def publish_to_twitter(news: dict) -> bool:
    """
    Publish a news article to Twitter.

    Args:
        news (dict): A dictionary containing news item data.

    Returns:
        bool: True if the tweet was sent successfully, False otherwise.
    """
    try:
        # Format the message
        message = f"{news.get('title')}\n{news.get('summary', '')}\n{news.get('url')}"
        if len(message) > 280:
            message = message[:277] + '...'

        # Send the tweet
        client.create_tweet(text=message)
        logging.info(f"✅ Tweet sent: {news.get('title')}")
        return True
    except Exception as e:
        logging.error(f"❌ Error sending tweet: {e}")
        return False

# Testing is advised to ensure the function sends tweets correctly and handles errors. 