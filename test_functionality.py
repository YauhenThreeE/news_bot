#!/usr/bin/env python3
"""
🧪 NEWS BOT FUNCTIONALITY TEST
Тестирование функциональности бота - откуда берутся новости и куда публикуются
"""

import logging
from config.logging_config import configure_logging
from scraping.rss_parser import get_all_rss_articles
from processing.summarizer import summarize_article
from storage.db_utils import save_news_item, get_session

def test_news_sources():
    """Тестирование источников новостей"""
    print("📰 ТЕСТИРОВАНИЕ ИСТОЧНИКОВ НОВОСТЕЙ")
    print("=" * 50)
    
    # RSS источники из bot/commands.py
    rss_urls = [
        "https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml",
        "https://hnrss.org/frontpage"
    ]
    
    print(f"📡 Источники RSS:")
    for i, url in enumerate(rss_urls, 1):
        print(f"  {i}. {url}")
    print()
    
    try:
        print("🔄 Загружаю новости...")
        articles = get_all_rss_articles(rss_urls)
        print(f"✅ Загружено {len(articles)} статей")
        print()
        
        if articles:
            print("📋 ПРИМЕРЫ СТАТЕЙ:")
            print("-" * 30)
            for i, article in enumerate(articles[:3], 1):  # Показать первые 3
                print(f"{i}. {article.get('title', 'Без заголовка')}")
                print(f"   📅 Дата: {article.get('published', 'Неизвестно')}")
                print(f"   🔗 Ссылка: {article.get('link', 'Нет ссылки')}")
                print(f"   📝 Описание: {article.get('description', 'Нет описания')[:100]}...")
                print()
                
        return articles
    except Exception as e:
        print(f"❌ Ошибка загрузки новостей: {e}")
        return []

def test_ai_summarization(articles):
    """Тестирование AI суммирования"""
    print("🤖 ТЕСТИРОВАНИЕ AI СУММИРОВАНИЯ")
    print("=" * 50)
    
    if not articles:
        print("❌ Нет статей для суммирования")
        return
    
    # Берем первую статью для теста
    test_article = articles[0]
    print(f"📰 Тестируем на статье: {test_article.get('title', 'Без заголовка')}")
    print()
    
    try:
        content = test_article.get('content') or test_article.get('description', '')
        if content:
            print("🔄 Генерирую краткое изложение...")
            summary = summarize_article(content)
            print(f"✅ Суммирование успешно")
            print()
            print("📝 РЕЗУЛЬТАТ СУММИРОВАНИЯ:")
            print("-" * 30)
            print(summary)
            print()
            return summary
        else:
            print("❌ Нет контента для суммирования")
    except Exception as e:
        print(f"❌ Ошибка суммирования: {e}")

def test_database_storage(articles):
    """Тестирование сохранения в базу данных"""
    print("🗄️  ТЕСТИРОВАНИЕ БАЗЫ ДАННЫХ")
    print("=" * 50)
    
    if not articles:
        print("❌ Нет статей для сохранения")
        return
    
    try:
        session = get_session()
        test_article = articles[0]
        
        print(f"💾 Сохраняю статью: {test_article.get('title', 'Без заголовка')}")
        
        # Попробуем сохранить статью
        result = save_news_item(test_article)
        if result:
            print("✅ Статья успешно сохранена в базу данных")
        else:
            print("⚠️  Статья уже существует в базе данных")
            
        session.close()
        
    except Exception as e:
        print(f"❌ Ошибка работы с базой данных: {e}")

def check_publishing_config():
    """Проверка настроек публикации"""
    print("📤 НАСТРОЙКИ ПУБЛИКАЦИИ")
    print("=" * 50)
    
    import os
    
    platforms = {
        "Telegram Bot": os.getenv('TELEGRAM_BOT_TOKEN'),
        "Twitter API": os.getenv('TWITTER_API_KEY'),
        "Instagram": os.getenv('INSTAGRAM_USERNAME'),
        "Threads": os.getenv('THREADS_WEBHOOK_URL')
    }
    
    print("🔧 Настроенные платформы:")
    for platform, config in platforms.items():
        if config and config != 'your_webhook_url_here':
            status = "✅ Настроено"
        else:
            status = "❌ Не настроено"
        print(f"  {platform}: {status}")
    print()

def main():
    """Главная функция тестирования"""
    configure_logging()
    
    print("🤖 NEWS BOT FUNCTIONALITY TEST")
    print("=" * 60)
    print()
    
    # 1. Тестируем источники новостей
    articles = test_news_sources()
    
    # 2. Тестируем AI суммирование
    if articles:
        test_ai_summarization(articles)
    
    # 3. Тестируем базу данных
    if articles:
        test_database_storage(articles)
    
    # 4. Проверяем настройки публикации
    check_publishing_config()
    
    print("🎯 ИТОГИ ТЕСТИРОВАНИЯ:")
    print("- RSS источники: New York Times Technology, Hacker News")
    print("- AI суммирование: OpenAI GPT-4")
    print("- База данных: PostgreSQL")
    print("- Команда бота: /digest (в Telegram)")
    print()
    print("📱 Для тестирования отправьте команду /digest боту в Telegram")

if __name__ == '__main__':
    main()
