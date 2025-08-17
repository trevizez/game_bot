import cv2
import numpy as np
import mss
import pyautogui
from PIL import Image
import time

class ScreenCapture:
    def __init__(self):
        """Инициализация модуля захвата экрана"""
        self.sct = mss.mss()
        self.last_capture_time = 0
        self.capture_interval = 0.01  # Минимальный интервал между захватами
        
    def capture(self, region=None):
        """
        Захват экрана или области экрана
        
        Args:
            region (dict): Область для захвата в формате {'left': x, 'top': y, 'width': w, 'height': h}
                          Если None, захватывается весь экран
        
        Returns:
            numpy.ndarray: Изображение в формате BGR
        """
        current_time = time.time()
        
        # Ограничение частоты захвата для производительности
        if current_time - self.last_capture_time < self.capture_interval:
            time.sleep(self.capture_interval - (current_time - self.last_capture_time))
        
        try:
            if region is None:
                # Захват всего экрана
                screenshot = self.sct.grab(self.sct.monitors[1])  # Основной монитор
            else:
                # Захват определенной области
                screenshot = self.sct.grab(region)
            
            # Конвертация в numpy array
            img_array = np.array(screenshot)
            
            # Конвертация из BGRA в BGR (удаление альфа-канала)
            if img_array.shape[2] == 4:
                img_array = cv2.cvtColor(img_array, cv2.COLOR_BGRA2BGR)
            
            self.last_capture_time = time.time()
            return img_array
            
        except Exception as e:
            print(f"Ошибка при захвате экрана: {e}")
            return None
    
    def capture_region(self, x, y, width, height):
        """
        Захват определенной области экрана
        
        Args:
            x, y (int): Координаты левого верхнего угла
            width, height (int): Размеры области
        
        Returns:
            numpy.ndarray: Изображение области
        """
        region = {'left': x, 'top': y, 'width': width, 'height': height}
        return self.capture(region)
    
    def get_screen_size(self):
        """Получение размера экрана"""
        return pyautogui.size()
    
    def capture_with_cursor(self, region=None):
        """
        Захват экрана с отображением курсора
        
        Args:
            region (dict): Область для захвата
        
        Returns:
            numpy.ndarray: Изображение с курсором
        """
        # Захват экрана
        screenshot = self.capture(region)
        if screenshot is None:
            return None
        
        # Получение позиции курсора
        cursor_x, cursor_y = pyautogui.position()
        
        # Если указана область, корректируем координаты курсора
        if region:
            cursor_x -= region['left']
            cursor_y -= region['top']
        
        # Рисуем курсор на изображении
        if 0 <= cursor_x < screenshot.shape[1] and 0 <= cursor_y < screenshot.shape[0]:
            cv2.circle(screenshot, (cursor_x, cursor_y), 5, (0, 255, 0), 2)
            cv2.circle(screenshot, (cursor_x, cursor_y), 1, (0, 255, 0), -1)
        
        return screenshot
    
    def save_screenshot(self, filename, region=None):
        """
        Сохранение скриншота в файл
        
        Args:
            filename (str): Имя файла для сохранения
            region (dict): Область для захвата
        """
        screenshot = self.capture(region)
        if screenshot is not None:
            cv2.imwrite(filename, screenshot)
            print(f"Скриншот сохранен: {filename}")
        else:
            print("Ошибка при создании скриншота")
    
    def __del__(self):
        """Очистка ресурсов"""
        if hasattr(self, 'sct'):
            self.sct.close() 