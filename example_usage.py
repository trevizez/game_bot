#!/usr/bin/env python3
"""
Пример использования игрового бота
"""

import time
import json
from screen_capture import ScreenCapture
from button_detector import ButtonDetector
from key_mapper import KeyMapper

def example_basic_usage():
    """Пример базового использования"""
    print("🎮 Пример базового использования бота")
    print("=" * 50)
    
    # Инициализация компонентов
    screen_capture = ScreenCapture()
    button_detector = ButtonDetector()
    key_mapper = KeyMapper()
    
    # Создание простой конфигурации
    config = {
        "button_templates": {
            "red_button": "templates/red_button.png",
            "green_button": "templates/green_button.png"
        },
        "key_mappings": {
            "red_button": "space",
            "green_button": "enter"
        },
        "detection_threshold": 0.8
    }
    
    print("📸 Захват экрана...")
    screenshot = screen_capture.capture()
    
    if screenshot is not None:
        print(f"✅ Захвачен экран размером: {screenshot.shape}")
        
        # Поиск кнопок
        print("🔍 Поиск кнопок...")
        detected_buttons = button_detector.detect_buttons(
            screenshot, 
            config["button_templates"],
            config["detection_threshold"]
        )
        
        print(f"🎯 Найдено кнопок: {len(detected_buttons)}")
        
        # Нажатие клавиш для найденных кнопок
        for button_name, position in detected_buttons:
            if button_name in config["key_mappings"]:
                key = config["key_mappings"][button_name]
                key_mapper.press_key(key)
                print(f"⌨️ Нажата клавиша '{key}' для кнопки '{button_name}'")
    else:
        print("❌ Ошибка при захвате экрана")

def example_advanced_usage():
    """Пример продвинутого использования"""
    print("\n🚀 Пример продвинутого использования бота")
    print("=" * 50)
    
    # Создание профиля для игры
    key_mapper = KeyMapper()
    
    # Профиль для Minecraft
    minecraft_profile = {
        "attack": "left",
        "use": "right",
        "jump": "space",
        "crouch": "shift",
        "inventory": "e",
        "drop": "q"
    }
    
    print("📁 Создание профиля для Minecraft...")
    profile_path = key_mapper.create_game_profile("minecraft", minecraft_profile)
    print(f"✅ Профиль создан: {profile_path}")
    
    # Создание макро-последовательности
    macro_sequence = [
        {"type": "key_press", "key": "w", "duration": 0.1},
        {"type": "delay", "duration": 0.5},
        {"type": "key_press", "key": "space", "duration": 0.1},
        {"type": "delay", "duration": 0.2},
        {"type": "key_press", "key": "left", "duration": 0.05}
    ]
    
    print("⚡ Создание макро 'jump_attack'...")
    key_mapper.add_macro_sequence("jump_attack", macro_sequence)
    
    # Выполнение макро
    print("🎯 Выполнение макро...")
    key_mapper.execute_macro("jump_attack")
    
    # Создание комбинации клавиш
    print("🔗 Создание комбинации клавиш...")
    key_mapper.add_key_combination("sprint_jump", ["shift", "space"])
    key_mapper.press_key_combination("sprint_jump")

def example_calibration():
    """Пример калибровки"""
    print("\n🔧 Пример калибровки")
    print("=" * 50)
    
    from calibration_tool import CalibrationTool
    
    tool = CalibrationTool()
    
    # Загрузка существующей калибровки
    if tool.load_existing_calibration():
        print("✅ Существующая калибровка загружена")
        
        # Показать загруженные шаблоны
        for button_name, data in tool.calibration_data.items():
            print(f"   - {button_name} -> {data['key']}")
    else:
        print("ℹ️ Существующая калибровка не найдена")
    
    # Создание тестовых шаблонов
    print("\n📸 Создание тестовых шаблонов...")
    
    # Симуляция создания шаблона (в реальном использовании нужно выделить область)
    test_templates = {
        "test_button_1": {"key": "space", "region": {"left": 100, "top": 100, "width": 50, "height": 50}},
        "test_button_2": {"key": "enter", "region": {"left": 200, "top": 100, "width": 50, "height": 50}}
    }
    
    for button_name, data in test_templates.items():
        tool.calibration_data[button_name] = {
            'template_path': f"templates/{button_name}.png",
            'key': data['key'],
            'region': data['region']
        }
    
    print(f"✅ Создано {len(test_templates)} тестовых шаблонов")
    
    # Сохранение калибровки
    tool.save_calibration()

def example_performance_test():
    """Тест производительности"""
    print("\n⚡ Тест производительности")
    print("=" * 50)
    
    screen_capture = ScreenCapture()
    button_detector = ButtonDetector()
    
    # Тест скорости захвата экрана
    print("📸 Тест скорости захвата экрана...")
    start_time = time.time()
    
    for i in range(10):
        screenshot = screen_capture.capture()
        if screenshot is not None:
            print(f"   Кадр {i+1}: {screenshot.shape}")
    
    end_time = time.time()
    fps = 10 / (end_time - start_time)
    print(f"✅ Средняя скорость: {fps:.1f} FPS")
    
    # Тест различных методов распознавания
    if screenshot is not None:
        print("\n🔍 Тест методов распознавания...")
        
        methods = ['template_matching', 'feature_matching', 'color_detection', 'contour_detection']
        
        for method in methods:
            start_time = time.time()
            
            detected_buttons = button_detector.detect_buttons(
                screenshot, 
                {},  # Пустые шаблоны для теста
                threshold=0.8,
                method=method
            )
            
            end_time = time.time()
            processing_time = (end_time - start_time) * 1000  # в миллисекундах
            
            print(f"   {method}: {processing_time:.1f} мс, найдено {len(detected_buttons)} кнопок")

def main():
    """Основная функция с примерами"""
    print("🎮 Примеры использования игрового бота")
    print("=" * 60)
    
    try:
        # Базовое использование
        example_basic_usage()
        
        # Продвинутое использование
        example_advanced_usage()
        
        # Калибровка
        example_calibration()
        
        # Тест производительности
        example_performance_test()
        
        print("\n✅ Все примеры выполнены успешно!")
        print("\n💡 Для запуска реального бота используйте:")
        print("   python run_bot.py")
        print("\n💡 Для калибровки используйте:")
        print("   python run_calibration.py")
        
    except Exception as e:
        print(f"❌ Ошибка при выполнении примеров: {e}")
        print("Убедитесь, что все зависимости установлены:")
        print("pip install -r requirements.txt")

if __name__ == "__main__":
    main() 