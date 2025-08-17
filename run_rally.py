#!/usr/bin/env python3
"""
Скрипт для автоматизации рейдов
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

class RallyAutomation:
    def __init__(self):
        """Инициализация автоматизации рейдов"""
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
        self.sara_condition_region = {
            'left': 100,   # Замените на ваши координаты
            'top': 100,    # Замените на ваши координаты
            'width': 150,  # Замените на ваши размеры
            'height': 80   # Замените на ваши размеры
        }
        
        # Координаты для кнопок (укажите свои)
        self.search_button_coords = {
            'x': 300,  # Замените на ваши координаты X
            'y': 200   # Замените на ваши координаты Y
        }
        self.search2_button_coords = {
            'x': 300,  # Замените на ваши координаты X
            'y': 200  # Замените на ваши координаты Y
        }
        
        self.join_button_coords = {
            'x': 600,  # Замените на ваши координаты X
            'y': 350   # Замените на ваши координаты Y
        }
        
        self.boy_button_coords = {
            'x': 500,  # Замените на ваши координаты X
            'y': 400   # Замените на ваши координаты Y
        }
    
    def load_templates(self):
        """Загрузка шаблонов кнопок"""
        template_files = {
            'Стягивание': 'TYAG.png',
            'Применить': 'Primenit.png',
            'Танк': "Tank.png",
            'X': 'X.png',
            'Стоп': '4.png',
            'Стоп2': 'ARA.png',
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
    
    def find_button_on_screen(self, button_name, region=None, threshold=0.8):
        """
        Поиск кнопки на экране
        
        Args:
            button_name (str): Название кнопки для поиска
            region (dict): Область поиска (если None - весь экран)
            threshold (float): Порог срабатывания
        
        Returns:
            tuple: (найдена, позиция) или (False, None)
        """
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
        """
        Нажатие на кнопку
        
        Args:
            button_name (str): Название кнопки
            region (dict): Область поиска
            threshold (float): Порог срабатывания
        
        Returns:
            bool: Успешность нажатия
        """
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
    
    def rally_cycle(self):
        """Один цикл автоматизации для рейдов"""
        print("\n🔄 Начало цикла рейда")
        
        # 1. Нажатие на кнопку "Поиск" по координатам
        x, y = self.search_button_coords['x'], self.search_button_coords['y']
        print(f"🎯 Нажатие на кнопку 'Поиск' по координатам ({x}, {y})")
        
        success = self.key_mapper.click_mouse(x, y)
        if not success:
            print("❌ Не удалось нажать кнопку 'Поиск' по координатам")
            return False
        else:
            print("✅ Нажата кнопка 'Поиск' по координатам")
        
        time.sleep(1)  # Пауза для появления результатов поиска

        # 1. Нажатие на кнопку "Поиск2" по координатам
        x, y = self.search2_button_coords['x'], self.search2_button_coords['y']
        print(f"🎯 Нажатие на кнопку 'Поиск2' по координатам ({x}, {y})")

        success = self.key_mapper.click_mouse(x, y)
        if not success:
            print("❌ Не удалось нажать кнопку 'Поиск' по координатам")
            return False
        else:
            print("✅ Нажата кнопка 'Поиск' по координатам")

        time.sleep(1)  # Пауза для появления результатов поиска

        # 2. Нажатие на кнопку "Стягивание" (TYAG.png)
        if not self.click_button('Стягивание'):
            print("❌ Не удалось нажать кнопку 'Стягивание'")
            return False
        
        time.sleep(1)  # Пауза для обработки
        
        # 3. Проверка наличия кнопки "Применить" (Primenit.png)
        print("🔍 Проверка наличия кнопки 'Применить'...")
        found, _ = self.find_button_on_screen('Применить', threshold=0.7)
        
        if found:
            print("✅ Кнопка 'Применить' найдена, нажимаем её")
            if not self.click_button('Применить'):
                print("❌ Не удалось нажать кнопку 'Применить'")
                return False
            
            time.sleep(0.5)  # Пауза после нажатия Применить
            
            # 4. Нажатие на кнопку "X" (X.png)
            if not self.click_button('X'):
                print("❌ Не удалось нажать кнопку 'X'")
                return False
            
            time.sleep(0.5)  # Пауза после нажатия X
            
            # 5. Повторное нажатие на кнопку "Стягивание"
            if not self.click_button('Стягивание'):
                print("❌ Не удалось нажать кнопку 'Стягивание' повторно")
                return False
            
            time.sleep(1)  # Пауза для обработки
        else:
            print("ℹ️ Кнопка 'Применить' не найдена, продолжаем")
        
        # 6. Нажатие на кнопку "Вступление" по координатам
        print(f"🎯 Нажатие на кнопку 'Вступление' по картинке (Tank)")

        if not self.click_button('Танк'):
            print("❌ Не удалось нажать кнопку 'Танк'")
            return False
        else:
            print("✅ Нажата кнопка 'Вступление' по координатам")
        
        time.sleep(0.2)  # Пауза для обработки
        
        # 7. Нажатие на кнопку "Boy.png" по координатам
        x, y = self.boy_button_coords['x'], self.boy_button_coords['y']
        print(f"🎯 Нажатие на кнопку 'Boy.png' по координатам ({x}, {y})")
        
        success = self.key_mapper.click_mouse(x, y)
        if not success:
            print("❌ Не удалось нажать кнопку 'Boy.png' по координатам")
            return False
        else:
            print("✅ Нажата кнопка 'Boy.png' по координатам")
        
        print("✅ Цикл рейда завершен")
        return True
    
    def check_stop_condition(self):
        """
        Проверка условия остановки (наличие кнопки "4.png")
        
        Returns:
            bool: True если нужно остановиться
        """
        found, _ = self.find_button_on_screen('Стоп', region=self.stop_condition_region)
        sara_found, _ = self.find_button_on_screen('Стоп2', region=self.sara_condition_region)
        return found or sara_found
    
    def run_rally(self):
        """Запуск автоматизации рейдов"""
        print("🎮 Запуск автоматизации рейдов")
        print("=" * 50)
        print("Горячие клавиши:")
        print("  F6 - Запустить/остановить автоматизацию")
        print("  F7 - Остановить автоматизацию")
        print("  F8 - Выход")
        print("=" * 50)
        
        # Регистрация горячих клавиш
        keyboard.add_hotkey('f6', self.toggle_automation)
        keyboard.add_hotkey('f7', self.stop_automation)
        keyboard.add_hotkey('f8', self.exit_automation)
        
        cycle_count = 0
        
        try:
            while True:
                if self.running:
                    cycle_count += 1
                    print(f"\n🔄 Цикл рейда #{cycle_count}")
                    
                    # Проверка условия остановки
                    if self.check_stop_condition():
                        print("🛑 Обнаружено условие остановки (кнопка '4.png')")
                        print("⏳ Ожидание исчезновения кнопки '4.png'...")
                        
                        # Ожидание исчезновения кнопки "4.png"
                        while self.check_stop_condition():
                            time.sleep(0.5)
                        
                        print("✅ Кнопка '4.png' исчезла, продолжаем автоматизацию")
                    
                    # Выполнение цикла рейда
                    if not self.rally_cycle():
                        print("❌ Ошибка в цикле рейда")
                        time.sleep(5)  # Пауза перед повтором
                    
                    time.sleep(0.5)  # Пауза между циклами
                else:
                    time.sleep(0.1)
                    
        except KeyboardInterrupt:
            self.exit_automation()
    
    def toggle_automation(self):
        """Переключение состояния автоматизации"""
        self.running = not self.running
        status = "запущена" if self.running else "остановлена"
        print(f"🤖 Автоматизация рейдов {status}")
    
    def stop_automation(self):
        """Остановка автоматизации"""
        self.running = False
        print("⏹️ Автоматизация рейдов остановлена")
    
    def exit_automation(self):
        """Выход из программы"""
        print("👋 Выход из программы...")
        exit()
    
    def configure_coordinates(self):
        """Настройка координат кнопок"""
        print("🔧 Настройка координат для рейдов")
        print("=" * 50)
        
        # Настройка координат кнопки "Поиск"
        print("\n1. Настройка координат кнопки 'Поиск':")
        print("Переместите мышь на кнопку 'Поиск' и нажмите Enter...")
        input()
        search_x, search_y = pyautogui.position()
        
        self.search_button_coords = {
            'x': search_x,
            'y': search_y
        }
        
        print(f"✅ Координаты для 'Поиск': ({search_x}, {search_y})")
        
        # Настройка координат кнопки "Boy.png"
        print("\n3. Настройка координат кнопки 'Boy.png':")
        print("Переместите мышь на кнопку 'Boy.png' и нажмите Enter...")
        input()
        boy_x, boy_y = pyautogui.position()
        
        self.boy_button_coords = {
            'x': boy_x,
            'y': boy_y
        }
        
        print(f"✅ Координаты для 'Boy.png': ({boy_x}, {boy_y})")
        
        # Настройка области для кнопки "4.png"
        print("\n4. Настройка области для кнопки '4.png':")
        print("Переместите мышь в левый верхний угол области и нажмите Enter...")
        input()
        start_x, start_y = pyautogui.position()
        
        print("Теперь переместите мышь в правый нижний угол области и нажмите Enter...")
        input()
        end_x, end_y = pyautogui.position()
        
        self.stop_condition_region = {
            'left': min(start_x, end_x),
            'top': min(start_y, end_y),
            'width': abs(end_x - start_x),
            'height': abs(end_y - start_y)
        }
        
        print(f"✅ Область для '4.png': {self.stop_condition_region}")
        
        # Сохранение настроек
        self.save_config()
    
    def save_config(self):
        """Сохранение конфигурации"""
        config = {
            'search_button_coords': self.search_button_coords,
            'join_button_coords': self.join_button_coords,
            'boy_button_coords': self.boy_button_coords,
            'stop_condition_region': self.stop_condition_region
        }
        
        import json
        with open('rally_config.json', 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        
        print("✅ Конфигурация рейдов сохранена в rally_config.json")
    
    def load_config(self):
        """Загрузка конфигурации"""
        import json
        
        if os.path.exists('rally_config.json'):
            try:
                with open('rally_config.json', 'r', encoding='utf-8') as f:
                    config = json.load(f)
                
                self.search_button_coords = config.get('search_button_coords', self.search_button_coords)
                self.search2_button_coords = config.get('search2_button_coords', self.search2_button_coords)
                self.join_button_coords = config.get('join_button_coords', self.join_button_coords)
                self.boy_button_coords = config.get('boy_button_coords', self.boy_button_coords)
                self.stop_condition_region = config.get('stop_condition_region', self.stop_condition_region)
                
                print("✅ Конфигурация рейдов загружена")
                return True
            except Exception as e:
                print(f"❌ Ошибка загрузки конфигурации рейдов: {e}")
        
        return False

def main():
    """Основная функция"""
    print("🎮 Автоматизация рейдов")
    print("=" * 50)
    
    automation = RallyAutomation()
    
    # Загрузка конфигурации
    if not automation.load_config():
        print("⚠️ Конфигурация рейдов не найдена. Запуск настройки...")
        automation.configure_coordinates()
    
    # Проверка наличия шаблонов
    if not automation.templates:
        print("❌ Не найдены шаблоны кнопок!")
        print("Убедитесь, что в папке проекта есть файлы:")
        print("- TYAG.png")
        print("- Primenit.png")
        print("- X.png")
        print("- 4.png")
        return
    
    print(f"✅ Загружено шаблонов: {len(automation.templates)}")
    
    # Запуск автоматизации рейдов
    automation.run_rally()


if __name__ == "__main__":
    main()
