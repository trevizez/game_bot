@echo off
echo Автоматизация рейдов
echo ===================
echo.

REM Проверка наличия виртуального окружения
if exist "venv\Scripts\activate.bat" (
    echo Активация виртуального окружения...
    call venv\Scripts\activate.bat
) else (
    echo Виртуальное окружение не найдено. Установка зависимостей...
    pip install pyautogui opencv-python numpy keyboard
)

echo.
echo Запуск автоматизации рейдов...
python run_rally.py

echo.
echo Программа завершена. Нажмите любую клавишу для выхода...
pause >nul
