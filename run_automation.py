#!/usr/bin/env python3
"""
Скрипт для запуска автоматизации игровых действий
"""

import sys
import os

# Добавляем текущую директорию в путь для импорта
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from game_automation import GameAutomation
    
    print("🎮 Запуск автоматизации игровых действий")
    print("=" * 60)
    
    # Проверка наличия шаблонов
    required_files = ['Button.png', 'Plu.png', 'Tank.png', 'Back.png', '4.png']
    missing_files = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Отсутствуют файлы шаблонов:")
        for file in missing_files:
            print(f"   - {file}")
        print("\n💡 Поместите все файлы шаблонов в папку с проектом")
        sys.exit(1)
    
    # Создание и запуск автоматизации
    automation = GameAutomation()
    
    # Загрузка конфигурации
    if not automation.load_config():
        print("⚠️ Конфигурация не найдена. Запуск настройки...")
        automation.configure_regions()
    
    # Запуск автоматизации
    automation.run_automation()
    
except ImportError as e:
    print(f"❌ Ошибка импорта: {e}")
    print("Убедитесь, что все зависимости установлены:")
    print("pip install -r requirements.txt")
    sys.exit(1)
    
except Exception as e:
    print(f"❌ Ошибка запуска: {e}")
    sys.exit(1) 