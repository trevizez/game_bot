#!/usr/bin/env python3
"""
Тестирование системы игрового бота
"""

import sys
import os
import time
import traceback

def test_imports():
    """Тест импорта модулей"""
    print("🔍 Тестирование импорта модулей...")
    
    try:
        import cv2
        print(f"✅ OpenCV: {cv2.__version__}")
    except ImportError as e:
        print(f"❌ OpenCV: {e}")
        return False
    
    try:
        import numpy as np
        print(f"✅ NumPy: {np.__version__}")
    except ImportError as e:
        print(f"❌ NumPy: {e}")
        return False
    
    try:
        import pyautogui
        print("✅ PyAutoGUI")
    except ImportError as e:
        print(f"❌ PyAutoGUI: {e}")
        return False
    
    try:
        import keyboard
        print("✅ Keyboard")
    except ImportError as e:
        print(f"❌ Keyboard: {e}")
        return False
    
    try:
        import mss
        print("✅ MSS")
    except ImportError as e:
        print(f"❌ MSS: {e}")
        return False
    
    try:
        from PIL import Image
        print("✅ Pillow")
    except ImportError as e:
        print(f"❌ Pillow: {e}")
        return False
    
    try:
        from skimage.metrics import structural_similarity
        print("✅ Scikit-image")
    except ImportError as e:
        print(f"❌ Scikit-image: {e}")
        return False
    
    return True

def test_screen_capture():
    """Тест захвата экрана"""
    print("\n📸 Тестирование захвата экрана...")
    
    try:
        from screen_capture import ScreenCapture
        
        screen_capture = ScreenCapture()
        
        # Тест захвата всего экрана
        screenshot = screen_capture.capture()
        if screenshot is not None:
            print(f"✅ Захват экрана: {screenshot.shape}")
        else:
            print("❌ Ошибка захвата экрана")
            return False
        
        # Тест получения размера экрана
        screen_size = screen_capture.get_screen_size()
        print(f"✅ Размер экрана: {screen_size}")
        
        # Тест захвата области
        region = {'left': 0, 'top': 0, 'width': 100, 'height': 100}
        region_screenshot = screen_capture.capture(region)
        if region_screenshot is not None:
            print(f"✅ Захват области: {region_screenshot.shape}")
        else:
            print("❌ Ошибка захвата области")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка тестирования захвата экрана: {e}")
        return False

def test_button_detector():
    """Тест детектора кнопок"""
    print("\n🔍 Тестирование детектора кнопок...")
    
    try:
        from button_detector import ButtonDetector
        
        detector = ButtonDetector()
        
        # Проверка доступных методов
        methods = list(detector.detection_methods.keys())
        print(f"✅ Доступные методы: {', '.join(methods)}")
        
        # Тест создания шаблона
        import numpy as np
        test_image = np.zeros((50, 50, 3), dtype=np.uint8)
        test_image[10:40, 10:40] = [255, 0, 0]  # Красный квадрат
        
        success = detector.create_template_from_region(
            test_image, 
            (10, 10, 30, 30), 
            "test_template"
        )
        
        if success:
            print("✅ Создание шаблона")
        else:
            print("❌ Ошибка создания шаблона")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка тестирования детектора кнопок: {e}")
        return False

def test_key_mapper():
    """Тест эмуляции клавиш"""
    print("\n⌨️ Тестирование эмуляции клавиш...")
    
    try:
        from key_mapper import KeyMapper
        
        key_mapper = KeyMapper()
        
        # Тест получения позиции мыши
        mouse_pos = key_mapper.get_mouse_position()
        print(f"✅ Позиция мыши: {mouse_pos}")
        
        # Тест получения размера экрана
        screen_size = key_mapper.get_screen_size()
        print(f"✅ Размер экрана: {screen_size}")
        
        # Тест добавления комбинации клавиш
        key_mapper.add_key_combination("test_combo", ["ctrl", "c"])
        print("✅ Добавление комбинации клавиш")
        
        # Тест создания профиля
        test_profile = {"test_key": "space"}
        profile_path = key_mapper.create_game_profile("test_game", test_profile)
        print(f"✅ Создание профиля: {profile_path}")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка тестирования эмуляции клавиш: {e}")
        return False

def test_performance():
    """Тест производительности"""
    print("\n⚡ Тестирование производительности...")
    
    try:
        from screen_capture import ScreenCapture
        
        screen_capture = ScreenCapture()
        
        # Тест скорости захвата
        start_time = time.time()
        for i in range(5):
            screenshot = screen_capture.capture()
            if screenshot is None:
                print("❌ Ошибка захвата экрана")
                return False
        
        end_time = time.time()
        fps = 5 / (end_time - start_time)
        print(f"✅ Скорость захвата: {fps:.1f} FPS")
        
        if fps < 5:
            print("⚠️ Низкая производительность захвата экрана")
        else:
            print("✅ Производительность в норме")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка тестирования производительности: {e}")
        return False

def test_file_structure():
    """Тест структуры файлов"""
    print("\n📁 Тестирование структуры файлов...")
    
    required_files = [
        "main.py",
        "screen_capture.py", 
        "button_detector.py",
        "key_mapper.py",
        "calibration_tool.py",
        "requirements.txt",
        "README.md"
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file}")
            missing_files.append(file)
    
    if missing_files:
        print(f"\n⚠️ Отсутствуют файлы: {', '.join(missing_files)}")
        return False
    
    return True

def main():
    """Основная функция тестирования"""
    print("🧪 Тестирование системы игрового бота")
    print("=" * 50)
    
    tests = [
        ("Импорт модулей", test_imports),
        ("Структура файлов", test_file_structure),
        ("Захват экрана", test_screen_capture),
        ("Детектор кнопок", test_button_detector),
        ("Эмуляция клавиш", test_key_mapper),
        ("Производительность", test_performance)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                print(f"❌ Тест '{test_name}' не пройден")
        except Exception as e:
            print(f"❌ Ошибка в тесте '{test_name}': {e}")
            traceback.print_exc()
    
    print("\n" + "=" * 50)
    print(f"📊 Результаты тестирования: {passed}/{total} тестов пройдено")
    
    if passed == total:
        print("✅ Все тесты пройдены! Система готова к работе.")
        print("\n💡 Для запуска используйте:")
        print("   python run_calibration.py  # для калибровки")
        print("   python run_bot.py          # для запуска бота")
    else:
        print("❌ Некоторые тесты не пройдены. Проверьте установку.")
        print("\n💡 Попробуйте переустановить зависимости:")
        print("   pip install -r requirements.txt")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1) 