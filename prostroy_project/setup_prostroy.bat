@echo off
chcp 65001 > nul
title ProStroy — Loyihani sozlash

echo.
echo ╔══════════════════════════════════════════════════╗
echo ║        ProStroy — Loyihani sozlash               ║
echo ╚══════════════════════════════════════════════════╝
echo.

:: Python virtual environment mavjudmi?
if exist "venv\Scripts\activate.bat" (
    echo [1/7] Virtual environment faollashtirilmoqda...
    call venv\Scripts\activate.bat
) else (
    echo [1/7] Tizim Python ishlatilmoqda...
)

echo.
echo [2/7] Kutubxonalar o'rnatilmoqda...
pip install -r requirements.txt -q
if errorlevel 1 (
    echo XATO: pip install muvaffaqiyatsiz!
    pause
    exit /b 1
)

echo.
echo [3/7] Migratsiyalar yaratilmoqda...
python manage.py makemigrations --verbosity=0 2>nul
python manage.py migrate --verbosity=1

echo.
echo [4/7] Barcha eski mahsulotlar o'chirilmoqda va yangilari yuklanmoqda...
python manage.py load_sample_data --reset

echo.
echo [5/7] Rasmlar mahsulotlarga biriktirilmoqda...
python manage.py assign_product_images

echo.
echo [6/7] Static fayllar yig'ilmoqda...
python manage.py collectstatic --noinput --verbosity=0 2>nul

echo.
echo [7/7] Superuser mavjudligini tekshirish...
python manage.py shell -c "from django.contrib.auth.models import User; u=User.objects.filter(is_superuser=True).first(); print('Superuser mavjud: ' + (u.username if u else 'YOQ'))"

echo.
echo ╔══════════════════════════════════════════════════╗
echo ║   ✅ Tayyor! Serverni ishga tushirish uchun:     ║
echo ║      python manage.py runserver                  ║
echo ║                                                  ║
echo ║   🌐 Sayt:  http://127.0.0.1:8000               ║
echo ║   🔧 Admin: http://127.0.0.1:8000/admin         ║
echo ╚══════════════════════════════════════════════════╝
echo.

set /p START_SERVER=Serverni hozir ishga tushirasizmi? (Y/n): 
if /i "%START_SERVER%"=="n" goto :end
if /i "%START_SERVER%"=="N" goto :end

echo.
echo 🚀 Server ishga tushirilmoqda: http://127.0.0.1:8000
echo    To'xtatish uchun: Ctrl+C
echo.
python manage.py runserver

:end
echo.
echo Chiqildi.
pause
