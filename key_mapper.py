import pyautogui
import keyboard
import time
import threading
from typing import Dict, List, Optional

class KeyMapper:
    def __init__(self):
        """Инициализация модуля эмуляции клавиш"""
        self.pressed_keys = set()
        self.key_cooldowns = {}
        self.default_cooldown = 0.1  # Секунды между нажатиями одной клавиши
        self.key_combinations = {}
        self.macro_sequences = {}
        
        # Словарь для перевода названий клавиш
        self.key_translations = {
            'пробел': 'space',
            'стрелка_вверх': 'up',
            'стрелка_вниз': 'down',
            'стрелка_влево': 'left',
            'стрелка_вправо': 'right',
            'enter': 'enter',
            'escape': 'esc',
            'tab': 'tab',
            'shift': 'shift',
            'ctrl': 'ctrl',
            'alt': 'alt',
            'backspace': 'backspace',
            'delete': 'delete',
            'home': 'home',
            'end': 'end',
            'pageup': 'pageup',
            'pagedown': 'pagedown',
            'insert': 'insert',
            'f1': 'f1', 'f2': 'f2', 'f3': 'f3', 'f4': 'f4',
            'f5': 'f5', 'f6': 'f6', 'f7': 'f7', 'f8': 'f8',
            'f9': 'f9', 'f10': 'f10', 'f11': 'f11', 'f12': 'f12'
        }
    
    def press_key(self, key: str, duration: float = 0.05, cooldown: Optional[float] = None):
        """
        Нажатие клавиши
        
        Args:
            key (str): Клавиша для нажатия
            duration (float): Длительность нажатия в секундах
            cooldown (float): Время ожидания между нажатиями
        """
        # Перевод названия клавиши
        key = self._translate_key(key.lower())
        
        # Проверка кулдауна
        if self._is_on_cooldown(key, cooldown):
            return False
        
        try:
            # Нажатие клавиши
            pyautogui.keyDown(key)
            time.sleep(duration)
            pyautogui.keyUp(key)
            
            # Установка кулдауна
            self._set_cooldown(key, cooldown)
            
            print(f"⌨️ Нажата клавиша: {key}")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка при нажатии клавиши '{key}': {e}")
            return False
    
    def press_keys_simultaneously(self, keys: List[str], duration: float = 0.05):
        """
        Одновременное нажатие нескольких клавиш
        
        Args:
            keys (List[str]): Список клавиш
            duration (float): Длительность нажатия
        """
        try:
            # Перевод названий клавиш
            translated_keys = [self._translate_key(key.lower()) for key in keys]
            
            # Одновременное нажатие
            pyautogui.hotkey(*translated_keys)
            
            print(f"⌨️ Одновременно нажаты клавиши: {', '.join(translated_keys)}")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка при одновременном нажатии клавиш: {e}")
            return False
    
    def click_mouse(self, x: int, y: int, button: str = 'left', clicks: int = 1):
        """
        Клик мышью
        
        Args:
            x, y (int): Координаты клика
            button (str): Кнопка мыши ('left', 'right', 'middle')
            clicks (int): Количество кликов
        """
        try:
            pyautogui.click(x, y, clicks=clicks, button=button)
            print(f"🖱️ Клик мышью: ({x}, {y}) кнопкой {button}")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка при клике мышью: {e}")
            return False
    
    def move_mouse(self, x: int, y: int, duration: float = 0.5):
        """
        Перемещение мыши
        
        Args:
            x, y (int): Целевые координаты
            duration (float): Длительность перемещения
        """
        try:
            pyautogui.moveTo(x, y, duration=duration)
            print(f"🖱️ Перемещение мыши: ({x}, {y})")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка при перемещении мыши: {e}")
            return False
    
    def drag_mouse(self, start_x: int, start_y: int, end_x: int, end_y: int, duration: float = 1.0):
        """
        Перетаскивание мышью
        
        Args:
            start_x, start_y (int): Начальные координаты
            end_x, end_y (int): Конечные координаты
            duration (float): Длительность перетаскивания
        """
        try:
            pyautogui.drag(end_x - start_x, end_y - start_y, duration=duration)
            print(f"🖱️ Перетаскивание: ({start_x}, {start_y}) -> ({end_x}, {end_y})")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка при перетаскивании: {e}")
            return False
    
    def type_text(self, text: str, interval: float = 0.1):
        """
        Печать текста
        
        Args:
            text (str): Текст для печати
            interval (float): Интервал между символами
        """
        try:
            pyautogui.typewrite(text, interval=interval)
            print(f"⌨️ Напечатан текст: {text}")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка при печати текста: {e}")
            return False
    
    def add_key_combination(self, name: str, keys: List[str]):
        """
        Добавление комбинации клавиш
        
        Args:
            name (str): Название комбинации
            keys (List[str]): Список клавиш
        """
        self.key_combinations[name] = keys
        print(f"✅ Добавлена комбинация клавиш '{name}': {', '.join(keys)}")
    
    def press_key_combination(self, name: str):
        """
        Нажатие комбинации клавиш
        
        Args:
            name (str): Название комбинации
        """
        if name in self.key_combinations:
            return self.press_keys_simultaneously(self.key_combinations[name])
        else:
            print(f"❌ Комбинация клавиш '{name}' не найдена")
            return False
    
    def add_macro_sequence(self, name: str, sequence: List[Dict]):
        """
        Добавление макро-последовательности
        
        Args:
            name (str): Название макро
            sequence (List[Dict]): Последовательность действий
        """
        self.macro_sequences[name] = sequence
        print(f"✅ Добавлено макро '{name}' с {len(sequence)} действиями")
    
    def execute_macro(self, name: str):
        """
        Выполнение макро-последовательности
        
        Args:
            name (str): Название макро
        """
        if name not in self.macro_sequences:
            print(f"❌ Макро '{name}' не найдено")
            return False
        
        sequence = self.macro_sequences[name]
        
        try:
            for action in sequence:
                action_type = action.get('type')
                
                if action_type == 'key_press':
                    self.press_key(action['key'], action.get('duration', 0.05))
                
                elif action_type == 'mouse_click':
                    self.click_mouse(action['x'], action['y'], action.get('button', 'left'))
                
                elif action_type == 'mouse_move':
                    self.move_mouse(action['x'], action['y'], action.get('duration', 0.5))
                
                elif action_type == 'delay':
                    time.sleep(action['duration'])
                
                else:
                    print(f"⚠️ Неизвестный тип действия: {action_type}")
            
            print(f"✅ Макро '{name}' выполнено")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка при выполнении макро '{name}': {e}")
            return False
    
    def _translate_key(self, key: str) -> str:
        """Перевод названия клавиши"""
        return self.key_translations.get(key, key)
    
    def _is_on_cooldown(self, key: str, cooldown: Optional[float] = None) -> bool:
        """Проверка кулдауна для клавиши"""
        if key not in self.key_cooldowns:
            return False
        
        current_time = time.time()
        last_press_time = self.key_cooldowns[key]
        cooldown_time = cooldown if cooldown is not None else self.default_cooldown
        
        return current_time - last_press_time < cooldown_time
    
    def _set_cooldown(self, key: str, cooldown: Optional[float] = None):
        """Установка кулдауна для клавиши"""
        self.key_cooldowns[key] = time.time()
    
    def get_mouse_position(self) -> tuple:
        """Получение текущей позиции мыши"""
        return pyautogui.position()
    
    def get_screen_size(self) -> tuple:
        """Получение размера экрана"""
        return pyautogui.size()
    
    def is_key_pressed(self, key: str) -> bool:
        """Проверка, нажата ли клавиша"""
        return keyboard.is_pressed(self._translate_key(key))
    
    def wait_for_key(self, key: str, timeout: Optional[float] = None):
        """
        Ожидание нажатия клавиши
        
        Args:
            key (str): Клавиша для ожидания
            timeout (float): Таймаут в секундах
        """
        try:
            keyboard.wait(self._translate_key(key), timeout=timeout)
            return True
        except Exception as e:
            print(f"❌ Ошибка при ожидании клавиши '{key}': {e}")
            return False
    
    def create_game_profile(self, name: str, key_mappings: Dict[str, str]):
        """
        Создание профиля для игры
        
        Args:
            name (str): Название профиля
            key_mappings (Dict[str, str]): Словарь соответствий кнопок и клавиш
        """
        profile = {
            'name': name,
            'key_mappings': key_mappings,
            'key_combinations': {},
            'macro_sequences': {}
        }
        
        # Сохранение профиля в файл
        import json
        profile_file = f"profiles/{name}.json"
        
        if not os.path.exists("profiles"):
            os.makedirs("profiles")
        
        with open(profile_file, 'w', encoding='utf-8') as f:
            json.dump(profile, f, indent=4, ensure_ascii=False)
        
        print(f"✅ Профиль '{name}' создан: {profile_file}")
        return profile_file
    
    def load_game_profile(self, name: str):
        """
        Загрузка профиля игры
        
        Args:
            name (str): Название профиля
        """
        import json
        import os
        
        profile_file = f"profiles/{name}.json"
        
        if not os.path.exists(profile_file):
            print(f"❌ Профиль '{name}' не найден")
            return None
        
        try:
            with open(profile_file, 'r', encoding='utf-8') as f:
                profile = json.load(f)
            
            # Загрузка настроек профиля
            self.key_mappings = profile.get('key_mappings', {})
            self.key_combinations = profile.get('key_combinations', {})
            self.macro_sequences = profile.get('macro_sequences', {})
            
            print(f"✅ Профиль '{name}' загружен")
            return profile
            
        except Exception as e:
            print(f"❌ Ошибка при загрузке профиля '{name}': {e}")
            return None 