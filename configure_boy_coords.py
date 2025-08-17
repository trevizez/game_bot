#!/usr/bin/env python3
"""
Скрипт для настройки координат кнопки Boy.png
"""

import pyautogui
import json
import os

def configure_boy_coordinates():
    """Настройка координат для кнопки Boy.png"""
    print("🔧 Настройка координат для кнопки Boy.png")
    print("=" * 50)
    print("Инструкция:")
    print("1. Запустите игру и откройте меню, где появляется кнопка Boy.png")
    print("2. Переместите мышь на кнопку Boy.png")
    print("3. Нажмите Enter для сохранения координат")
    print("=" * 50)
    
    input("Нажмите Enter, когда будете готовы...")
    
    # Получение текущих координат мыши
    x, y = pyautogui.position()
    
    print(f"🎯 Координаты кнопки Boy.png: ({x}, {y})")
    
    # Загрузка существующей конфигурации
    config = {}
    if os.path.exists('automation_config.json'):
        try:
            with open('automation_config.json', 'r', encoding='utf-8') as f:
                config = json.load(f)
        except Exception as e:
            print(f"⚠️ Ошибка загрузки конфигурации: {e}")
    
    # Обновление координат
    config['boy_button_coords'] = {'x': x, 'y': y}
    
    # Сохранение конфигурации
    try:
        with open('automation_config.json', 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        print("✅ Координаты сохранены в automation_config.json")
    except Exception as e:
        print(f"❌ Ошибка сохранения конфигурации: {e}")

if __name__ == "__main__":
    configure_boy_coordinates()
