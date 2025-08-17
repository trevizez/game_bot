#!/usr/bin/env python3
"""
Специальный скрипт для автоматизации игровых действий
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

class GameAutomation:
    def __init__(self):
        """Инициализация автоматизации"""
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
        
        # Координаты для поиска кнопки "Плюсик" (укажите свои)
        self.plus_button_region = {
            'left': 400,   # Замените на ваши координаты
            'top': 300,    # Замените на ваши координаты
            'width': 200,  # Замените на ваши размеры
            'height': 100  # Замените на ваши размеры
        }
        
        # Координаты для поиска кнопки "4.png" (укажите свои)
        self.stop_condition_region = {
            'left': 100,   # Замените на ваши координаты
            'top': 100,    # Замените на ваши координаты
            'width': 150,  # Замените на ваши размеры
            'height': 80   # Замените на ваши размеры
        }

        # Координаты для поиска кнопки "ARA.png" (укажите свои)
        self.sara_condition_region = {
            'left': 100,  # Замените на ваши координаты
            'top': 100,  # Замените на ваши координаты
            'width': 150,  # Замените на ваши размеры
            'height': 80  # Замените на ваши размеры
        }
        
        # Координаты для кнопки "Boy.png" (укажите свои)
        self.boy_button_coords = {
            'x': 500,  # Замените на ваши координаты X
            'y': 400   # Замените на ваши координаты Y
        }
        
        # Координаты для кнопки "Поиск" (укажите свои)
        self.search_button_coords = {
            'x': 300,  # Замените на ваши координаты X
            'y': 200   # Замените на ваши координаты Y
        }
        self.search2_button_coords = {
            'x': 300,  # Замените на ваши координаты X
            'y': 200  # Замените на ваши координаты Y
        }
        self.back_button_coords = {
            'x': 500,  # Замените на ваши координаты X
            'y': 400   # Замените на ваши координаты Y
        }
        # Координаты для кнопки "Вступление" (укажите свои)
        self.join_button_coords = {
            'x': 600,  # Замените на ваши координаты X
            'y': 350   # Замените на ваши координаты Y
        }
        
        # Координаты для периодических действий (укажите свои)
        self.button_1_coords = {
            'x': 400,  # Замените на ваши координаты X
            'y': 300   # Замените на ваши координаты Y
        }
        
        self.button_2_coords = {
            'x': 450,  # Замените на ваши координаты X
            'y': 350   # Замените на ваши координаты Y
        }
        
        self.button_3_coords = {
            'x': 500,  # Замените на ваши координаты X
            'y': 400   # Замените на ваши координаты Y
        }
        
        # Координаты для начала скроллинга
        self.scroll_start_coords = {
            'x': 400,  # Замените на ваши координаты X
            'y': 300   # Замените на ваши координаты Y
        }
        
        # Настройки периодических действий
        self.periodic_action_interval = 6 * 3600  # 6 часов в секундах
        self.last_periodic_action_time = 1755383421.079864
    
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
            'BOAT': 'BOAT.png',
            'ARA': 'ARA.png',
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
    
    def wait_for_button(self, button_name, region=None, timeout=30, threshold=0.8):
        """
        Ожидание появления кнопки
        
        Args:
            button_name (str): Название кнопки
            region (dict): Область поиска
            timeout (float): Таймаут в секундах
            threshold (float): Порог срабатывания
        
        Returns:
            bool: Кнопка найдена
        """
        print(f"⏳ Ожидание кнопки '{button_name}'...")
        
        start_time = time.time()
        while time.time() - start_time < timeout:
            found, _ = self.find_button_on_screen(button_name, region, threshold)
            if found:
                print(f"✅ Кнопка '{button_name}' найдена!")
                return True
            
            time.sleep(0.1)  # Пауза между проверками
        
        print(f"⏰ Таймаут ожидания кнопки '{button_name}'")
        return False
    
    def automation_cycle(self):
        """Один цикл автоматизации"""
        print("\n🔄 Начало цикла автоматизации")
        
        # 1. Ожидание появления кнопки "Button.png"
        if not self.wait_for_button('Кнопка', timeout=60):
            print("❌ Кнопка 'Кнопка' не появилась")
            return False
        
        # 2. Нажатие на кнопку "Button.png"
        if not self.click_button('Кнопка'):
            print("❌ Не удалось нажать кнопку 'Кнопка'")
            return False
        
        time.sleep(1)  # Пауза для появления окна
        
        # 3. Нажатие на кнопку "Plu.png" в указанной области
        if not self.click_button('Плюсик', region=self.plus_button_region):
            print("❌ Не удалось нажать кнопку 'Плюсик'")
            return False
        
        time.sleep(1)  # Пауза для появления меню
        
        # 4. Нажатие на кнопку "Tank.png"
        if not self.click_button('Танк'):
            print("❌ Не удалось нажать кнопку 'Танк'")
            return False
        
        time.sleep(0.5)  # Короткая пауза для обработки
        
        # 5. Мгновенное нажатие на кнопку "Boy.png" по координатам
        x, y = self.boy_button_coords['x'], self.boy_button_coords['y']
        print(f"🎯 Нажатие на кнопку 'Boy.png' по координатам ({x}, {y})")
        
        success = self.key_mapper.click_mouse(x, y)
        if not success:
            print("❌ Не удалось нажать кнопку 'Boy.png' по координатам")
            return False
        else:
            print("✅ Нажата кнопка 'Boy.png' по координатам")
        
        # 6. Ожидание 3 секунды после нажатия кнопки "Boy.png"
        print("⏳ Ожидание 3 секунды после нажатия кнопки 'Мальчик'...")
        time.sleep(3.0)
        
        # 7. Проверка наличия кнопки "Back2.png"
        print("🔍 Проверка наличия кнопки 'Back2'...")
        found, _ = self.find_button_on_screen('Вернуть2', threshold=0.7)
        
        if found:
            print("✅ Кнопка 'Back2' найдена, нажимаем её")
            if not self.click_button('Вернуть2'):
                print("❌ Не удалось нажать кнопку 'Вернуть2'")
                return False
            
            time.sleep(0.5)  # Пауза после нажатия Back2
        else:
            print("ℹ️ Кнопка 'Back2' не найдена, продолжаем")
        
        # 8. Нажатие на кнопку "Back.png"
        if not self.click_button('Вернуть'):
            print("❌ Не удалось нажать кнопку 'Вернуть'")
            return False
        
        print("✅ Цикл автоматизации завершен")
        return True
    
    def periodic_action_cycle(self):
        """Цикл периодических действий (выполняется каждые 6 часов)"""
        print("\n⏰ Начало цикла периодических действий")
        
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
            pyautogui.scroll(2000)  # Скроллинг вверх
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
        
        print("✅ Цикл периодических действий завершен")
        return True

    def rally_cycle(self):
        """Один цикл автоматизации для рейдов"""
        # Проверка условия остановки
        if self.check_stop_rally_condition():
            print("🛑 Обнаружено условие остановки (кнопка '4.png' или 'ARA.png')")
            print("⏳ Ожидание исчезновения кнопки '4.png'... или 'ARA.png'...")

            # Ожидание исчезновения кнопки "4.png"
            while self.check_stop_rally_condition():
                time.sleep(0.5)

            print("✅ Кнопка '4.png'или 'ARA.png' исчезла, продолжаем автоматизацию")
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
        return found

    def check_stop_rally_condition(self):
        """
        Проверка условия остановки (наличие кнопки "4.png")

        Returns:
            bool: True если нужно остановиться
        """
        found, _ = self.find_button_on_screen('Стоп', region=self.stop_condition_region)
        sara_found, _ = self.find_button_on_screen('ARA', region=self.sara_condition_region)
        return found or sara_found
    
    def run_automation(self):
        """Запуск автоматизации"""
        print("🎮 Запуск автоматизации игры")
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
                    # cycle_count += 1
                    # print(f"\n🔄 Цикл #{cycle_count}")
                    
                    # Проверка необходимости выполнения периодических действий
                    # current_time = time.time()
                    # if current_time - self.last_periodic_action_time >= self.periodic_action_interval:
                    #     print("⏰ Время для выполнения периодических действий")
                    #
                    #     # Выполнение периодических действий
                    #     if self.periodic_action_cycle():
                    #         self.last_periodic_action_time = current_time
                    #         print("✅ Периодические действия выполнены успешно")
                    #     else:
                    #         print("❌ Ошибка в выполнении периодических действий")
                    
                    # Проверка условия остановки
                    if self.check_stop_condition():
                        print("🛑 Обнаружено условие остановки (кнопка '4.png')")
                        print("⏳ Ожидание исчезновения кнопки '4.png'...")
                        
                        # Ожидание исчезновения кнопки "4.png"
                        while self.check_stop_condition():
                            time.sleep(0.5)
                        
                        print("✅ Кнопка '4.png' исчезла, продолжаем автоматизацию")
                    
                    # Выполнение цикла автоматизации
                    if not self.automation_cycle() or not self.rally_cycle():
                        print("❌ Ошибка в цикле автоматизации")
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
        print(f"🤖 Автоматизация {status}")
    
    def stop_automation(self):
        """Остановка автоматизации"""
        self.running = False
        print("⏹️ Автоматизация остановлена")
    
    def exit_automation(self):
        """Выход из программы"""
        print("👋 Выход из программы...")
        exit()
    
    def configure_regions(self):
        """Настройка областей поиска"""
        print("🔧 Настройка областей поиска")
        print("=" * 50)
        
        # Настройка области для кнопки "Плюсик"
        print("\n1. Настройка области для кнопки 'Плюсик':")
        print("Переместите мышь в левый верхний угол области и нажмите Enter...")
        input()
        start_x, start_y = pyautogui.position()
        
        print("Теперь переместите мышь в правый нижний угол области и нажмите Enter...")
        input()
        end_x, end_y = pyautogui.position()
        
        self.plus_button_region = {
            'left': min(start_x, end_x),
            'top': min(start_y, end_y),
            'width': abs(end_x - start_x),
            'height': abs(end_y - start_y)
        }
        
        print(f"✅ Область для 'Плюсик': {self.plus_button_region}")
        
        # Настройка области для кнопки "4.png"
        print("\n2. Настройка области для кнопки '4.png':")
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

        # Настройка области для кнопки "ARA.png"
        print("\n2. Настройка области для кнопки 'ARA.png':")
        print("Переместите мышь в левый верхний угол области и нажмите Enter...")
        input()
        sara_x, sara_y = pyautogui.position()

        print("Теперь переместите мышь в правый нижний угол области и нажмите Enter...")
        input()
        s_end_x, s_end_y = pyautogui.position()

        self.sara_condition_region = {
            'left': min(sara_x, s_end_x),
            'top': min(sara_y, s_end_y),
            'width': abs(s_end_x - sara_x),
            'height': abs(s_end_y - sara_y)
        }

        print(f"✅ Область для 'ARA.png': {self.sara_condition_region}")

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
        print(f"🎯 Координаты кнопки 'Поиск2': ({search2_x}, {search2_y})")
        
        # Настройка координат для кнопки "Boy.png"
        print("\n3. Настройка координат для кнопки 'Boy.png':")
        print("Переместите мышь на кнопку 'Boy.png' и нажмите Enter...")
        input()
        boy_x, boy_y = pyautogui.position()
        
        self.boy_button_coords = {
            'x': boy_x,
            'y': boy_y
        }
        self.search_button_coords = {'x': search_x, 'y': search_y}
        self.search2_button_coords = {'x': search2_x, 'y': search2_y}

        print(f"✅ Координаты для 'Boy.png': ({boy_x}, {boy_y})")

        # Настройка координат для кнопки "Back.png"
        print("\n3. Настройка координат для кнопки 'Back.png':")
        print("Переместите мышь на кнопку 'Back.png' и нажмите Enter...")
        input()
        back_x, back_y = pyautogui.position()

        self.back_button_coords = {
            'x': back_x,
            'y': back_y
        }
        self.search_button_coords = {'x': search_x, 'y': search_y}
        self.search2_button_coords = {'x': search2_x, 'y': search2_y}

        print(f"✅ Координаты для 'Boy.png': ({boy_x}, {boy_y})")
        
        # # Настройка координат для периодических действий
        # print("\n4. Настройка координат для периодических действий:")
        #
        # # Кнопка "1"
        # print("\n4.1. Настройка координат кнопки '1':")
        # print("Переместите мышь на кнопку '1' и нажмите Enter...")
        # input()
        # button1_x, button1_y = pyautogui.position()
        #
        # self.button_1_coords = {
        #     'x': button1_x,
        #     'y': button1_y
        # }
        #
        # print(f"✅ Координаты для кнопки '1': ({button1_x}, {button1_y})")
        #
        # # Кнопка "2"
        # print("\n4.2. Настройка координат кнопки '2':")
        # print("Переместите мышь на кнопку '2' и нажмите Enter...")
        # input()
        # button2_x, button2_y = pyautogui.position()
        #
        # self.button_2_coords = {
        #     'x': button2_x,
        #     'y': button2_y
        # }
        #
        # print(f"✅ Координаты для кнопки '2': ({button2_x}, {button2_y})")
        #
        # # Кнопка "3"
        # print("\n4.3. Настройка координат кнопки '3':")
        # print("Переместите мышь на кнопку '3' и нажмите Enter...")
        # input()
        # button3_x, button3_y = pyautogui.position()
        #
        # self.button_3_coords = {
        #     'x': button3_x,
        #     'y': button3_y
        # }
        #
        # print(f"✅ Координаты для кнопки '3': ({button3_x}, {button3_y})")
        #
        # # Настройка координат для начала скроллинга
        # print("\n4.4. Настройка координат для начала скроллинга:")
        # print("Переместите мышь в область, где должен начаться скроллинг, и нажмите Enter...")
        # input()
        # scroll_x, scroll_y = pyautogui.position()
        #
        # self.scroll_start_coords = {
        #     'x': scroll_x,
        #     'y': scroll_y
        # }
        #
        # print(f"✅ Координаты для начала скроллинга: ({scroll_x}, {scroll_y})")
        #
        # Сохранение настроек
        self.save_config()
    
    def save_config(self):
        """Сохранение конфигурации"""
        config = {
            'plus_button_region': self.plus_button_region,
            'stop_condition_region': self.stop_condition_region,
            'sara_condition_region': self.sara_condition_region,
            'search_button_coords': self.search_button_coords,
            'search2_button_coords': self.search2_button_coords,
            'boy_button_coords': self.boy_button_coords,
            'back_button_coords': self.back_button_coords,
            # 'button_1_coords': self.button_1_coords,
            # 'button_2_coords': self.button_2_coords,
            # 'button_3_coords': self.button_3_coords,
            # 'scroll_start_coords': self.scroll_start_coords
        }
        
        import json
        with open('automation_config.json', 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        
        print("✅ Конфигурация сохранена в automation_config.json")
    
    def load_config(self):
        """Загрузка конфигурации"""
        import json
        
        if os.path.exists('automation_config.json'):
            try:
                with open('automation_config.json', 'r', encoding='utf-8') as f:
                    config = json.load(f)
                
                self.plus_button_region = config.get('plus_button_region', self.plus_button_region)
                self.sara_condition_region = config.get('sara_condition_region', self.sara_condition_region)
                self.search_button_coords = config.get('search_button_coords', self.search_button_coords)
                self.search2_button_coords = config.get('search2_button_coords', self.search2_button_coords)
                self.back_button_coords = config.get('back_button_coords', self.back_button_coords)
                self.stop_condition_region = config.get('stop_condition_region', self.stop_condition_region)
                self.boy_button_coords = config.get('boy_button_coords', self.boy_button_coords)
                # self.button_1_coords = config.get('button_1_coords', self.button_1_coords)
                # self.button_2_coords = config.get('button_2_coords', self.button_2_coords)
                # self.button_3_coords = config.get('button_3_coords', self.button_3_coords)
                # self.scroll_start_coords = config.get('scroll_start_coords', self.scroll_start_coords)
                
                print("✅ Конфигурация загружена")
                return True
            except Exception as e:
                print(f"❌ Ошибка загрузки конфигурации: {e}")
        
        return False


def main():
    """Основная функция"""
    print("🎮 Автоматизация игровых действий")
    print("=" * 50)
    
    automation = GameAutomation()
    
    # Загрузка конфигурации
    if not automation.load_config():
        print("⚠️ Конфигурация не найдена. Запуск настройки...")
        automation.configure_regions()
    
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
    
    # Запуск автоматизации
    automation.run_automation()


if __name__ == "__main__":
    main() 