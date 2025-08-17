@echo off
echo Тестер поиска кнопки BOAT
echo =========================
echo.

REM Проверка наличия виртуального окружения
if exist "venv\Scripts\activate.bat" (
    echo Активация виртуального окружения...
    call venv\Scripts\activate.bat
) else (
    echo Виртуальное окружение не найдено. Установка зависимостей...
    pip install pyautogui opencv-python numpy
)

echo.
echo Запуск тестера поиска BOAT...
python test_boat_search.py

echo.
echo Тест завершен. Нажмите любую клавишу для выхода...
pause >nul
