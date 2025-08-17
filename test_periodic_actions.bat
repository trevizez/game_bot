@echo off
echo Тестовая автоматизация с периодическими действиями
echo ===================================================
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
echo ⚠️ ВНИМАНИЕ: Это ТЕСТОВАЯ версия с интервалом 30 секунд!
echo.
echo Запуск тестовой автоматизации...
python test_periodic_actions.py

echo.
echo Тест завершен. Нажмите любую клавишу для выхода...
pause >nul
