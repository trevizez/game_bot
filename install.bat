@echo off
echo ========================================
echo    Установка игрового бота
echo ========================================
echo.

REM Проверка наличия Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ОШИБКА: Python не найден!
    echo Пожалуйста, установите Python 3.8+ с сайта python.org
    echo.
    pause
    exit /b 1
)

echo Python найден. Установка зависимостей...
echo.

REM Установка зависимостей
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ОШИБКА: Не удалось установить зависимости!
    echo Попробуйте запустить от имени администратора
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo    Установка завершена успешно!
echo ========================================
echo.
echo Для запуска калибровки введите:
echo   python run_calibration.py
echo.
echo Для запуска бота введите:
echo   python run_bot.py
echo.
echo Для просмотра примеров введите:
echo   python example_usage.py
echo.
pause 