"""
ProStroy loyihasini mukammal holatga keltirish uchun skript.
Ishlatish (loyiha papkasida):
    python setup_fix.py
"""
import os
import sys
import django

# Django o'rnatish
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from shop.models import Category, Product

print("=" * 60)
print("🔧 ProStroy loyihasi tekshirish va tuzatish")
print("=" * 60)

# 1. Kategoriyalar tekshiruvi
cats = Category.objects.all()
print(f"\n📂 Kategoriyalar: {cats.count()} ta")
for c in cats:
    prod_count = c.products.filter(is_available=True).count()
    no_image = c.products.filter(is_available=True, image='').count()
    print(f"   {'✅' if prod_count > 0 else '❌'} {c.name}: {prod_count} ta mahsulot | {no_image} ta rasmsiz")

# 2. Mahsulotlar tekshiruvi
total = Product.objects.count()
with_image = Product.objects.exclude(image='').count()
without_image = Product.objects.filter(image='').count()

print(f"\n📦 Mahsulotlar: {total} ta")
print(f"   ✅ Rasmi bor: {with_image} ta")
print(f"   ❌ Rasmsiz  : {without_image} ta")

# 3. Muammo bo'lsa
if total == 0:
    print("\n⚠️  Ma'lumotlar bazasida mahsulot yo'q!")
    print("   Quyidagi buyruqni ishga tushiring:")
    print("   python manage.py load_sample_data")
elif without_image > 0:
    print(f"\n⚠️  {without_image} ta mahsulot rasmsiz!")
    print("   Quyidagi buyruqni ishga tushiring:")
    print("   python manage.py assign_product_images")
else:
    print("\n✅ Barcha mahsulotlar rasmi bor.")

print("\n" + "=" * 60)
print("📋 KERAKLI BUYRUQLAR (agar muammo bo'lsa):")
print("=" * 60)
print("1. Ma'lumot yuklash:")
print("   python manage.py load_sample_data")
print("\n2. Rasmlarni biriktirish:")
print("   python manage.py assign_product_images")
print("\n3. Superuser yaratish (agar yo'q bo'lsa):")
print("   python manage.py createsuperuser")
print("   username: admin_prostroy")
print("   password: Qwerty12345")
print("\n4. Serverni ishga tushirish:")
print("   python manage.py runserver")
print("=" * 60)
