@echo off
chcp 65001 > nul
echo.
echo ========================================
echo    ProStroy Loyiha Tuzatish Skripti
echo ========================================
echo.

cd /d "%~dp0"

echo [1/4] Ma'lumotlar bazasi tekshirilmoqda...
python manage.py check
if %errorlevel% neq 0 (
    echo XATO: Django tekshiruvi muvaffaqiyatsiz!
    pause
    exit /b 1
)

echo.
echo [2/4] Migratsiyalar qo'llanilmoqda...
python manage.py migrate --run-syncdb

echo.
echo [3/4] Namuna ma'lumotlar yuklanmoqda (kategoriyalar + mahsulotlar)...
python manage.py load_sample_data

echo.
echo [4/4] Mahsulot rasmlari biriktirilmoqda...
python manage.py assign_product_images

echo.
echo ========================================
echo  Superuser tekshirish (admin_prostroy)
echo ========================================
python -c "
import django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()
from django.contrib.auth.models import User
if not User.objects.filter(username='admin_prostroy').exists():
    User.objects.create_superuser('admin_prostroy', 'admin@prostroy.uz', 'Qwerty12345')
    print('✅ Superuser yaratildi: admin_prostroy / Qwerty12345')
else:
    print('✅ Superuser allaqachon mavjud: admin_prostroy')
"

echo.
echo ========================================
echo  ✅ Barcha tuzatishlar qo'llandi!
echo ========================================
echo.
echo  Serverni ishga tushirish:
echo    python manage.py runserver
echo.
echo  Admin panel:
echo    http://127.0.0.1:8000/admin/
echo    Login: admin_prostroy
echo    Parol: Qwerty12345
echo.
pause
