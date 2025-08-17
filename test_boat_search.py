#!/usr/bin/env python3
"""
Тестовый скрипт для проверки поиска кнопки BOAT.png
"""

import cv2
import numpy as np
import pyautogui
import time
import os
import tempfile
from screen_capture import ScreenCapture
from button_detector import ButtonDetector
from key_mapper import KeyMapper

class BoatSearchTester:
    def __init__(self):
        """Инициализация тестера поиска BOAT"""
        self.screen_capture = ScreenCapture()
        self.button_detector = ButtonDetector()
        self.key_mapper = KeyMapper()
        
        # Настройка PyAutoGUI
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.05
        
        # Загрузка шаблона BOAT
        self.boat_template = None
        self.load_boat_template()
        
        # Координаты для тестирования (загружаем из конфигурации)
        self.load_test_coordinates()
    
    def load_boat_template(self):
        """Загрузка шаблона BOAT.png"""
        if os.path.exists('BOAT.png'):
            template = cv2.imread('BOAT.png')
            if template is not None:
                self.boat_template = template
                print(f"✅ Загружен шаблон BOAT.png")
            else:
                print(f"❌ Ошибка загрузки шаблона BOAT.png")
        else:
            print(f"⚠️ Файл шаблона не найден: BOAT.png")
    
    def load_test_coordinates(self):
        """Загрузка координат для тестирования"""
        import json
        
        if os.path.exists('automation_config.json'):
            try:
                with open('automation_config.json', 'r', encoding='utf-8') as f:
                    config = json.load(f)
                
                self.button_1_coords = config.get('button_1_coords', {'x': 400, 'y': 300})
                self.button_2_coords = config.get('button_2_coords', {'x': 450, 'y': 350})
                self.button_3_coords = config.get('button_3_coords', {'x': 500, 'y': 400})
                self.scroll_start_coords = config.get('scroll_start_coords', {'x': 400, 'y': 300})
                
                print("✅ Координаты загружены из конфигурации")
            except Exception as e:
                print(f"❌ Ошибка загрузки конфигурации: {e}")
                self.set_default_coordinates()
        else:
            print("⚠️ Конфигурация не найдена, используются координаты по умолчанию")
            self.set_default_coordinates()
    
    def set_default_coordinates(self):
        """Установка координат по умолчанию"""
        self.button_1_coords = {'x': 400, 'y': 300}
        self.button_2_coords = {'x': 450, 'y': 350}
        self.button_3_coords = {'x': 500, 'y': 400}
        self.scroll_start_coords = {'x': 400, 'y': 300}
    
    def find_boat_on_screen(self, threshold=0.7):
        """
        Поиск кнопки BOAT на экране
        
        Returns:
            tuple: (найдена, позиция) или (False, None)
        """
        if self.boat_template is None:
            print("❌ Шаблон BOAT не загружен")
            return False, None
        
        # Захват экрана
        screenshot = self.screen_capture.capture()
        if screenshot is None:
            return False, None
        
        # Создаем временный файл для шаблона
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
            cv2.imwrite(tmp_file.name, self.boat_template)
            temp_path = tmp_file.name
        
        try:
            detected_buttons = self.button_detector.detect_buttons(
                screenshot, 
                {'BOAT': temp_path},
                threshold,
                method='template_matching'
            )
        finally:
            # Удаляем временный файл
            if os.path.exists(temp_path):
                os.unlink(temp_path)
        
        if detected_buttons:
            # Берем первую найденную кнопку
            _, position = detected_buttons[0]
            return True, position
        
        return False, None
    
    def click_boat(self):
        """Нажатие на кнопку BOAT"""
        found, position = self.find_boat_on_screen()
        
        if found:
            x, y = position
            print(f"🎯 Найдена кнопка 'BOAT' в позиции ({x}, {y})")
            
            # Нажатие на кнопку
            success = self.key_mapper.click_mouse(x, y)
            if success:
                print(f"✅ Нажата кнопка 'BOAT'")
                return True
            else:
                print(f"❌ Ошибка при нажатии кнопки 'BOAT'")
                return False
        else:
            print(f"❌ Кнопка 'BOAT' не найдена")
            return False
    
    def test_boat_search_with_scroll(self):
        """Тест поиска BOAT с скроллингом"""
        print("\n🔄 Тест поиска кнопки BOAT с скроллингом")
        print("=" * 50)
        
        # 1. Нажатие на кнопку "1" по координатам
        x, y = self.button_1_coords['x'], self.button_1_coords['y']
        print(f"🎯 Нажатие на кнопку '1' по координатам ({x}, {y})")
        
        success = self.key_mapper.click_mouse(x, y)
        if not success:
            print("❌ Не удалось нажать кнопку '1' по координатам")
            return False
        else:
            print("✅ Нажата кнопка '1' по координатам")
        
        time.sleep(1)  # Пауза для обработки
        
        # 2. Перемещение мыши в позицию для скроллинга
        scroll_x, scroll_y = self.scroll_start_coords['x'], self.scroll_start_coords['y']
        print(f"🎯 Перемещение мыши в позицию для скроллинга ({scroll_x}, {scroll_y})")
        
        # Перемещение мыши в указанную позицию
        pyautogui.moveTo(scroll_x, scroll_y)
        time.sleep(0.5)  # Пауза после перемещения мыши
        
        # 3. Скроллинг вверх до появления кнопки BOAT.png
        print("🔄 Скроллинг вверх для поиска кнопки 'BOAT'...")
        max_scroll_attempts = 20  # Максимальное количество попыток скроллинга
        
        for attempt in range(max_scroll_attempts):
            print(f"   Попытка {attempt + 1}/{max_scroll_attempts}")
            
            # Проверяем наличие кнопки BOAT.png
            found, position = self.find_boat_on_screen(threshold=0.7)
            if found:
                print(f"✅ Кнопка 'BOAT' найдена после {attempt + 1} попыток скроллинга")
                break
            
            # Скроллинг вверх
            pyautogui.scroll(2000)  # Скроллинг вверх
            time.sleep(0.5)  # Пауза между скроллингами
        else:
            print("❌ Кнопка 'BOAT' не найдена после всех попыток скроллинга")
            return False
        
        # 3. Нажатие на кнопку BOAT.png
        if not self.click_boat():
            return False
        
        time.sleep(1)  # Пауза для обработки
        
        # 4. Нажатие на кнопку "2" по координатам
        x, y = self.button_2_coords['x'], self.button_2_coords['y']
        print(f"🎯 Нажатие на кнопку '2' по координатам ({x}, {y})")
        
        success = self.key_mapper.click_mouse(x, y)
        if not success:
            print("❌ Не удалось нажать кнопку '2' по координатам")
            return False
        else:
            print("✅ Нажата кнопка '2' по координатам")
        
        print("✅ Тест поиска BOAT завершен успешно")
        return True
    
    def test_boat_detection_only(self):
        """Тест только обнаружения BOAT без действий"""
        print("\n🔍 Тест обнаружения кнопки BOAT")
        print("=" * 50)
        
        found, position = self.find_boat_on_screen()
        
        if found:
            x, y = position
            print(f"✅ Кнопка 'BOAT' найдена в позиции ({x}, {y})")
            return True
        else:
            print("❌ Кнопка 'BOAT' не найдена на экране")
            return False
    
    def test_scroll_only(self):
        """Тест только скроллинга"""
        print("\n🔄 Тест скроллинга")
        print("=" * 50)
        
        print("Начинаем скроллинг вверх...")
        for attempt in range(10):
            print(f"   Скроллинг {attempt + 1}/10")
            pyautogui.scroll(2000)
            time.sleep(0.5)
        
        print("✅ Скроллинг завершен")
        return True

