#!/usr/bin/env python3
"""
📊 NEWS BOT STATUS CHECK
Проверка статуса и конфигурации новостного бота
"""

import os
import sys
from pathlib import Path

def print_header():
    print("🤖 NEWS BOT - STATUS CHECK")
    print("=" * 40)
    print()

def check_structure():
    """Проверка структуры проекта"""
    print("📁 Структура проекта:")
    
    required_dirs = ['bot', 'config', 'storage', 'scraping', 'processing', 'publishing', 'tests']
    required_files = ['main.py', 'test_run.py', 'requirements.txt', '.env', 'README.md']
    
    for directory in required_dirs:
        if os.path.exists(directory):
            print(f"  ✅ {directory}/")
        else:
            print(f"  ❌ {directory}/")
    
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file}")
    print()

def check_python_env():
    """Проверка Python окружения"""
    print("🐍 Python окружение:")
    print(f"  Python версия: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    
    venv_path = Path('.venv')
    if venv_path.exists():
        print("  ✅ Виртуальное окружение: .venv/")
        
        # Проверка активации
        if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
            print("  ✅ Виртуальное окружение активировано")
        else:
            print("  ⚠️  Виртуальное окружение не активировано")
    else:
        print("  ❌ Виртуальное окружение не найдено")
    print()

def check_env_vars():
    """Проверка переменных окружения"""
    print("🔐 Переменные окружения:")
    
    # Загружаем .env если есть
    if os.path.exists('.env'):
        from dotenv import load_dotenv
        load_dotenv()
        print("  ✅ .env файл загружен")
    else:
        print("  ❌ .env файл не найден")
        return
    
    required_vars = [
        'TELEGRAM_BOT_TOKEN',
        'OPENAI_API_KEY',
        'DATABASE_URL'
    ]
    
    for var in required_vars:
        value = os.getenv(var)
        if value:
            if var == 'DATABASE_URL':
                if 'postgresql://' in value:
                    print(f"  ✅ {var}: PostgreSQL")
                elif 'sqlite://' in value:
                    print(f"  ✅ {var}: SQLite")
                else:
                    print(f"  ⚠️  {var}: Unknown DB")
            else:
                print(f"  ✅ {var}: ***")
        else:
            print(f"  ❌ {var}: не установлена")
    print()

def check_database():
    """Проверка базы данных"""
    print("🗄️  База данных:")
    
    try:
        from storage.db_utils import init_db
        init_db()
        print("  ✅ Подключение к базе данных успешно")
        
        # Проверяем тип БД из DATABASE_URL
        db_url = os.getenv('DATABASE_URL', '')
        if 'postgresql://' in db_url:
            print("  ✅ Используется PostgreSQL")
        elif 'sqlite://' in db_url:
            print("  ✅ Используется SQLite")
            
    except Exception as e:
        print(f"  ❌ Ошибка подключения к БД: {e}")
    print()

def check_dependencies():
    """Проверка зависимостей"""
    print("📦 Зависимости:")
    
    required_packages = [
        'aiogram',
        'openai', 
        'sqlalchemy',
        'psycopg2',
        'python-dotenv',
        'feedparser',
        'apscheduler'
    ]
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package}")
    print()

def main():
    print_header()
    check_structure()
    check_python_env()
    check_env_vars()
    check_database()
    check_dependencies()
    
    print("🎯 ИТОГИ:")
    print("  Если все компоненты отмечены ✅, проект готов к запуску!")
    print("  Для запуска используйте: ./start.sh или python main.py")
    print()

if __name__ == '__main__':
    main()
