from pathlib import Path
from decouple import config

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = config('SECRET_KEY', default='django-insecure-change-me-in-production-prostroy-2025')
DEBUG = config('DEBUG', default=True, cast=bool)

ALLOWED_HOSTS = config(
    'ALLOWED_HOSTS',
    default='127.0.0.1,localhost'
).split(',')

INSTALLED_APPS = [
    'jazzmin',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'shop',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'shop.context_processors.cart_count',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

# ── Database ──────────────────────────────────────────────────────────────────
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# ── Auth ──────────────────────────────────────────────────────────────────────
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'

# ── Localization ──────────────────────────────────────────────────────────────
LANGUAGE_CODE = 'uz'
TIME_ZONE = 'Asia/Tashkent'
USE_I18N = True
USE_TZ = True

# ── Static & Media ────────────────────────────────────────────────────────────
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ── Jazzmin Admin Dizayn ─────────────────────────────────────────────────────
JAZZMIN_SETTINGS = {
    # ── Sarlavha va logotip ────────────────────────────────────────────────────
    'site_title': 'ProStroy Admin',
    'site_header': '⚒️ ProStroy',
    'site_brand': '⚒️ ProStroy',
    'welcome_sign': 'ProStroy Boshqaruv Paneliga Xush Kelibsiz!',
    'copyright': 'ProStroy © 2025',

    # ── Login sahifa logotipi (ixtiyoriy) ──────────────────────────────────────
    # 'site_logo': 'shop/img/logo.png',
    # 'login_logo': 'shop/img/logo.png',
    # 'site_icon': 'shop/img/favicon.ico',

    # ── Qidiruv ────────────────────────────────────────────────────────────────
    'search_model': ['shop.Product', 'shop.Order'],

    # ── Foydalanuvchi menyusi ──────────────────────────────────────────────────
    'user_avatar': None,

    # ── Yuqori menyu havolalari ────────────────────────────────────────────────
    'topmenu_links': [
        {'name': '🏠 Sayt', 'url': '/', 'new_window': True},
        {'name': '📦 Mahsulotlar', 'model': 'shop.Product'},
        {'name': '🛒 Buyurtmalar', 'model': 'shop.Order'},
    ],

    # ── Foydalanuvchi dropdown menyusi ─────────────────────────────────────────
    'usermenu_links': [
        {'name': '🌐 Saytga o\'tish', 'url': '/', 'new_window': True},
        {'model': 'auth.user'},
    ],

    # ── Yon menyu ─────────────────────────────────────────────────────────────
    'show_sidebar': True,
    'navigation_expanded': True,

    # ── Yon menyu ikonkalari (Bootstrap Icons) ─────────────────────────────────
    'icons': {
        'auth': 'fas fa-users-cog',
        'auth.user': 'fas fa-user',
        'auth.Group': 'fas fa-users',
        'shop.Category': 'fas fa-th-large',
        'shop.Product': 'fas fa-boxes',
        'shop.Order': 'fas fa-shopping-cart',
        'shop.OrderItem': 'fas fa-list',
        'shop.Cart': 'fas fa-shopping-basket',
        'shop.CartItem': 'fas fa-tag',
        'shop.Review': 'fas fa-star',
        'shop.Wishlist': 'fas fa-heart',
        'shop.Coupon': 'fas fa-ticket-alt',
        'shop.Newsletter': 'fas fa-envelope',
        'shop.ContactMessage': 'fas fa-comments',
        'shop.Banner': 'fas fa-images',
        'shop.UserProfile': 'fas fa-id-card',
    },
    'default_icon_parents': 'fas fa-folder',
    'default_icon_children': 'fas fa-circle',

    # ── Bog'liq modellar (inline menyu) ────────────────────────────────────────
    'related_modal_active': True,

    # ── Custom CSS va JS ───────────────────────────────────────────────────────
    'custom_css': None,
    'custom_js': None,
    'use_google_fonts_cdn': True,
    'show_ui_builder': False,

    # ── O'zgartirishlar jurnali ────────────────────────────────────────────────
    'changeform_format': 'horizontal_tabs',
    'changeform_format_overrides': {
        'auth.user': 'collapsible',
        'auth.group': 'vertical_tabs',
    },

    # ── Yon menyu tartibi ──────────────────────────────────────────────────────
    'order_with_respect_to': [
        'shop',
        'shop.Order',
        'shop.Product',
        'shop.Category',
        'shop.Banner',
        'shop.Coupon',
        'shop.Review',
        'shop.Wishlist',
        'shop.Cart',
        'shop.Newsletter',
        'shop.ContactMessage',
        'shop.UserProfile',
        'auth',
    ],
}

JAZZMIN_UI_TWEAKS = {
    # ── Tema ──────────────────────────────────────────────────────────────────
    'navbar_small_text': False,
    'footer_small_text': False,
    'body_small_text': False,
    'brand_small_text': False,
    'brand_colour': 'navbar-warning',   # sariq brand rangi
    'accent': 'accent-warning',         # sariq accent
    'navbar': 'navbar-dark',
    'no_navbar_border': True,
    'navbar_fixed': True,               # yuqori menyu qotgan
    'layout_boxed': False,
    'footer_fixed': False,
    'sidebar_fixed': True,              # yon menyu qotgan
    'sidebar': 'sidebar-dark-warning',  # to'q sariq sidebar
    'sidebar_nav_small_text': False,
    'sidebar_disable_expand': False,
    'sidebar_nav_child_indent': True,
    'sidebar_nav_compact_style': False,
    'sidebar_nav_legacy_style': False,
    'sidebar_nav_flat_style': False,
    'theme': 'default',
    'dark_mode_theme': None,
    'button_classes': {
        'primary': 'btn-warning',
        'secondary': 'btn-outline-secondary',
        'info': 'btn-info',
        'warning': 'btn-warning',
        'danger': 'btn-danger',
        'success': 'btn-success',
    },
}

# ── Session ───────────────────────────────────────────────────────────────────
SESSION_ENGINE = 'django.contrib.sessions.backends.db'
SESSION_COOKIE_AGE = 60 * 60 * 24 * 14  # 14 kun

# ── Messages ──────────────────────────────────────────────────────────────────
from django.contrib.messages import constants as messages_constants
MESSAGE_TAGS = {
    messages_constants.DEBUG: 'debug',
    messages_constants.INFO: 'info',
    messages_constants.SUCCESS: 'success',
    messages_constants.WARNING: 'warning',
    messages_constants.ERROR: 'danger',
}
