@echo off
echo ========================================
echo    Установка исправленных зависимостей
echo ========================================
echo.

REM Активация виртуального окружения
call venv\Scripts\activate.bat

REM Обновление pip и setuptools
echo Обновление pip и setuptools...
python -m pip install --upgrade pip setuptools wheel

REM Удаление старых версий numpy и opencv
echo Удаление старых версий...
pip uninstall numpy opencv-python -y

REM Установка совместимых версий
echo Установка совместимых версий...
pip install numpy==1.26.4
pip install opencv-python==4.9.0.80

REM Установка остальных зависимостей
echo Установка остальных зависимостей...
pip install -r requirements.txt

echo.
echo ========================================
echo    Установка завершена!
echo ========================================
echo.
pause
