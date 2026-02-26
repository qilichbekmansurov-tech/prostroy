from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    # ── Asosiy sahifalar ──────────────────────────────────────────────
    path('', views.home, name='home'),
    path('mahsulotlar/', views.product_list, name='product_list'),
    path('kategoriya/<slug:slug>/', views.category_detail, name='category_detail'),
    path('mahsulot/<slug:slug>/', views.product_detail, name='product_detail'),
    path('qidiruv/', views.search, name='search'),

    # ── Savat ─────────────────────────────────────────────────────────
    path('savat/', views.cart_detail, name='cart_detail'),
    path('savat/qoshish/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('savat/ochirish/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('savat/yangilash/<int:item_id>/', views.update_cart, name='update_cart'),

    # ── Buyurtma ─────────────────────────────────────────────────────
    path('buyurtma/', views.checkout, name='checkout'),
    path('buyurtma/kupon/', views.apply_coupon, name='apply_coupon'),
    path('buyurtma/kupon/ochirish/', views.remove_coupon, name='remove_coupon'),
    path('buyurtma/muvaffaqiyat/<int:order_id>/', views.order_success, name='order_success'),
    path('buyurtmalarim/', views.my_orders, name='my_orders'),

    # ── Wishlist ──────────────────────────────────────────────────────
    path('istaklarim/', views.wishlist, name='wishlist'),
    path('istaklarim/toggle/<int:product_id>/', views.toggle_wishlist, name='toggle_wishlist'),

    # ── Auth ──────────────────────────────────────────────────────────
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profil/', views.profile_view, name='profile'),

    # ── Boshqa ───────────────────────────────────────────────────────
    path('biz-haqimizda/', views.about, name='about'),
    path('aloqa/', views.contact, name='contact'),
    path('obuna/', views.subscribe_newsletter, name='newsletter'),

    # ── API ───────────────────────────────────────────────────────────
    path('api/joylashuv/', views.save_location, name='save_location'),
]
