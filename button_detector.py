import cv2
import numpy as np
import os
from skimage.metrics import structural_similarity as ssim
from skimage.feature import match_template
import matplotlib.pyplot as plt

class ButtonDetector:
    def __init__(self):
        """Инициализация детектора кнопок"""
        self.templates = {}
        self.detection_methods = {
            'template_matching': self._template_matching,
            'feature_matching': self._feature_matching,
            'color_detection': self._color_detection,
            'contour_detection': self._contour_detection
        }
    
    def detect_buttons(self, screenshot, button_templates, threshold=0.8, method='template_matching'):
        """
        Обнаружение кнопок на скриншоте
        
        Args:
            screenshot (numpy.ndarray): Изображение экрана
            button_templates (dict): Словарь с путями к шаблонам кнопок
            threshold (float): Порог срабатывания (0.0 - 1.0)
            method (str): Метод обнаружения
        
        Returns:
            list: Список кортежей (название_кнопки, позиция)
        """
        detected_buttons = []
        
        if method not in self.detection_methods:
            print(f"Неизвестный метод обнаружения: {method}")
            return detected_buttons
        
        # Загрузка шаблонов
        self._load_templates(button_templates)
        
        # Обнаружение кнопок выбранным методом
        detection_func = self.detection_methods[method]
        
        for button_name, template in self.templates.items():
            positions = detection_func(screenshot, template, threshold)
            for pos in positions:
                detected_buttons.append((button_name, pos))
        
        return detected_buttons
    
    def _load_templates(self, button_templates):
        """Загрузка шаблонов кнопок"""
        self.templates.clear()
        
        for button_name, template_path in button_templates.items():
            if os.path.exists(template_path):
                template = cv2.imread(template_path)
                if template is not None:
                    self.templates[button_name] = template
                    print(f"Загружен шаблон: {button_name}")
                else:
                    print(f"Ошибка загрузки шаблона: {template_path}")
            else:
                print(f"Файл шаблона не найден: {template_path}")
    
    def _template_matching(self, screenshot, template, threshold):
        """
        Поиск кнопок методом сопоставления шаблонов
        
        Args:
            screenshot (numpy.ndarray): Изображение экрана
            template (numpy.ndarray): Шаблон кнопки
            threshold (float): Порог срабатывания
        
        Returns:
            list: Список позиций найденных кнопок
        """
        positions = []
        
        # Конвертация в оттенки серого для лучшего сопоставления
        gray_screenshot = cv2.cvtColor(screenshot, cv2.COLOR_BGR2GRAY)
        gray_template = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)
        
        # Сопоставление шаблона
        result = cv2.matchTemplate(gray_screenshot, gray_template, cv2.TM_CCOEFF_NORMED)
        
        # Поиск мест с высоким сходством
        locations = np.where(result >= threshold)
        
        for pt in zip(*locations[::-1]):  # Переключение координат (x, y)
            # Проверка на дублирование (близкие позиции)
            is_duplicate = False
            for existing_pos in positions:
                if self._is_close_position(pt, existing_pos, 20):
                    is_duplicate = True
                    break
            
            if not is_duplicate:
                positions.append(pt)
        
        return positions
    
    def _feature_matching(self, screenshot, template, threshold):
        """
        Поиск кнопок методом сопоставления признаков
        
        Args:
            screenshot (numpy.ndarray): Изображение экрана
            template (numpy.ndarray): Шаблон кнопки
            threshold (float): Порог срабатывания
        
        Returns:
            list: Список позиций найденных кнопок
        """
        positions = []
        
        # Инициализация детектора признаков
        orb = cv2.ORB_create()
        
        # Поиск ключевых точек
        kp1, des1 = orb.detectAndCompute(template, None)
        kp2, des2 = orb.detectAndCompute(screenshot, None)
        
        if des1 is None or des2 is None:
            return positions
        
        # Сопоставление признаков
        bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
        matches = bf.match(des1, des2)
        
        # Фильтрация хороших совпадений
        good_matches = [m for m in matches if m.distance < 50]
        
        if len(good_matches) >= threshold * len(matches):
            # Вычисление центра найденной области
            src_pts = np.float32([kp1[m.queryIdx].pt for m in good_matches]).reshape(-1, 1, 2)
            dst_pts = np.float32([kp2[m.trainIdx].pt for m in good_matches]).reshape(-1, 1, 2)
            
            if len(src_pts) >= 4:
                # Вычисление гомографии
                M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
                
                if M is not None:
                    # Получение размеров шаблона
                    h, w = template.shape[:2]
                    
                    # Точки углов шаблона
                    pts = np.float32([[0, 0], [0, h-1], [w-1, h-1], [w-1, 0]]).reshape(-1, 1, 2)
                    
                    # Трансформация точек
                    dst = cv2.perspectiveTransform(pts, M)
                    
                    # Вычисление центра
                    center_x = int(np.mean(dst[:, 0, 0]))
                    center_y = int(np.mean(dst[:, 0, 1]))
                    
                    positions.append((center_x, center_y))
        
        return positions
    
    def _color_detection(self, screenshot, template, threshold):
        """
        Поиск кнопок по цвету (простой метод)
        
        Args:
            screenshot (numpy.ndarray): Изображение экрана
            template (numpy.ndarray): Шаблон кнопки (не используется в этом методе)
            threshold (float): Порог срабатывания
        
        Returns:
            list: Список позиций найденных кнопок
        """
        positions = []
        
        # Конвертация в HSV для лучшего распознавания цветов
        hsv = cv2.cvtColor(screenshot, cv2.COLOR_BGR2HSV)
        
        # Определение цветовых диапазонов для кнопок
        # Красные кнопки
        lower_red1 = np.array([0, 50, 50])
        upper_red1 = np.array([10, 255, 255])
        lower_red2 = np.array([170, 50, 50])
        upper_red2 = np.array([180, 255, 255])
        
        # Зеленые кнопки
        lower_green = np.array([40, 50, 50])
        upper_green = np.array([80, 255, 255])
        
        # Синие кнопки
        lower_blue = np.array([100, 50, 50])
        upper_blue = np.array([130, 255, 255])
        
        # Создание масок для каждого цвета
        masks = []
        masks.append(cv2.inRange(hsv, lower_red1, upper_red1))
        masks.append(cv2.inRange(hsv, lower_red2, upper_red2))
        masks.append(cv2.inRange(hsv, lower_green, upper_green))
        masks.append(cv2.inRange(hsv, lower_blue, upper_blue))
        
        # Объединение масок
        combined_mask = sum(masks)
        
        # Поиск контуров
        contours, _ = cv2.findContours(combined_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > 100:  # Минимальная площадь кнопки
                M = cv2.moments(contour)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    positions.append((cx, cy))
        
        return positions
    
    def _contour_detection(self, screenshot, template, threshold):
        """
        Поиск кнопок по контурам
        
        Args:
            screenshot (numpy.ndarray): Изображение экрана
            template (numpy.ndarray): Шаблон кнопки (не используется в этом методе)
            threshold (float): Порог срабатывания
        
        Returns:
            list: Список позиций найденных кнопок
        """
        positions = []
        
        # Конвертация в оттенки серого
        gray = cv2.cvtColor(screenshot, cv2.COLOR_BGR2GRAY)
        
        # Размытие для уменьшения шума
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        
        # Применение адаптивного порога
        thresh = cv2.adaptiveThreshold(blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                     cv2.THRESH_BINARY_INV, 11, 2)
        
        # Поиск контуров
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > 200:  # Минимальная площадь
                # Аппроксимация контура
                epsilon = 0.02 * cv2.arcLength(contour, True)
                approx = cv2.approxPolyDP(contour, epsilon, True)
                
                # Проверка на прямоугольную форму (кнопка)
                if len(approx) == 4:
                    # Вычисление центра
                    M = cv2.moments(contour)
                    if M["m00"] != 0:
                        cx = int(M["m10"] / M["m00"])
                        cy = int(M["m01"] / M["m00"])
                        positions.append((cx, cy))
        
        return positions
    
    def _is_close_position(self, pos1, pos2, distance_threshold=20):
        """Проверка близости двух позиций"""
        return np.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2) < distance_threshold
    
    def create_template_from_region(self, screenshot, region, template_name):
        """
        Создание шаблона из области скриншота
        
        Args:
            screenshot (numpy.ndarray): Изображение экрана
            region (tuple): Область (x, y, width, height)
            template_name (str): Имя шаблона
        
        Returns:
            bool: Успешность создания шаблона
        """
        try:
            x, y, width, height = region
            template = screenshot[y:y+height, x:x+width]
            
            # Сохранение шаблона
            if not os.path.exists("templates"):
                os.makedirs("templates")
            
            template_path = f"templates/{template_name}.png"
            cv2.imwrite(template_path, template)
            
            # Добавление в загруженные шаблоны
            self.templates[template_name] = template
            
            print(f"Шаблон '{template_name}' создан: {template_path}")
            return True
            
        except Exception as e:
            print(f"Ошибка при создании шаблона: {e}")
            return False
    
    def visualize_detection(self, screenshot, detected_buttons, save_path=None):
        """
        Визуализация результатов обнаружения
        
        Args:
            screenshot (numpy.ndarray): Исходное изображение
            detected_buttons (list): Список обнаруженных кнопок
            save_path (str): Путь для сохранения результата
        """
        result_image = screenshot.copy()
        
        for button_name, position in detected_buttons:
            x, y = position
            
            # Рисуем прямоугольник вокруг кнопки
            cv2.rectangle(result_image, (x-20, y-20), (x+20, y+20), (0, 255, 0), 2)
            
            # Добавляем текст с названием кнопки
            cv2.putText(result_image, button_name, (x-15, y-25), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        if save_path:
            cv2.imwrite(save_path, result_image)
            print(f"Результат сохранен: {save_path}")
        
        return result_image 