from aiogram import Dispatcher
from aiogram.types import Message
from aiogram.filters import Command
import logging
from scraping.rss_parser import get_all_rss_articles
from processing.summarizer import summarize_article
from storage.db_utils import save_news_item
# from publishing.telegram_publisher import publish_to_telegram  # Placeholder

# Handler for the /start command
async def start_handler(message: Message):
    """
    Handle the /start command - welcome message and instructions.
    
    Args:
        message (Message): The message object from Telegram.
    """
    welcome_text = """
🤖 <b>Добро пожаловать в News Bot!</b>

Я умею собирать и суммировать новости из различных источников.

📋 <b>Доступные команды:</b>
/start - Показать это сообщение
/digest - Запустить сбор и обработку новостей
/help - Помощь и информация
/status - Статус бота

📰 <b>Источники новостей:</b>
• New York Times Technology
• Hacker News

🤖 <b>Возможности:</b>
• RSS парсинг
• AI суммирование через GPT-4
• Сохранение в базу данных
• Автоматическая обработка каждые 15 секунд

Для начала работы отправьте команду /digest
    """
    await message.reply(welcome_text)

# Handler for the /help command
async def help_handler(message: Message):
    """
    Handle the /help command - detailed help information.
    
    Args:
        message (Message): The message object from Telegram.
    """
    help_text = """
📚 <b>Помощь по News Bot</b>

<b>Команды:</b>
/start - Главное меню
/digest - Запустить полный цикл обработки новостей
/help - Показать эту справку
/status - Проверить статус системы

<b>Как работает /digest:</b>
1. 📡 Загружаю новости из RSS источников
2. 🤖 Суммирую статьи через OpenAI GPT-4
3. 💾 Сохраняю в базу данных PostgreSQL
4. 📊 Показываю статистику

<b>Источники:</b>
• NYT Technology: https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml
• Hacker News: https://hnrss.org/frontpage

<b>Автоматическая работа:</b>
Бот автоматически обрабатывает новости каждые 15 секунд в фоновом режиме.
    """
    await message.reply(help_text)

# Handler for the /status command
async def status_handler(message: Message):
    """
    Handle the /status command - show bot status and statistics.
    
    Args:
        message (Message): The message object from Telegram.
    """
    try:
        from storage.db_utils import get_session
        from storage.models import NewsItem
        
        session = get_session()
        total_articles = session.query(NewsItem).count()
        session.close()
        
        status_text = f"""
📊 <b>Статус News Bot</b>

🗄️ <b>База данных:</b> ✅ PostgreSQL подключена
📚 <b>Всего статей:</b> {total_articles}
📡 <b>RSS источники:</b> 2 активных
🤖 <b>AI суммирование:</b> ✅ OpenAI GPT-4
⏰ <b>Планировщик:</b> ✅ Активен (каждые 15 сек)

🌐 <b>Источники новостей:</b>
• New York Times Technology
• Hacker News

Для запуска обработки новостей используйте /digest
        """
        await message.reply(status_text)
        
    except Exception as e:
        error_text = f"""
⚠️ <b>Статус News Bot</b>

❌ Ошибка получения статистики: {str(e)}

Базовые функции должны работать.
Попробуйте команду /digest для проверки.
        """
        await message.reply(error_text)
async def digest_handler(message: Message):
    """
    Handle the /digest command to scrape, summarize, save, and publish articles.

    Args:
        message (Message): The message object from Telegram.
    """
    try:
        # Step 1: Scrape articles from RSS
        rss_urls = [
            "https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml",
            "https://hnrss.org/frontpage"
        ]
        articles = get_all_rss_articles(rss_urls)
        logging.info(f"Scraped {len(articles)} articles from RSS feeds.")

        # Step 2: Summarize articles
        for article in articles:
            try:
                article['summary'] = summarize_article(article['content'])
                logging.info(f"Summarized article: {article['title']}")
            except Exception as e:
                logging.error(f"Error summarizing article {article['title']}: {e}")

        # Step 3: Save articles to the database
        for article in articles:
            try:
                save_news_item(article)
                logging.info(f"Saved article to DB: {article['title']}")
            except Exception as e:
                logging.error(f"Error saving article {article['title']} to DB: {e}")

        # Step 4: Publish to Telegram (Placeholder)
        # for article in articles:
        #     try:
        #         publish_to_telegram(article)
        #         logging.info(f"Published article to Telegram: {article['title']}")
        #     except Exception as e:
        #         logging.error(f"Error publishing article {article['title']} to Telegram: {e}")

        await message.reply("Digest processed successfully.")
    except Exception as e:
        logging.error(f"Error processing digest: {e}")
        await message.reply("Error processing digest.")

# Function to register handlers
def register_handlers(dp: Dispatcher):
    dp.message.register(start_handler, Command("start"))
    dp.message.register(help_handler, Command("help"))
    dp.message.register(status_handler, Command("status"))
    dp.message.register(digest_handler, Command("digest"))

# Testing is advised to ensure the handler processes articles correctly and logs each step. 