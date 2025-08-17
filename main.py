import cv2
import numpy as np
import pyautogui
import keyboard
import time
import json
import os
from PIL import Image
import mss
from button_detector import ButtonDetector
from screen_capture import ScreenCapture
from key_mapper import KeyMapper

class GameBot:
    def __init__(self, config_file="config.json"):
        """
        Инициализация игрового бота
        
        Args:
            config_file (str): Путь к файлу конфигурации
        """
        self.config = self.load_config(config_file)
        self.screen_capture = ScreenCapture()
        self.button_detector = ButtonDetector()
        self.key_mapper = KeyMapper()
        self.running = False
        
        # Настройка PyAutoGUI
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.1
        
    def load_config(self, config_file):
        """Загрузка конфигурации из JSON файла"""
        if os.path.exists(config_file):
            with open(config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # Создание конфигурации по умолчанию
            default_config = {
                "screenshot_region": None,  # None = весь экран
                "button_templates": {},
                "key_mappings": {},
                "detection_threshold": 0.8,
                "screenshot_interval": 0.1,
                "hotkey_start": "f6",
                "hotkey_stop": "f7",
                "hotkey_exit": "f8"
            }
            self.save_config(default_config, config_file)
            return default_config
    
    def save_config(self, config, config_file):
        """Сохранение конфигурации в JSON файл"""
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
    
    def start(self):
        """Запуск бота"""
        print("🎮 Игровой бот запущен!")
        print(f"Горячие клавиши:")
        print(f"  {self.config['hotkey_start']} - Запустить/остановить бота")
        print(f"  {self.config['hotkey_stop']} - Остановить бота")
        print(f"  {self.config['hotkey_exit']} - Выход")
        print("Нажмите F6 для запуска автоматического нажатия кнопок...")
        
        # Регистрация горячих клавиш
        keyboard.add_hotkey(self.config['hotkey_start'], self.toggle_bot)
        keyboard.add_hotkey(self.config['hotkey_stop'], self.stop_bot)
        keyboard.add_hotkey(self.config['hotkey_exit'], self.exit_bot)
        
        # Основной цикл
        try:
            while True:
                if self.running:
                    self.process_frame()
                time.sleep(0.01)
        except KeyboardInterrupt:
            self.exit_bot()
    
    def toggle_bot(self):
        """Переключение состояния бота"""
        self.running = not self.running
        status = "запущен" if self.running else "остановлен"
        print(f"🤖 Бот {status}")
    
    def stop_bot(self):
        """Остановка бота"""
        self.running = False
        print("⏹️ Бот остановлен")
    
    def exit_bot(self):
        """Выход из программы"""
        print("👋 Выход из программы...")
        exit()
    
    def process_frame(self):
        """Обработка одного кадра экрана"""
        try:
            # Захват экрана
            screenshot = self.screen_capture.capture(self.config['screenshot_region'])
            
            # Поиск кнопок
            detected_buttons = self.button_detector.detect_buttons(
                screenshot, 
                self.config['button_templates'],
                self.config['detection_threshold']
            )
            
            # Нажатие клавиш для найденных кнопок
            for button_name, position in detected_buttons:
                if button_name in self.config['key_mappings']:
                    key = self.config['key_mappings'][button_name]
                    self.key_mapper.press_key(key)
                    print(f"🎯 Найдена кнопка '{button_name}', нажата клавиша '{key}'")
            
            # Пауза между кадрами
            time.sleep(self.config['screenshot_interval'])
            
        except Exception as e:
            print(f"❌ Ошибка при обработке кадра: {e}")
    
    def calibrate_buttons(self):
        """Калибровка кнопок - создание шаблонов"""
        print("🔧 Режим калибровки кнопок")
        print("1. Нажмите 'c' для создания нового шаблона кнопки")
        print("2. Выделите область с кнопкой мышью")
        print("3. Введите название кнопки и клавишу для нажатия")
        print("4. Нажмите 'q' для выхода из калибровки")
        
        # Здесь будет код для калибровки
        # Пока что создадим простой пример
        self.create_button_template("attack", "space")
        self.create_button_template("jump", "w")
        self.create_button_template("crouch", "s")
    
    def create_button_template(self, button_name, key):
        """Создание шаблона кнопки"""
        print(f"Создание шаблона для кнопки '{button_name}'...")
        
        # Здесь должен быть код для выделения области экрана
        # Пока что создадим заглушку
        template_path = f"templates/{button_name}.png"
        
        if not os.path.exists("templates"):
            os.makedirs("templates")
        
        # Обновляем конфигурацию
        self.config['button_templates'][button_name] = template_path
        self.config['key_mappings'][button_name] = key
        self.save_config(self.config, "config.json")
        
        print(f"✅ Шаблон '{button_name}' создан и привязан к клавише '{key}'")

if __name__ == "__main__":
    bot = GameBot()
    bot.start() 