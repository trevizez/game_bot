@echo off
echo Настройка координат кнопки Boy.png
echo ====================================
echo.

REM Проверка наличия виртуального окружения
if exist "venv\Scripts\activate.bat" (
    echo Активация виртуального окружения...
    call venv\Scripts\activate.bat
) else (
    echo Виртуальное окружение не найдено. Установка зависимостей...
    pip install pyautogui
)

echo.
echo Запуск настройки координат...
python configure_boy_coords.py

echo.
echo Настройка завершена. Нажмите любую клавишу для выхода...
pause >nul
