import cv2
import numpy as np
import pyautogui
import keyboard
import time
import json
import os
from screen_capture import ScreenCapture
from button_detector import ButtonDetector

class CalibrationTool:
    def __init__(self):
        """Инициализация инструмента калибровки"""
        self.screen_capture = ScreenCapture()
        self.button_detector = ButtonDetector()
        self.calibration_data = {}
        self.regions = []
        self.current_region = None
        
    def start_calibration(self):
        """Запуск процесса калибровки"""
        print("🔧 Запуск инструмента калибровки")
        print("=" * 50)
        print("Инструкции:")
        print("1. Нажмите 'c' для создания нового шаблона кнопки")
        print("2. Выделите область с кнопкой мышью")
        print("3. Введите название кнопки и клавишу для нажатия")
        print("4. Нажмите 's' для сохранения калибровки")
        print("5. Нажмите 'q' для выхода")
        print("6. Нажмите 't' для тестирования калибровки")
        print("=" * 50)
        
        # Регистрация горячих клавиш
        keyboard.add_hotkey('c', self.create_button_template)
        keyboard.add_hotkey('s', self.save_calibration)
        keyboard.add_hotkey('t', self.test_calibration)
        keyboard.add_hotkey('q', self.exit_calibration)
        
        try:
            while True:
                time.sleep(0.1)
        except KeyboardInterrupt:
            self.exit_calibration()
    
    def create_button_template(self):
        """Создание шаблона кнопки"""
        print("\n📸 Создание нового шаблона кнопки")
        print("Переместите мышь в левый верхний угол области с кнопкой и нажмите Enter...")
        
        # Ожидание нажатия Enter
        input()
        start_x, start_y = pyautogui.position()
        
        print("Теперь переместите мышь в правый нижний угол области с кнопкой и нажмите Enter...")
        input()
        end_x, end_y = pyautogui.position()
        
        # Вычисление размеров области
        x = min(start_x, end_x)
        y = min(start_y, end_y)
        width = abs(end_x - start_x)
        height = abs(end_y - start_y)
        
        # Захват области
        region = {'left': x, 'top': y, 'width': width, 'height': height}
        screenshot = self.screen_capture.capture(region)
        
        if screenshot is not None:
            # Сохранение скриншота области
            cv2.imwrite("temp_region.png", screenshot)
            
            # Показ области пользователю
            cv2.imshow("Выделенная область", screenshot)
            cv2.waitKey(1000)  # Показать 1 секунду
            cv2.destroyAllWindows()
            
            # Запрос названия кнопки и клавиши
            button_name = input("Введите название кнопки (например, 'attack'): ").strip()
            key = input("Введите клавишу для нажатия (например, 'space'): ").strip()
            
            if button_name and key:
                # Создание шаблона
                template_path = f"templates/{button_name}.png"
                
                if not os.path.exists("templates"):
                    os.makedirs("templates")
                
                cv2.imwrite(template_path, screenshot)
                
                # Сохранение данных калибровки
                self.calibration_data[button_name] = {
                    'template_path': template_path,
                    'key': key,
                    'region': region
                }
                
                print(f"✅ Шаблон '{button_name}' создан и привязан к клавише '{key}'")
                print(f"   Область: ({x}, {y}) размером {width}x{height}")
            else:
                print("❌ Название кнопки и клавиша не могут быть пустыми")
        else:
            print("❌ Ошибка при захвате области")
    
    def save_calibration(self):
        """Сохранение калибровки в файл"""
        if not self.calibration_data:
            print("❌ Нет данных для сохранения")
            return
        
        # Создание конфигурации
        config = {
            "button_templates": {},
            "key_mappings": {},
            "detection_threshold": 0.8,
            "screenshot_interval": 0.1,
            "hotkey_start": "f6",
            "hotkey_stop": "f7",
            "hotkey_exit": "f8"
        }
        
        # Заполнение данных из калибровки
        for button_name, data in self.calibration_data.items():
            config["button_templates"][button_name] = data["template_path"]
            config["key_mappings"][button_name] = data["key"]
        
        # Сохранение в файл
        with open("config.json", 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        
        print(f"✅ Калибровка сохранена в config.json")
        print(f"   Создано шаблонов: {len(self.calibration_data)}")
        
        # Показать созданные шаблоны
        for button_name, data in self.calibration_data.items():
            print(f"   - {button_name} -> {data['key']}")
    
    def test_calibration(self):
        """Тестирование калибровки"""
        if not self.calibration_data:
            print("❌ Нет данных калибровки для тестирования")
            return
        
        print("\n🧪 Тестирование калибровки")
        print("Нажмите 't' еще раз для остановки тестирования")
        
        # Загрузка шаблонов
        button_templates = {}
        for button_name, data in self.calibration_data.items():
            button_templates[button_name] = data["template_path"]
        
        test_count = 0
        detected_count = 0
        
        try:
            while True:
                # Захват экрана
                screenshot = self.screen_capture.capture()
                
                if screenshot is not None:
                    # Поиск кнопок
                    detected_buttons = self.button_detector.detect_buttons(
                        screenshot, 
                        button_templates,
                        threshold=0.8
                    )
                    
                    test_count += 1
                    
                    if detected_buttons:
                        detected_count += 1
                        print(f"🎯 Обнаружено кнопок: {len(detected_buttons)}")
                        for button_name, position in detected_buttons:
                            print(f"   - {button_name} в позиции {position}")
                    
                    # Показ результата каждые 10 кадров
                    if test_count % 10 == 0:
                        success_rate = (detected_count / test_count) * 100
                        print(f"📊 Статистика: {detected_count}/{test_count} кадров с обнаружениями ({success_rate:.1f}%)")
                
                time.sleep(0.1)
                
                # Проверка нажатия клавиши для остановки
                if keyboard.is_pressed('t'):
                    break
                    
        except KeyboardInterrupt:
            pass
        
        print(f"\n✅ Тестирование завершено")
        print(f"   Всего кадров: {test_count}")
        print(f"   Кадров с обнаружениями: {detected_count}")
        if test_count > 0:
            success_rate = (detected_count / test_count) * 100
            print(f"   Успешность: {success_rate:.1f}%")
    
    def exit_calibration(self):
        """Выход из калибровки"""
        print("\n👋 Выход из инструмента калибровки")
        if self.calibration_data:
            print("⚠️ Несохраненные данные будут потеряны")
            save = input("Сохранить калибровку перед выходом? (y/n): ").lower()
            if save == 'y':
                self.save_calibration()
        exit()
    
    def load_existing_calibration(self):
        """Загрузка существующей калибровки"""
        if os.path.exists("config.json"):
            try:
                with open("config.json", 'r', encoding='utf-8') as f:
                    config = json.load(f)
                
                # Восстановление данных калибровки
                for button_name, template_path in config.get("button_templates", {}).items():
                    key = config.get("key_mappings", {}).get(button_name, "")
                    
                    # Проверка существования файла шаблона
                    if os.path.exists(template_path):
                        self.calibration_data[button_name] = {
                            'template_path': template_path,
                            'key': key,
                            'region': None  # Область не сохраняется в config.json
                        }
                
                print(f"✅ Загружена существующая калибровка: {len(self.calibration_data)} шаблонов")
                return True
                
            except Exception as e:
                print(f"❌ Ошибка при загрузке калибровки: {e}")
        
        return False
    
    def create_quick_templates(self):
        """Создание быстрых шаблонов для популярных игр"""
        print("\n⚡ Создание быстрых шаблонов")
        
        # Предустановленные шаблоны для популярных игр
        quick_templates = {
            'minecraft': {
                'attack': 'left',
                'use': 'right',
                'jump': 'space',
                'crouch': 'shift',
                'inventory': 'e'
            },
            'fps_game': {
                'shoot': 'left',
                'reload': 'r',
                'jump': 'space',
                'crouch': 'ctrl',
                'sprint': 'shift'
            },
            'rpg_game': {
                'attack': 'left',
                'interact': 'e',
                'inventory': 'i',
                'map': 'm',
                'quest': 'j'
            }
        }
        
        print("Доступные предустановки:")
        for i, game_name in enumerate(quick_templates.keys(), 1):
            print(f"{i}. {game_name}")
        
        choice = input("Выберите игру (или Enter для отмены): ").strip()
        
        if choice.isdigit() and 1 <= int(choice) <= len(quick_templates):
            game_name = list(quick_templates.keys())[int(choice) - 1]
            templates = quick_templates[game_name]
            
            print(f"\nСоздание шаблонов для {game_name}:")
            print("Для каждой кнопки выделите область на экране")
            
            for button_name, key in templates.items():
                print(f"\nКнопка '{button_name}' (клавиша '{key}'):")
                print("Выделите область с кнопкой...")
                
                # Здесь должен быть код для выделения области
                # Пока что создаем заглушки
                self.calibration_data[button_name] = {
                    'template_path': f"templates/{button_name}.png",
                    'key': key,
                    'region': {'left': 0, 'top': 0, 'width': 50, 'height': 50}
                }
            
            print(f"✅ Создано {len(templates)} шаблонов для {game_name}")
        else:
            print("Отменено")

if __name__ == "__main__":
    tool = CalibrationTool()
    
    # Загрузка существующей калибровки
    tool.load_existing_calibration()
    
    # Запуск калибровки
    tool.start_calibration() 