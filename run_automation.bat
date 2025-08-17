@echo off
echo ========================================
echo    Запуск автоматизации игровых действий
echo ========================================
echo.

REM Переход в директорию скрипта
cd /d "%~dp0"

REM Активация виртуального окружения
call venv\Scripts\activate.bat

REM Проверка установки numpy
python -c "import numpy; print('numpy версия:', numpy.__version__)" 2>nul
if errorlevel 1 (
    echo ❌ numpy не установлен или поврежден
    echo Запустите install_fixed.bat для исправления
    pause
    exit /b 1
)

REM Проверка установки opencv
python -c "import cv2; print('opencv версия:', cv2.__version__)" 2>nul
if errorlevel 1 (
    echo ❌ opencv не установлен или поврежден
    echo Запустите install_fixed.bat для исправления
    pause
    exit /b 1
)

echo ✅ Все зависимости установлены корректно
echo.
echo Запуск автоматизации...
python run_automation.py

echo.
echo Программа завершена
pause

