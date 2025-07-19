#!/usr/bin/env python3
"""
Test script to verify that all components of the news bot are working correctly.
"""

import logging
from config.logging_config import configure_logging
from config.config import TELEGRAM_BOT_TOKEN, OPENAI_API_KEY
from storage.db_utils import init_db
from scraping.rss_parser import get_all_rss_articles
from processing.summarizer import summarize_article

def main():
    """Test the main components of the news bot."""
    
    # Configure logging
    configure_logging()
    logging.info("🚀 Starting news bot component tests...")
    
    # Test 1: Database initialization
    try:
        init_db()
        logging.info("✅ Database initialized successfully")
    except Exception as e:
        logging.error(f"❌ Database initialization failed: {e}")
        return False
    
    # Test 2: Configuration loading
    try:
        assert TELEGRAM_BOT_TOKEN, "TELEGRAM_BOT_TOKEN is missing"
        assert OPENAI_API_KEY, "OPENAI_API_KEY is missing"
        logging.info("✅ Configuration loaded successfully")
    except Exception as e:
        logging.error(f"❌ Configuration loading failed: {e}")
        return False
    
    # Test 3: RSS parsing
    try:
        test_urls = ["https://hnrss.org/frontpage"]
        articles = get_all_rss_articles(test_urls)
        logging.info(f"✅ RSS parsing successful, found {len(articles)} articles")
    except Exception as e:
        logging.error(f"❌ RSS parsing failed: {e}")
        return False
    
    # Test 4: Article summarization (if articles available)
    if articles and len(articles) > 0:
        try:
            test_article = articles[0]
            summary = summarize_article(test_article.get('content', 'Test content'))
            logging.info(f"✅ Article summarization successful")
        except Exception as e:
            logging.error(f"❌ Article summarization failed: {e}")
            return False
    
    logging.info("🎉 All components tested successfully! The news bot is ready to run.")
    return True

if __name__ == '__main__':
    success = main()
    if success:
        print("\n🎯 NEWS BOT IS READY!")
        print("To start the bot, run: python main.py")
    else:
        print("\n❌ Some components failed. Please check the logs.")
