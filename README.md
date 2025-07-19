# 🤖 News Bot - Новостной Агрегатор

Автоматизированный бот для сбора, обработки и публикации новостей из различных источников.

## 🚀 Возможности

- **Парсинг RSS** - автоматический сбор новостей из RSS лент
- **Scraping Telegram** - сбор новостей из Telegram каналов  
- **AI Summarization** - суммирование статей с помощью OpenAI GPT-4
- **Мультиплатформенная публикация** - размещение в Telegram, Twitter, Instagram, Threads
- **Планировщик задач** - автоматическое выполнение по расписанию
## 📁 Структура проекта

```
NEWS_BOT/
├── main.py                 # Точка входа в приложение
├── test_run.py            # Скрипт для тестирования компонентов
├── requirements.txt       # Python зависимости
├── .env                   # Переменные окружения
├── .venv/                 # Виртуальное окружение Python
│
├── config/                # Конфигурация
│   ├── config.py         # Основные настройки
│   ├── logging_config.py # Настройки логирования
│   └── config.yaml       # YAML конфигурация
│
├── bot/                   # Telegram бот
│   ├── commands.py       # Команды бота
│   └── scheduler.py      # Планировщик задач
│
├── scraping/             # Модули для сбора данных
│   ├── rss_parser.py     # RSS парсер
│   ├── telegram_scraper.py # Telegram скрапер
│   └── web_scraper.py    # Веб скрапер
│
├── processing/           # Обработка контента
│   ├── summarizer.py     # AI суммирование
│   ├── topic_classifier.py # Классификация тем
│   └── post_generator.py # Генерация постов
│
├── publishing/           # Публикация контента
│   ├── telegram_publisher.py # Telegram публикация
│   ├── twitter_publisher.py  # Twitter публикация
│   ├── instagram_publisher.py # Instagram публикация
│   └── threads_publisher.py   # Threads публикация
│
├── storage/             # Работа с базой данных
│   ├── models.py        # Модели данных
│   └── db_utils.py      # Утилиты БД
│
└── tests/               # Тесты
    ├── test_scraping.py
    ├── test_ai.py
    └── test_publishing.py
```

## ⚙️ Настройка и запуск

### 1. Клонирование и установка зависимостей

```bash
cd NEWS_BOT
source .venv/bin/activate  # Активация виртуального окружения
pip install -r requirements.txt
```

### 2.1 Настройка PostgreSQL (рекомендуется для продакшена)

```bash
# Установка PostgreSQL (если не установлен)
brew install postgresql

# Автоматическая настройка базы данных
./setup_postgres.sh

# Или ручная настройка:
brew services start postgresql@14
psql postgres -U postgres -c "CREATE USER newsbot_user WITH PASSWORD 'newsbot123';"
psql postgres -U postgres -c "CREATE DATABASE newsbot OWNER newsbot_user;"
psql postgres -U postgres -c "GRANT ALL PRIVILEGES ON DATABASE newsbot TO newsbot_user;"
```

После настройки PostgreSQL в `.env` должно быть:
```
DATABASE_URL=postgresql://newsbot_user:newsbot123@localhost:5432/newsbot
```

### 2.2 Настройка переменных окружения

Отредактируйте файл `.env`:

```bash
# Telegram Bot
TELEGRAM_API_ID=your_api_id
TELEGRAM_API_HASH=your_api_hash
TELEGRAM_BOT_TOKEN=your_bot_token

# OpenAI
OPENAI_API_KEY=your_openai_api_key

# Database
DATABASE_URL=postgresql://newsbot_user:newsbot123@localhost:5432/newsbot
# Или для SQLite: DATABASE_URL=sqlite:///news.db

# Social Media (опционально)
TWITTER_API_KEY=your_twitter_api_key
INSTAGRAM_USERNAME=your_instagram_username
THREADS_WEBHOOK_URL=your_webhook_url
```

### 3. Тестирование компонентов

```bash
python test_run.py
```

Если все тесты прошли успешно, вы увидите:
```
🎯 NEWS BOT IS READY!
To start the bot, run: python main.py
```

### 4. Запуск бота

```bash
# Быстрый запуск (рекомендуется)
./start.sh

# Или ручной запуск
python main.py
```

### 5. Управление ботом

```bash
# Остановка бота
./stop.sh

# Проверка статуса
python status_check.py

# Только тестирование
python test_run.py
```

⚠️ **Важно**: Убедитесь, что одновременно запущен только один экземпляр бота, иначе возникнет конфликт в Telegram API.

## 📋 Команды бота

- `/digest` - запустить процесс сбора и обработки новостей

## �️ Технологии

- **Python 3.13+**
- **aiogram** - Telegram Bot API
- **PostgreSQL** или **SQLite** - база данных
- **psycopg2-binary** - PostgreSQL adapter
- **OpenAI API** - AI суммирование
- **APScheduler** - планировщик задач
- **feedparser** - RSS парсинг
- **aiohttp** - асинхронные HTTP запросы

## 🔧 Разработка

### Структура импортов
Все импорты настроены как абсолютные от корня проекта:
```python
from config.config import TELEGRAM_BOT_TOKEN
from storage.db_utils import init_db
from processing.summarizer import summarize_article
```

### Добавление новых источников
1. Добавьте новый парсер в `scraping/`
2. Обновите `bot/commands.py` для использования нового источника
3. Добавьте тесты в `tests/`

### Добавление новых платформ публикации
1. Создайте новый publisher в `publishing/`
2. Добавьте соответствующие переменные в `.env`
3. Обновите логику публикации в `bot/commands.py`

## � Логи

Логи сохраняются в `logs/bot.log` и выводятся в консоль.

## 🚨 Требования

- Python 3.13+
- Активированное виртуальное окружение
- Действующие API ключи для сервисов
- PostgreSQL (рекомендуется) или SQLite для разработки

---

**Готово к использованию!** 🎉

This project is designed to be a comprehensive solution for news aggregation and distribution, leveraging the latest in AI and cloud technologies to deliver timely and relevant news content across multiple platforms.

## 📤 Развёртывание на GitHub

### Клонирование проекта с GitHub
```bash
git clone https://github.com/YOUR_USERNAME/REPOSITORY_NAME.git
cd REPOSITORY_NAME
```

### Настройка после клонирования
1. Создайте виртуальное окружение:
```bash
python3 -m venv .venv
source .venv/bin/activate  # macOS/Linux
# или .venv\Scripts\activate  # Windows
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Скопируйте и настройте переменные окружения:
```bash
cp .env.example .env
# Отредактируйте .env файл, добавив ваши API ключи
```

4. Настройте PostgreSQL (опционально):
```bash
./setup_postgres.sh
```

5. Протестируйте проект:
```bash
python test_run.py
```

6. Запустите бота:
```bash
./start.sh
```