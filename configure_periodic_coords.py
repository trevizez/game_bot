#!/usr/bin/env python3
"""
Скрипт для настройки координат периодических действий
"""

import pyautogui
import json
import os

def configure_periodic_coordinates():
    """Настройка координат для периодических действий"""
    print("🔧 Настройка координат для периодических действий")
    print("=" * 50)
    print("Инструкция:")
    print("1. Запустите игру и откройте меню, где находятся кнопки 1, 2, 3")
    print("2. Следуйте инструкциям для каждой кнопки")
    print("3. Нажимайте Enter после каждого действия")
    print("=" * 50)
    
    input("Нажмите Enter, когда будете готовы...")
    
    # Загрузка существующей конфигурации
    config = {}
    if os.path.exists('automation_config.json'):
        try:
            with open('automation_config.json', 'r', encoding='utf-8') as f:
                config = json.load(f)
        except Exception as e:
            print(f"⚠️ Ошибка загрузки конфигурации: {e}")
    
    # Настройка координат кнопки "1"
    print("\n1. Настройка координат кнопки '1':")
    print("Переместите мышь на кнопку '1' и нажмите Enter...")
    input()
    button1_x, button1_y = pyautogui.position()
    print(f"🎯 Координаты кнопки '1': ({button1_x}, {button1_y})")
    
    # Настройка координат кнопки "2"
    print("\n2. Настройка координат кнопки '2':")
    print("Переместите мышь на кнопку '2' и нажмите Enter...")
    input()
    button2_x, button2_y = pyautogui.position()
    print(f"🎯 Координаты кнопки '2': ({button2_x}, {button2_y})")
    
    # Настройка координат кнопки "3"
    print("\n3. Настройка координат кнопки '3':")
    print("Переместите мышь на кнопку '3' и нажмите Enter...")
    input()
    button3_x, button3_y = pyautogui.position()
    print(f"🎯 Координаты кнопки '3': ({button3_x}, {button3_y})")
    
    # Настройка координат для начала скроллинга
    print("\n4. Настройка координат для начала скроллинга:")
    print("Переместите мышь в область, где должен начаться скроллинг, и нажмите Enter...")
    input()
    scroll_x, scroll_y = pyautogui.position()
    print(f"🎯 Координаты для начала скроллинга: ({scroll_x}, {scroll_y})")
    
    # Обновление конфигурации
    config['button_1_coords'] = {'x': button1_x, 'y': button1_y}
    config['button_2_coords'] = {'x': button2_x, 'y': button2_y}
    config['button_3_coords'] = {'x': button3_x, 'y': button3_y}
    config['scroll_start_coords'] = {'x': scroll_x, 'y': scroll_y}
    
    # Сохранение конфигурации
    try:
        with open('automation_config.json', 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        print("\n✅ Координаты периодических действий сохранены в automation_config.json")
    except Exception as e:
        print(f"\n❌ Ошибка сохранения конфигурации: {e}")

if __name__ == "__main__":
    configure_periodic_coordinates()
