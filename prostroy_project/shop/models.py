from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.core.validators import RegexValidator


phone_validator = RegexValidator(
    regex=r'^\+?998\s?\d{2}\s?\d{3}\s?\d{2}\s?\d{2}$',
    message="Telefon raqam formati: +998 90 123 45 67"
)


class UserProfile(models.Model):
    """Foydalanuvchi profili — qo'shimcha ma'lumotlar"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=20, blank=True, verbose_name="Telefon")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name="Rasm")
    address = models.TextField(blank=True, verbose_name="Manzil")
    city = models.CharField(max_length=100, blank=True, verbose_name="Shahar")
    # Geolocation
    latitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True, verbose_name="Kenglik")
    longitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True, verbose_name="Uzunlik")
    location_address = models.TextField(blank=True, verbose_name="Joylashuv manzili")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Foydalanuvchi profili"
        verbose_name_plural = "Foydalanuvchi profillari"

    def __str__(self):
        return f"{self.user.username} profili"


class Category(models.Model):
    name = models.CharField(max_length=200, verbose_name="Kategoriya nomi")
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField(blank=True, verbose_name="Tavsif")
    image = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name="Rasm")
    icon = models.CharField(max_length=100, blank=True, default='🏗️', verbose_name="Ikonka")
    parent = models.ForeignKey(
        'self', on_delete=models.CASCADE,
        null=True, blank=True,
        related_name='children',
        verbose_name="Ota kategoriya"
    )
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    sort_order = models.PositiveIntegerField(default=0, verbose_name="Tartib raqami")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
        ordering = ['sort_order', 'name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('shop:category_detail', kwargs={'slug': self.slug})

    @property
    def active_products_count(self):
        return self.products.filter(is_available=True).count()


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="Kategoriya")
    name = models.CharField(max_length=300, verbose_name="Mahsulot nomi")
    slug = models.SlugField(max_length=300, unique=True)
    short_description = models.CharField(max_length=500, blank=True, verbose_name="Qisqa tavsif")
    description = models.TextField(verbose_name="Tavsif")
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Narx (so'm)")
    old_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, verbose_name="Eski narx")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Asosiy rasm")
    image2 = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Rasm 2")
    image3 = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Rasm 3")
    image4 = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Rasm 4")
    stock = models.PositiveIntegerField(default=0, verbose_name="Ombordagi miqdor")
    min_order_qty = models.PositiveIntegerField(default=1, verbose_name="Minimal buyurtma miqdori")
    unit = models.CharField(max_length=50, default="dona", verbose_name="O'lchov birligi")
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    is_featured = models.BooleanField(default=False, verbose_name="Tanlangan")
    is_new = models.BooleanField(default=False, verbose_name="Yangi")
    brand = models.CharField(max_length=100, blank=True, verbose_name="Brend")
    sku = models.CharField(max_length=100, blank=True, unique=True, null=True, verbose_name="Artikul (SKU)")
    weight = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, verbose_name="Og'irligi (kg)")
    length = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, verbose_name="Uzunligi (m)")
    width = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, verbose_name="Kengligi (m)")
    height = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, verbose_name="Balandligi (m)")
    meta_title = models.CharField(max_length=200, blank=True, verbose_name="SEO sarlavha")
    meta_description = models.CharField(max_length=300, blank=True, verbose_name="SEO tavsif")
    views = models.PositiveIntegerField(default=0)
    sales_count = models.PositiveIntegerField(default=0, verbose_name="Sotilganlar soni")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('shop:product_detail', kwargs={'slug': self.slug})

    @property
    def discount_percent(self):
        if self.old_price and self.old_price > self.price:
            return int((self.old_price - self.price) / self.old_price * 100)
        return 0

    @property
    def is_in_stock(self):
        return self.stock > 0

    @property
    def avg_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return round(sum(r.rating for r in reviews) / reviews.count(), 1)
        return 0

    @property
    def review_count(self):
        return self.reviews.count()

    def get_images(self):
        imgs = []
        for f in [self.image, self.image2, self.image3, self.image4]:
            if f:
                imgs.append(f)
        return imgs


class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews', verbose_name="Mahsulot")
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Foydalanuvchi")
    rating = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(1, 6)], verbose_name="Reyting")
    comment = models.TextField(verbose_name="Sharh")
    is_approved = models.BooleanField(default=True, verbose_name="Tasdiqlangan")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Sharh"
        verbose_name_plural = "Sharhlar"
        unique_together = ['product', 'user']
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.product.name} ({self.rating}⭐)"


class Wishlist(models.Model):
    """Istaklarim ro'yxati"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishlist', verbose_name="Foydalanuvchi")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='wishlisted_by', verbose_name="Mahsulot")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Istaklar ro'yxati"
        verbose_name_plural = "Istaklar ro'yxatlari"
        unique_together = ['user', 'product']

    def __str__(self):
        return f"{self.user.username} → {self.product.name}"


