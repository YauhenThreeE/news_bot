#!/bin/bash

# 🛑 News Bot Stop Script
# Скрипт для безопасной остановки новостного бота

echo "🛑 Останавливаю News Bot..."

# Поиск и остановка всех процессов бота
BOT_PIDS=$(pgrep -f "python.*main.py" 2>/dev/null || true)

if [ -n "$BOT_PIDS" ]; then
    echo "📍 Найдены запущенные процессы бота: $BOT_PIDS"
    
    # Сначала пытаемся мягко остановить (SIGTERM)
    echo "🔄 Отправляю сигнал SIGTERM..."
    kill $BOT_PIDS 2>/dev/null || true
    
    # Ждем 5 секунд
    sleep 5
    
    # Проверяем, остались ли процессы
    REMAINING_PIDS=$(pgrep -f "python.*main.py" 2>/dev/null || true)
    
    if [ -n "$REMAINING_PIDS" ]; then
        echo "⚠️  Процессы не остановились, принудительно завершаю..."
        kill -9 $REMAINING_PIDS 2>/dev/null || true
        sleep 2
    fi
    
    # Финальная проверка
    FINAL_CHECK=$(pgrep -f "python.*main.py" 2>/dev/null || true)
    
    if [ -z "$FINAL_CHECK" ]; then
        echo "✅ News Bot успешно остановлен"
    else
        echo "❌ Не удалось остановить все процессы"
        echo "Запущенные процессы: $FINAL_CHECK"
    fi
else
    echo "ℹ️  News Bot не запущен"
fi

# Также остановим любые связанные процессы
pkill -f "python.*test_run" 2>/dev/null || true

echo "🎯 Готово!"
