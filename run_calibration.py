#!/usr/bin/env python3
"""
Скрипт для запуска инструмента калибровки
"""

import sys
import os

# Добавляем текущую директорию в путь для импорта
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from calibration_tool import CalibrationTool
    
    print("🎮 Запуск инструмента калибровки игрового бота")
    print("=" * 60)
    
    # Создание и запуск инструмента калибровки
    tool = CalibrationTool()
    tool.start_calibration()
    
except ImportError as e:
    print(f"❌ Ошибка импорта: {e}")
    print("Убедитесь, что все зависимости установлены:")
    print("pip install -r requirements.txt")
    sys.exit(1)
    
except Exception as e:
    print(f"❌ Ошибка запуска: {e}")
    sys.exit(1) 