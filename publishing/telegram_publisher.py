from aiogram import Bot
import logging
from config.config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHANNEL_ID

# Initialize the Bot object
bot = Bot(token=TELEGRAM_BOT_TOKEN, parse_mode='Markdown')

# Function to publish news to Telegram
async def publish_to_telegram(news: dict) -> bool:
    """
    Publish a news article to a Telegram channel.

    Args:
        news (dict): A dictionary containing news item data.

    Returns:
        bool: True if the message was sent successfully, False otherwise.
    """
    try:
        # Format the message
        message = f"📌 *{news.get('title')}*\n🧠 {news.get('summary')}\n🔗 {news.get('url')}"
        if news.get('tags'):
            tags = news.get('tags').replace(',', ' #') if news.get('tags') else ''
            message += f"\n#{tags}"

        # Send the message to the Telegram channel
        await bot.send_message(chat_id=TELEGRAM_CHANNEL_ID, text=message)
        logging.info(f"✅ Message sent: {news.get('title')}")
        return True
    except Exception as e:
        logging.error(f"❌ Error sending message: {e}")
        return False

# Testing is advised to ensure the function sends messages correctly and handles errors. 