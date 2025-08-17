#!/usr/bin/env python3
"""
Скрипт для запуска игрового бота
"""

import sys
import os

# Добавляем текущую директорию в путь для импорта
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from main import GameBot
    
    print("🎮 Запуск игрового бота с компьютерным зрением")
    print("=" * 60)
    
    # Проверка наличия конфигурации
    if not os.path.exists("config.json"):
        print("⚠️ Файл конфигурации не найден!")
        print("Сначала запустите калибровку:")
        print("python run_calibration.py")
        print()
        choice = input("Запустить калибровку сейчас? (y/n): ").lower()
        if choice == 'y':
            from calibration_tool import CalibrationTool
            tool = CalibrationTool()
            tool.start_calibration()
        else:
            print("Создание конфигурации по умолчанию...")
    
    # Создание и запуск бота
    bot = GameBot()
    bot.start()
    
except ImportError as e:
    print(f"❌ Ошибка импорта: {e}")
    print("Убедитесь, что все зависимости установлены:")
    print("pip install -r requirements.txt")
    sys.exit(1)
    
except Exception as e:
    print(f"❌ Ошибка запуска: {e}")
    sys.exit(1) 