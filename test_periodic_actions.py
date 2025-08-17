#!/usr/bin/env python3
"""
Тестовая версия автоматизации с уменьшенным интервалом для тестирования периодических действий
"""

import cv2
import numpy as np
import pyautogui
import keyboard
import time
import os
import tempfile
from screen_capture import ScreenCapture
from button_detector import ButtonDetector
from key_mapper import KeyMapper

class TestGameAutomation:
    def __init__(self):
        """Инициализация тестовой автоматизации"""
        self.screen_capture = ScreenCapture()
        self.button_detector = ButtonDetector()
        self.key_mapper = KeyMapper()
        self.running = False
        
        # Настройка PyAutoGUI
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.05
        
        # Загрузка шаблонов кнопок
        self.templates = {}
        self.load_templates()
        
        # Координаты для поиска кнопки "4.png" (условие остановки)
        self.stop_condition_region = {
            'left': 100,   # Замените на ваши координаты
            'top': 100,    # Замените на ваши координаты
            'width': 150,  # Замените на ваши размеры
            'height': 80   # Замените на ваши размеры
        }
        
        # Координаты для кнопок (загружаем из конфигурации)
        self.load_config()
        
        # ТЕСТОВЫЕ НАСТРОЙКИ ВРЕМЕНИ (уменьшенные для тестирования)
        self.periodic_action_interval = 30  # 30 секунд вместо 6 часов
        self.last_periodic_action_time = 0
    
    def load_templates(self):
        """Загрузка шаблонов кнопок"""
        template_files = {
            'Кнопка': 'Button.png',
            'Плюсик': 'Plu.png',
            'Танк': 'Tank.png',
            'Мальчик': 'Boy.png',
            'Вернуть': 'Back.png',
            'Вернуть2': 'Back2.png',
            'Стоп': '4.png',
            'Стягивание': 'TYAG.png',
            'Применить': 'Primenit.png',
            'X': 'X.png',
            'BOAT': 'BOAT.png'
        }
        
        for name, filename in template_files.items():
            template_path = filename
            if os.path.exists(template_path):
                template = cv2.imread(template_path)
                if template is not None:
                    self.templates[name] = template
                    print(f"✅ Загружен шаблон: {name} ({filename})")
                else:
                    print(f"❌ Ошибка загрузки шаблона: {filename}")
            else:
                print(f"⚠️ Файл шаблона не найден: {filename}")
    
    def load_config(self):
        """Загрузка конфигурации"""
        import json
        
        if os.path.exists('automation_config.json'):
            try:
                with open('automation_config.json', 'r', encoding='utf-8') as f:
                    config = json.load(f)
                
                self.plus_button_region = config.get('plus_button_region', {
                    'left': 400, 'top': 300, 'width': 200, 'height': 100
                })
                self.stop_condition_region = config.get('stop_condition_region', self.stop_condition_region)
                self.boy_button_coords = config.get('boy_button_coords', {'x': 500, 'y': 400})
                self.button_1_coords = config.get('button_1_coords', {'x': 400, 'y': 300})
                self.button_2_coords = config.get('button_2_coords', {'x': 450, 'y': 350})
                self.button_3_coords = config.get('button_3_coords', {'x': 500, 'y': 400})
                self.scroll_start_coords = config.get('scroll_start_coords', {'x': 400, 'y': 300})
                
                print("✅ Конфигурация загружена")
            except Exception as e:
                print(f"❌ Ошибка загрузки конфигурации: {e}")
                self.set_default_config()
        else:
            print("⚠️ Конфигурация не найдена, используются значения по умолчанию")
            self.set_default_config()
    
    def set_default_config(self):
        """Установка конфигурации по умолчанию"""
        self.plus_button_region = {'left': 400, 'top': 300, 'width': 200, 'height': 100}
        self.boy_button_coords = {'x': 500, 'y': 400}
        self.button_1_coords = {'x': 400, 'y': 300}
        self.button_2_coords = {'x': 450, 'y': 350}
        self.button_3_coords = {'x': 500, 'y': 400}
        self.scroll_start_coords = {'x': 400, 'y': 300}
    
    def find_button_on_screen(self, button_name, region=None, threshold=0.8):
        """Поиск кнопки на экране"""
        if button_name not in self.templates:
            print(f"❌ Шаблон '{button_name}' не найден")
            return False, None
        
        # Захват экрана или области
        screenshot = self.screen_capture.capture(region)
        if screenshot is None:
            return False, None
        
        # Поиск кнопки - используем уже загруженный шаблон
        template = self.templates[button_name]
        
        # Создаем временный файл для шаблона
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
            cv2.imwrite(tmp_file.name, template)
            temp_path = tmp_file.name
        
        try:
            detected_buttons = self.button_detector.detect_buttons(
                screenshot, 
                {button_name: temp_path},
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
            
            # Если указана область, корректируем координаты
            if region:
                position = (position[0] + region['left'], position[1] + region['top'])
            
            return True, position
        
        return False, None
    
    def click_button(self, button_name, region=None, threshold=0.8):
        """Нажатие на кнопку"""
        found, position = self.find_button_on_screen(button_name, region, threshold)
        
        if found:
            x, y = position
            print(f"🎯 Найдена кнопка '{button_name}' в позиции ({x}, {y})")
            
            # Нажатие на кнопку
            success = self.key_mapper.click_mouse(x, y)
            if success:
                print(f"✅ Нажата кнопка '{button_name}'")
                return True
            else:
                print(f"❌ Ошибка при нажатии кнопки '{button_name}'")
                return False
        else:
            print(f"❌ Кнопка '{button_name}' не найдена")
            return False
    
    def check_stop_condition(self):
        """Проверка условия остановки (наличие кнопки "4.png")"""
        found, _ = self.find_button_on_screen('Стоп', region=self.stop_condition_region)
        return found
    
    def periodic_action_cycle(self):
        """Цикл периодических действий (ТЕСТОВАЯ ВЕРСИЯ)"""
        print("\n⏰ ТЕСТ: Начало цикла периодических действий")
        
        # Проверяем, что кнопка "4.png" активна
        if not self.check_stop_condition():
            print("❌ Кнопка '4.png' не активна, пропускаем периодические действия")
            return False
        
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
            # Проверяем наличие кнопки BOAT.png
            found, _ = self.find_button_on_screen('BOAT', threshold=0.7)
            if found:
                print(f"✅ Кнопка 'BOAT' найдена после {attempt + 1} попыток скроллинга")
                break
            
            # Скроллинг вверх
            pyautogui.scroll(3)  # Скроллинг вверх
            time.sleep(0.5)  # Пауза между скроллингами
        else:
            print("❌ Кнопка 'BOAT' не найдена после всех попыток скроллинга")
            return False
        
        # 3. Нажатие на кнопку BOAT.png
        if not self.click_button('BOAT'):
            print("❌ Не удалось нажать кнопку 'BOAT'")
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
        
        time.sleep(0.5)  # Пауза для обработки
        
        # 5. Нажатие на кнопку "X.png"
        if not self.click_button('X'):
            print("❌ Не удалось нажать кнопку 'X'")
            return False
        
        time.sleep(0.5)  # Пауза для обработки
        
        # 6. Нажатие на кнопку "3" по координатам
        x, y = self.button_3_coords['x'], self.button_3_coords['y']
        print(f"🎯 Нажатие на кнопку '3' по координатам ({x}, {y})")
        
        success = self.key_mapper.click_mouse(x, y)
        if not success:
            print("❌ Не удалось нажать кнопку '3' по координатам")
            return False
        else:
            print("✅ Нажата кнопка '3' по координатам")
        
        time.sleep(0.5)  # Пауза для обработки
        
        # 7. Повторное нажатие на кнопку "X.png"
        if not self.click_button('X'):
            print("❌ Не удалось нажать кнопку 'X' повторно")
            return False
        
        time.sleep(0.5)  # Пауза для обработки
        
        # 8. Нажатие на кнопку "Back.png"
        if not self.click_button('Вернуть'):
            print("❌ Не удалось нажать кнопку 'Вернуть'")
            return False
        
        print("✅ ТЕСТ: Цикл периодических действий завершен")
        return True
    
    def run_test_automation(self):
        """Запуск тестовой автоматизации"""
        print("🧪 ТЕСТОВАЯ автоматизация с периодическими действиями")
        print("=" * 60)
        print("⚠️ ВНИМАНИЕ: Интервал уменьшен до 30 секунд для тестирования!")
        print("Горячие клавиши:")
        print("  F6 - Запустить/остановить автоматизацию")
        print("  F7 - Остановить автоматизацию")
        print("  F8 - Выход")
        print("=" * 60)
        
        # Регистрация горячих клавиш
        keyboard.add_hotkey('f6', self.toggle_automation)
        keyboard.add_hotkey('f7', self.stop_automation)
        keyboard.add_hotkey('f8', self.exit_automation)
        
        cycle_count = 0
        
        try:
            while True:
                if self.running:
                    cycle_count += 1
                    print(f"\n🔄 ТЕСТ Цикл #{cycle_count}")
                    
                    # Проверка необходимости выполнения периодических действий
                    current_time = time.time()
                    if current_time - self.last_periodic_action_time >= self.periodic_action_interval:
                        print("⏰ ТЕСТ: Время для выполнения периодических действий")
                        
                        # Выполнение периодических действий
                        if self.periodic_action_cycle():
                            self.last_periodic_action_time = current_time
                            print("✅ ТЕСТ: Периодические действия выполнены успешно")
                        else:
                            print("❌ ТЕСТ: Ошибка в выполнении периодических действий")
                    
                    # Проверка условия остановки
                    if self.check_stop_condition():
                        print("🛑 Обнаружено условие остановки (кнопка '4.png')")
                        print("⏳ Ожидание исчезновения кнопки '4.png'...")
                        
                        # Ожидание исчезновения кнопки "4.png"
                        while self.check_stop_condition():
                            time.sleep(0.5)
                        
                        print("✅ Кнопка '4.png' исчезла, продолжаем автоматизацию")
                    
                    time.sleep(1)  # Пауза между циклами
                else:
                    time.sleep(0.1)
                    
        except KeyboardInterrupt:
            self.exit_automation()
    
    def toggle_automation(self):
        """Переключение состояния автоматизации"""
        self.running = not self.running
        status = "запущена" if self.running else "остановлена"
        print(f"🤖 ТЕСТ: Автоматизация {status}")
    
    def stop_automation(self):
        """Остановка автоматизации"""
        self.running = False
        print("⏹️ ТЕСТ: Автоматизация остановлена")
    
    def exit_automation(self):
        """Выход из программы"""
        print("👋 Выход из тестовой программы...")
        exit()

def main():
    """Основная функция"""
    print("🧪 ТЕСТОВАЯ автоматизация с периодическими действиями")
    print("=" * 60)
    print("⚠️ ВНИМАНИЕ: Это ТЕСТОВАЯ версия с интервалом 30 секунд!")
    print("=" * 60)
    
    automation = TestGameAutomation()
    
    # Проверка наличия шаблонов
    if not automation.templates:
        print("❌ Не найдены шаблоны кнопок!")
        print("Убедитесь, что в папке проекта есть файлы:")
        print("- Button.png")
        print("- Plu.png")
        print("- Tank.png")
        print("- Boy.png")
        print("- Back.png")
        print("- Back2.png")
        print("- 4.png")
        print("- X.png")
        print("- BOAT.png")
        return
    
    print(f"✅ Загружено шаблонов: {len(automation.templates)}")
    
    # Запуск тестовой автоматизации
    automation.run_test_automation()

if __name__ == "__main__":
    main()