class Cart(models.Model):
    session_key = models.CharField(max_length=40, null=True, blank=True, db_index=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='carts')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Savat"
        verbose_name_plural = "Savatlar"

    def __str__(self):
        if self.user:
            return f"Savat - {self.user.username}"
        return f"Savat - session {self.session_key[:8] if self.session_key else 'N/A'}"

    @property
    def total_price(self):
        return sum(item.subtotal for item in self.items.all())

    @property
    def total_items(self):
        return sum(item.quantity for item in self.items.all())

    @property
    def items_count(self):
        return self.items.count()


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Savat elementi"
        verbose_name_plural = "Savat elementlari"
        unique_together = ['cart', 'product']

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    @property
    def subtotal(self):
        if self.product and self.product.price is not None and self.quantity:
            return self.product.price * self.quantity
        return 0


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('confirmed', 'Tasdiqlangan'),
        ('processing', 'Jarayonda'),
        ('shipped', 'Yetkazilmoqda'),
        ('delivered', 'Yetkazildi'),
        ('cancelled', 'Bekor qilindi'),
    ]
    PAYMENT_CHOICES = [
        ('cash', 'Naqd pul'),
        ('card', 'Karta'),
        ('transfer', "Bank o'tkazmasi"),
        ('online', 'Online to\'lov'),
    ]
    DELIVERY_CHOICES = [
        ('delivery', 'Yetkazib berish'),
        ('pickup', 'O\'zi olib ketish'),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders')
    full_name = models.CharField(max_length=200, verbose_name="To'liq ism")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    email = models.EmailField(blank=True, verbose_name="Email")
    address = models.TextField(verbose_name="Manzil")
    city = models.CharField(max_length=100, verbose_name="Shahar")
    zip_code = models.CharField(max_length=20, blank=True, verbose_name="Pochta indeksi")
    # Geolocation
    latitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True, verbose_name="Kenglik (GPS)")
    longitude = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True, verbose_name="Uzunlik (GPS)")
    location_address = models.TextField(blank=True, verbose_name="GPS manzili")
    # Delivery
    delivery_type = models.CharField(max_length=20, choices=DELIVERY_CHOICES, default='delivery', verbose_name="Yetkazib berish turi")
    delivery_date = models.DateField(null=True, blank=True, verbose_name="Yetkazib berish sanasi")
    # Order info
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holat")
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default='cash', verbose_name="To'lov usuli")
    is_paid = models.BooleanField(default=False, verbose_name="To'langan")
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name="Mahsulotlar narxi")
    delivery_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Yetkazib berish narxi")
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Chegirma miqdori")
    total_price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Jami narx")
    note = models.TextField(blank=True, verbose_name="Izoh")
    # Tracking
    tracking_number = models.CharField(max_length=100, blank=True, verbose_name="Kuzatuv raqami")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"
        ordering = ['-created_at']

    def __str__(self):
        return f"Buyurtma #{self.id} - {self.full_name}"

    def get_status_color(self):
        colors = {
            'pending': '#ffc107',
            'confirmed': '#17a2b8',
            'processing': '#007bff',
            'shipped': '#6f42c1',
            'delivered': '#28a745',
            'cancelled': '#dc3545',
        }
        return colors.get(self.status, '#6c757d')


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    product_name = models.CharField(max_length=300, verbose_name="Mahsulot nomi")
    product_image = models.CharField(max_length=500, blank=True, verbose_name="Mahsulot rasmi URL")
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Narx")
    quantity = models.PositiveIntegerField(verbose_name="Miqdor")
    unit = models.CharField(max_length=50, default="dona", verbose_name="O'lchov birligi")

    class Meta:
        verbose_name = "Buyurtma elementi"
        verbose_name_plural = "Buyurtma elementlari"

    def __str__(self):
        return f"{self.product_name} x {self.quantity}"

    @property
    def subtotal(self):
        if self.price is not None and self.quantity:
            return self.price * self.quantity
        return 0


class Coupon(models.Model):
    """Chegirma kuponlari"""
    code = models.CharField(max_length=50, unique=True, verbose_name="Kupon kodi")
    discount_type = models.CharField(max_length=10, choices=[('percent', 'Foiz'), ('fixed', 'Miqdor')], default='percent')
    discount_value = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Chegirma miqdori")
    min_order_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name="Minimal buyurtma summasi")
    max_uses = models.PositiveIntegerField(default=100, verbose_name="Maksimal ishlatish")
    used_count = models.PositiveIntegerField(default=0, verbose_name="Ishlatilgan marta")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    valid_from = models.DateTimeField(verbose_name="Boshlanish sanasi")
    valid_until = models.DateTimeField(verbose_name="Tugash sanasi")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Kupon"
        verbose_name_plural = "Kuponlar"

    def __str__(self):
        return f"{self.code} ({self.discount_value}{'%' if self.discount_type == 'percent' else ' so\'m'})"

    @property
    def is_valid(self):
        from django.utils import timezone
        now = timezone.now()
        return (self.is_active and
                self.valid_from <= now <= self.valid_until and
                self.used_count < self.max_uses)


class Newsletter(models.Model):
    email = models.EmailField(unique=True, verbose_name="Email")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Obunachi"
        verbose_name_plural = "Obunachilar"

    def __str__(self):
        return self.email


class ContactMessage(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ism")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Telefon")
    email = models.EmailField(verbose_name="Email")
    subject = models.CharField(max_length=200, blank=True, verbose_name="Mavzu")
    message = models.TextField(verbose_name="Xabar")
    is_read = models.BooleanField(default=False, verbose_name="O'qilgan")
    reply = models.TextField(blank=True, verbose_name="Javob")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Aloqa xabari"
        verbose_name_plural = "Aloqa xabarlari"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject or 'Mavzusiz'}"


class Banner(models.Model):
    title = models.CharField(max_length=200, verbose_name="Sarlavha")
    subtitle = models.CharField(max_length=300, blank=True, verbose_name="Kichik sarlavha")
    button_text = models.CharField(max_length=100, blank=True, default="Ko'rish", verbose_name="Tugma matni")
    image = models.ImageField(upload_to='banners/', verbose_name="Rasm")
    link = models.CharField(max_length=200, blank=True, verbose_name="Havola")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        verbose_name = "Banner"
        verbose_name_plural = "Bannerlar"
        ordering = ['order']

    def __str__(self):
        return self.title
