import asyncio
import logging
import signal
import sys
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from config.config import TELEGRAM_BOT_TOKEN
from config.logging_config import configure_logging
from bot.commands import register_handlers
from bot.scheduler import start_scheduler
from storage.db_utils import init_db

# Configure logging
configure_logging()

# Initialize the bot and dispatcher
bot = Bot(token=TELEGRAM_BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
dp = Dispatcher()

# Global variable to track shutdown
shutdown_event = asyncio.Event()

async def shutdown_handler():
    """Handle graceful shutdown"""
    logging.info("🛑 Получен сигнал остановки, завершаю работу...")
    shutdown_event.set()

def signal_handler(signum, frame):
    """Handle system signals"""
    logging.info(f"📡 Получен сигнал {signum}")
    asyncio.create_task(shutdown_handler())

async def main():
    """
    Main entry point for launching the Telegram bot.
    """
    # Set up signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    try:
        # Initialize database
        init_db()
        logging.info("Database initialized successfully.")

        # Register command handlers
        register_handlers(dp)

        # Start the scheduler
        start_scheduler()

        # Start polling
        logging.info("Bot is starting...")
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Error during startup: {e}")
    finally:
        # Gracefully shutdown
        await bot.close()
        logging.info("Bot has been shut down.")

if __name__ == '__main__':
    asyncio.run(main())

# Testing is advised to ensure the bot starts correctly, handlers are registered, and the scheduler runs. 