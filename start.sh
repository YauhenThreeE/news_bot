#!/bin/bash

# 🚀 News Bot Launcher Script
# Скрипт для запуска новостного бота

echo "🤖 News Bot Launcher"
echo "===================="

# Остановка предыдущих экземпляров
echo "🛑 Останавливаю предыдущие экземпляры бота..."
pkill -f "python.*main.py" 2>/dev/null || true
pkill -f "python.*bot" 2>/dev/null || true
sleep 2

# Проверка виртуального окружения
if [ ! -d ".venv" ]; then
    echo "❌ Виртуальное окружение .venv не найдено!"
    echo "Создайте его командой: python -m venv .venv"
    exit 1
fi

# Активация виртуального окружения
echo "🔧 Активирую виртуальное окружение..."
source .venv/bin/activate

# Проверка .env файла
if [ ! -f ".env" ]; then
    echo "❌ Файл .env не найден!"
    echo "Создайте его по образцу из README.md"
    exit 1
fi

# Установка зависимостей
echo "📦 Проверяю зависимости..."
pip install -r requirements.txt > /dev/null 2>&1

# Запуск тестов
echo "🧪 Запускаю тесты компонентов..."
python test_run.py

# Проверка результата тестов
if [ $? -eq 0 ]; then
    echo ""
    echo "🚀 Запускаю News Bot..."
    echo "Нажмите Ctrl+C для остановки"
    echo ""
    python main.py
else
    echo "❌ Тесты не прошли! Проверьте конфигурацию."
    exit 1
fi
