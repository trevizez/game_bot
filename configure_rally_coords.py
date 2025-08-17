#!/usr/bin/env python3
"""
Скрипт для настройки координат рейдов
"""

import pyautogui
import json
import os

def configure_rally_coordinates():
    """Настройка координат для рейдов"""
    print("🔧 Настройка координат для рейдов")
    print("=" * 50)
    print("Инструкция:")
    print("1. Запустите игру и откройте меню рейдов")
    print("2. Следуйте инструкциям для каждой кнопки")
    print("3. Нажимайте Enter после каждого действия")
    print("=" * 50)
    
    input("Нажмите Enter, когда будете готовы...")
    
    # Загрузка существующей конфигурации
    config = {}
    if os.path.exists('rally_config.json'):
        try:
            with open('rally_config.json', 'r', encoding='utf-8') as f:
                config = json.load(f)
        except Exception as e:
            print(f"⚠️ Ошибка загрузки конфигурации: {e}")
    
    # Настройка координат кнопки "Поиск"
    print("\n1. Настройка координат кнопки 'Поиск':")
    print("Переместите мышь на кнопку 'Поиск' и нажмите Enter...")
    input()
    search_x, search_y = pyautogui.position()
    print(f"🎯 Координаты кнопки 'Поиск': ({search_x}, {search_y})")

    # Настройка координат дл кнопки Поиск2
    print("\n1. Настройка координат кнопки 'Поиск2':")
    print("Переместите мышь на кнопку 'Поиск2' и нажмите Enter...")
    input()
    search2_x, search2_y = pyautogui.position()
    print(f"🎯 Координаты кнопки 'Поиск2': ({search_x}, {search_y})")

    # Настройка координат кнопки "Вступление"
    print("\n2. Настройка координат кнопки 'Вступление':")
    print("Переместите мышь на кнопку 'Вступление' и нажмите Enter...")
    input()
    join_x, join_y = pyautogui.position()
    print(f"🎯 Координаты кнопки 'Вступление': ({join_x}, {join_y})")
    
    # Настройка координат кнопки "Boy.png"
    print("\n3. Настройка координат кнопки 'Boy.png':")
    print("Переместите мышь на кнопку 'Boy.png' и нажмите Enter...")
    input()
    boy_x, boy_y = pyautogui.position()
    print(f"🎯 Координаты кнопки 'Boy.png': ({boy_x}, {boy_y})")
    
    # Настройка области для кнопки "4.png"
    print("\n4. Настройка области для кнопки '4.png':")
    print("Переместите мышь в левый верхний угол области и нажмите Enter...")
    input()
    start_x, start_y = pyautogui.position()
    
    print("Теперь переместите мышь в правый нижний угол области и нажмите Enter...")
    input()
    end_x, end_y = pyautogui.position()

    # Настройка области для кнопки "ARA.png"
    print("\n4. Настройка области для кнопки 'ARA.png':")
    print("Переместите мышь в левый верхний угол области и нажмите Enter...")
    input()
    sara_x, sara_y = pyautogui.position()

    print("Теперь переместите мышь в правый нижний угол области и нажмите Enter...")
    input()
    s_end_x, s_end_y = pyautogui.position()

    stop_region = {
        'left': min(start_x, end_x),
        'top': min(start_y, end_y),
        'width': abs(end_x - start_x),
        'height': abs(end_y - start_y)
    }
    sara_region = {
        'left': min(sara_x, s_end_x),
        'top': min(sara_y, s_end_y),
        'width': abs(s_end_x - sara_x),
        'height': abs(s_end_y - sara_y)
    }
    
    print(f"🎯 Область для кнопки '4.png': {stop_region}")
    print(f"🎯 Область для кнопки 'ARA.png': {sara_region}")
    
    # Обновление конфигурации
    config['search_button_coords'] = {'x': search_x, 'y': search_y}
    config['join_button_coords'] = {'x': join_x, 'y': join_y}
    config['boy_button_coords'] = {'x': boy_x, 'y': boy_y}
    config['stop_condition_region'] = stop_region
    config['search2_button_coords'] = {'x': search2_x, 'y': search2_y}
    config['sara_condition_region'] = sara_region
    
    # Сохранение конфигурации
    try:
        with open('rally_config.json', 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        print("\n✅ Координаты рейдов сохранены в rally_config.json")
    except Exception as e:
        print(f"\n❌ Ошибка сохранения конфигурации: {e}")


if __name__ == "__main__":
    configure_rally_coordinates()
