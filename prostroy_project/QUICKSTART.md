# 🚀 ProStroy - Tezkor Ishga Tushirish

> **Yangilangan versiya** — Barcha kamchiliklar bartaraf etildi (2025)

## PyCharm da ochish

1. **PyCharm**ni oching
2. **File → Open** → `prostroy_project` papkasini tanlang
3. PyCharm virtual environment yaratishni so'rasa - rozi bo'ling

---

## Windows uchun (CMD yoki Terminal):

```bash
# 1. Virtual environment yaratish
python -m venv venv

# 2. Aktivlashtirish
venv\Scripts\activate

# 3. Kutubxonalar o'rnatish
pip install -r requirements.txt

# 4. Ma'lumotlar bazasi yaratish
python manage.py migrate

# 5. Superuser yaratish
python manage.py createsuperuser
# Username: admin
# Email: admin@prostroy.uz
# Password: admin123

# 6. Namuna ma'lumotlarni yuklash
python manage.py load_sample_data

# 7. Serverni ishga tushirish
python manage.py runserver
```

## Linux/Mac uchun:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py createsuperuser
python3 manage.py load_sample_data
python3 manage.py runserver
```

---

## Brauzerda ochish

| Sahifa | URL |
|--------|-----|
| 🏠 Bosh sahifa | http://127.0.0.1:8000/ |
| 🛍️ Mahsulotlar | http://127.0.0.1:8000/mahsulotlar/ |
| 🛒 Savat | http://127.0.0.1:8000/savat/ |
| 🔧 Admin panel | http://127.0.0.1:8000/admin/ |
| 👤 Kirish | http://127.0.0.1:8000/kirish/ |
| ✍️ Ro'yxat | http://127.0.0.1:8000/royxatdan-otish/ |

---

## Admin panelda nima qilish mumkin?

1. ✅ **Kategoriyalar** qo'shish/tahrirlash
2. ✅ **Mahsulotlar** qo'shish (rasm bilan)
3. ✅ **Buyurtmalar** holati o'zgartirish
4. ✅ **Sharhlar** ko'rish
5. ✅ **Obunachilar** boshqarish
6. ✅ **Bannerlar** qo'shish

---

## Loyiha tuzilmasi

```
prostroy_project/
├── config/                 # Django sozlamalari
│   ├── settings.py         # Asosiy sozlamalar
│   ├── urls.py             # URL marshrutlash
│   └── wsgi.py
├── shop/                   # Asosiy ilova
│   ├── models.py           # Ma'lumot modellari
│   ├── views.py            # Ko'rinish funksiyalari
│   ├── urls.py             # URL yo'llari
│   ├── forms.py            # Formalar
│   ├── admin.py            # Admin sozlamalari
│   ├── context_processors.py
│   └── management/
│       └── commands/
│           └── load_sample_data.py
├── templates/              # HTML shablonlar
│   ├── base.html           # Asosiy shablon
│   ├── registration/
│   │   ├── login.html
│   │   └── register.html
│   └── shop/
│       ├── home.html
│       ├── product_list.html
│       ├── product_detail.html
│       ├── category_detail.html
│       ├── cart.html
│       ├── checkout.html
│       ├── order_success.html
│       ├── my_orders.html
│       ├── about.html
│       ├── contact.html
│       ├── search_results.html
│       └── partials/
│           └── product_card.html
├── static/
│   ├── css/style.css       # Asosiy CSS
│   └── js/main.js          # JavaScript
├── media/                  # Yuklangan fayllar
├── .env                    # Muhit o'zgaruvchilari
├── manage.py
├── requirements.txt
└── QUICKSTART.md
```

---

## Muammolar va yechimlar

### Port band bo'lsa:
```bash
python manage.py runserver 8080
```

### Django topilmasa:
```bash
pip install django
```

### Pillow topilmasa:
```bash
pip install pillow
```

### Decouple topilmasa:
```bash
pip install python-decouple
```

### Migratsiya xatosi:
```bash
python manage.py makemigrations shop
python manage.py migrate
```

---

**Muvaffaqiyatlar! 🎉 Savollar bo'lsa admin paneliga kiring: http://127.0.0.1:8000/admin/**