def main():
    """Основная функция"""
    print("🧪 Тестер поиска кнопки BOAT")
    print("=" * 50)
    
    tester = BoatSearchTester()
    
    if tester.boat_template is None:
        print("❌ Не удалось загрузить шаблон BOAT.png")
        print("Убедитесь, что файл BOAT.png находится в папке проекта")
        return
    
    print("\nВыберите тест:")
    print("1. Полный тест (нажатие кнопки 1 + скроллинг + поиск BOAT + нажатие кнопки 2)")
    print("2. Только обнаружение BOAT")
    print("3. Только скроллинг")
    print("4. Выход")
    
    choice = input("\nВведите номер теста (1-4): ").strip()
    
    if choice == "1":
        print("\n⚠️ ВНИМАНИЕ: Этот тест будет выполнять реальные действия!")
        print("Убедитесь, что игра активна и вы находитесь в нужном меню")
        confirm = input("Продолжить? (y/n): ").strip().lower()
        
        if confirm == 'y':
            tester.test_boat_search_with_scroll()
        else:
            print("Тест отменен")
    
    elif choice == "2":
        tester.test_boat_detection_only()
    
    elif choice == "3":
        tester.test_scroll_only()
    
    elif choice == "4":
        print("Выход из программы")
    
    else:
        print("Неверный выбор")

if __name__ == "__main__":
    main()
