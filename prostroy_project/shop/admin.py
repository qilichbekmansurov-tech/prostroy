from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from .models import (
    Category, Product, Cart, CartItem, Order, OrderItem,
    Review, Newsletter, Banner, ContactMessage, Wishlist,
    UserProfile, Coupon
)


def fmt_price(value):
    """Narxni chiroyli formatda qaytaradi: 1,250,000"""
    try:
        return '{:,.0f}'.format(int(value))
    except (TypeError, ValueError):
        return '0'


# ─── UserProfile ──────────────────────────────────────────────────────────────
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['avatar_thumb', 'user', 'phone', 'city', 'has_location', 'created_at']
    search_fields = ['user__username', 'user__email', 'phone', 'city']
    readonly_fields = ['created_at', 'updated_at', 'map_preview', 'avatar_preview']

    def avatar_thumb(self, obj):
        if obj.avatar:
            return format_html(
                '<img src="{}" style="width:40px;height:40px;border-radius:50%;object-fit:cover;"/>',
                obj.avatar.url
            )
        return format_html(
            '<div style="width:40px;height:40px;border-radius:50%;background:#ddd;'
            'display:flex;align-items:center;justify-content:center;">👤</div>'
        )
    avatar_thumb.short_description = ""

    def avatar_preview(self, obj):
        if obj.avatar:
            return format_html(
                '<img src="{}" style="max-width:200px;border-radius:8px;"/>',
                obj.avatar.url
            )
        return "Rasm yuklanmagan"
    avatar_preview.short_description = "Avatar ko'rinishi"

    def has_location(self, obj):
        if obj.latitude and obj.longitude:
            return format_html('<span style="color:green">✅ Bor</span>')
        return format_html('<span style="color:red">❌ Yo\'q</span>')
    has_location.short_description = "GPS"

    def map_preview(self, obj):
        if obj.latitude and obj.longitude:
            url = "https://maps.google.com/?q={},{}".format(obj.latitude, obj.longitude)
            return format_html(
                '<a href="{}" target="_blank">🗺️ Google Maps-da ko\'rish</a>', url
            )
        return "—"
    map_preview.short_description = "Xaritada"


# ─── Category ─────────────────────────────────────────────────────────────────
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['cat_image_thumb', 'name', 'icon', 'parent', 'is_active', 'sort_order', 'product_count']
    list_editable = ['is_active', 'sort_order']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    list_filter = ['is_active', 'parent']
    readonly_fields = ['cat_image_preview']

    def cat_image_thumb(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:50px;height:50px;object-fit:cover;'
                'border-radius:6px;border:1px solid #eee;"/>',
                obj.image.url
            )
        return format_html(
            '<div style="width:50px;height:50px;background:#f5f5f5;border-radius:6px;'
            'display:flex;align-items:center;justify-content:center;font-size:22px;">{}</div>',
            obj.icon or '🏗️'
        )
    cat_image_thumb.short_description = ""

    def cat_image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width:300px;border-radius:8px;"/>',
                obj.image.url
            )
        return "Rasm yuklanmagan"
    cat_image_preview.short_description = "Rasm ko'rinishi"

    def product_count(self, obj):
        count = obj.products.filter(is_available=True).count()
        return format_html('<b style="color:#1a73e8">{}</b>', count)
    product_count.short_description = "Mahsulotlar"


# ─── Product ──────────────────────────────────────────────────────────────────
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = [
        'product_image_thumb', 'name', 'category',
        'price_display', 'stock_display', 'unit',
        'is_available', 'is_featured', 'is_new',
        'views', 'sales_count',
    ]
    list_filter = ['category', 'is_available', 'is_featured', 'is_new', 'brand']
    list_editable = ['is_available', 'is_featured', 'is_new']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'brand', 'sku', 'description']
    list_per_page = 20
    readonly_fields = [
        'views', 'sales_count', 'created_at', 'updated_at',
        'image_preview_large', 'image2_preview', 'image3_preview',
        'image4_preview', 'all_images_gallery',
    ]
    fieldsets = (
        ("📦 Asosiy ma'lumotlar", {
            'fields': ('category', 'name', 'slug', 'sku', 'brand',
                       'short_description', 'description'),
        }),
        ('💰 Narx va Stok', {
            'fields': ('price', 'old_price', 'stock', 'min_order_qty', 'unit'),
        }),
        ('🖼️ Rasmlar', {
            'fields': (
                'all_images_gallery',
                ('image', 'image_preview_large'),
                ('image2', 'image2_preview'),
                ('image3', 'image3_preview'),
                ('image4', 'image4_preview'),
            ),
        }),
        ("📐 O'lchamlar", {
            'fields': ('weight', 'length', 'width', 'height'),
            'classes': ('collapse',),
        }),
        ('🔘 Holat', {
            'fields': ('is_available', 'is_featured', 'is_new'),
        }),
        ('🔍 SEO', {
            'fields': ('meta_title', 'meta_description'),
            'classes': ('collapse',),
        }),
        ('📊 Statistika', {
            'fields': ('views', 'sales_count', 'created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    def product_image_thumb(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:60px;height:60px;object-fit:cover;'
                'border-radius:8px;border:1px solid #e0e0e0;'
                'box-shadow:0 1px 3px rgba(0,0,0,0.12);"/>',
                obj.image.url
            )
        return format_html(
            '<div style="width:60px;height:60px;'
            'background:linear-gradient(135deg,#f5f7fa,#c3cfe2);'
            'border-radius:8px;border:1px solid #e0e0e0;display:flex;'
            'align-items:center;justify-content:center;font-size:24px;">📦</div>'
        )
    product_image_thumb.short_description = "Rasm"

    def price_display(self, obj):
        price_str = fmt_price(obj.price)
        if obj.old_price:
            old_str = fmt_price(obj.old_price)
            discount = obj.discount_percent
            return format_html(
                '<span style="color:#e74c3c;font-weight:bold">{} so\'m</span>'
                '<br><small style="color:#999;text-decoration:line-through">{} so\'m</small>'
                '<br><span style="background:#ff6b6b;color:white;padding:1px 5px;'
                'border-radius:3px;font-size:10px;">-{}%</span>',
                price_str, old_str, discount
            )
        return format_html(
            '<span style="font-weight:bold">{} so\'m</span>', price_str
        )
    price_display.short_description = "Narx"

    def stock_display(self, obj):
        if obj.stock == 0:
            return format_html('<span style="color:red;font-weight:bold">❌ 0</span>')
        elif obj.stock < 10:
            return format_html(
                '<span style="color:orange;font-weight:bold">⚠️ {}</span>', obj.stock
            )
        return format_html(
            '<span style="color:green;font-weight:bold">✅ {}</span>', obj.stock
        )
    stock_display.short_description = "Stok"

    def image_preview_large(self, obj):
        if obj.image:
            return format_html(
                '<a href="{url}" target="_blank">'
                '<img src="{url}" style="max-width:300px;max-height:300px;object-fit:cover;'
                'border-radius:10px;border:2px solid #e0e0e0;'
                'box-shadow:0 4px 12px rgba(0,0,0,0.15);cursor:pointer;"/>'
                '</a>',
                url=obj.image.url
            )
        return format_html(
            '<div style="width:200px;height:200px;background:#f5f5f5;border:2px dashed #ccc;'
            'border-radius:10px;display:flex;align-items:center;justify-content:center;'
            'flex-direction:column;color:#999;">'
            '<span style="font-size:48px;">📷</span>'
            '<p style="margin:8px 0 0;font-size:12px;">Rasm yuklanmagan</p>'
            '</div>'
        )
    image_preview_large.short_description = "Asosiy rasm ko'rinishi"

    def _img_preview(self, obj, field_name):
        val = getattr(obj, field_name, None)
        if val:
            return format_html(
                '<a href="{url}" target="_blank">'
                '<img src="{url}" style="max-width:200px;max-height:200px;object-fit:cover;'
                'border-radius:8px;border:1px solid #e0e0e0;cursor:pointer;"/>'
                '</a>',
                url=val.url
            )
        return format_html(
            '<div style="width:120px;height:120px;background:#f9f9f9;'
            'border:1px dashed #ddd;border-radius:8px;display:flex;'
            'align-items:center;justify-content:center;color:#ccc;font-size:28px;">📷</div>'
        )

    def image2_preview(self, obj):
        return self._img_preview(obj, 'image2')
    image2_preview.short_description = "Ko'rinishi"

    def image3_preview(self, obj):
        return self._img_preview(obj, 'image3')
    image3_preview.short_description = "Ko'rinishi"

    def image4_preview(self, obj):
        return self._img_preview(obj, 'image4')
    image4_preview.short_description = "Ko'rinishi"

    def all_images_gallery(self, obj):
        images = []
        for field in ['image', 'image2', 'image3', 'image4']:
            val = getattr(obj, field, None)
            if val:
                images.append(val.url)
        if not images:
            return mark_safe(
                '<div style="padding:16px;background:#fff9e6;border:1px solid #ffe58f;'
                'border-radius:8px;color:#8a6d3b;">'
                '<b>⚠️ Rasmlar yuklanmagan</b><br>'
                '<small>Quyida rasmlarni yuklang yoki terminalda:<br>'
                '<code style="background:#f0f0f0;padding:2px 6px;border-radius:3px;">'
                'python manage.py assign_product_images</code></small>'
                '</div>'
            )
        parts = [
            '<div style="display:flex;gap:10px;flex-wrap:wrap;padding:10px;'
            'background:#f8f9fa;border-radius:10px;margin-bottom:8px;">'
        ]
        for i, url in enumerate(images):
            border = '#1a73e8' if i == 0 else '#e0e0e0'
            parts.append(
                '<a href="{url}" target="_blank" title="Rasm {n}">'
                '<img src="{url}" style="width:100px;height:100px;object-fit:cover;'
                'border-radius:8px;border:2px solid {border};cursor:pointer;"/>'
                '</a>'.format(url=url, n=i + 1, border=border)
            )
        parts.append('</div>')
        parts.append(
            '<p style="color:#666;font-size:11px;margin:0;">'
            '📷 {} ta rasm yuklangan.</p>'.format(len(images))
        )
        return mark_safe(''.join(parts))
    all_images_gallery.short_description = "📸 Barcha rasmlar"


# ─── Review ───────────────────────────────────────────────────────────────────
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['product_thumb', 'user', 'product', 'rating_stars', 'is_approved', 'created_at']
    list_filter = ['rating', 'is_approved']
    list_editable = ['is_approved']
    search_fields = ['user__username', 'product__name', 'comment']

    def product_thumb(self, obj):
        if obj.product and obj.product.image:
            return format_html(
                '<img src="{}" style="width:40px;height:40px;object-fit:cover;border-radius:5px;"/>',
                obj.product.image.url
            )
        return "—"
    product_thumb.short_description = ""

    def rating_stars(self, obj):
        return format_html(
            '<span title="{}/5">{}</span>', obj.rating, '⭐' * obj.rating
        )
    rating_stars.short_description = "Reyting"


# ─── Wishlist ─────────────────────────────────────────────────────────────────
@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ['product_thumb', 'user', 'product', 'created_at']
    search_fields = ['user__username', 'product__name']

    def product_thumb(self, obj):
        if obj.product and obj.product.image:
            return format_html(
                '<img src="{}" style="width:40px;height:40px;object-fit:cover;border-radius:5px;"/>',
                obj.product.image.url
            )
        return "—"
    product_thumb.short_description = ""


# ─── Cart ─────────────────────────────────────────────────────────────────────
class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    readonly_fields = ['product_thumb', 'subtotal_display']
    fields = ['product_thumb', 'product', 'quantity', 'subtotal_display']

    def product_thumb(self, obj):
        if obj.product and obj.product.image:
            return format_html(
                '<img src="{}" style="width:45px;height:45px;object-fit:cover;border-radius:6px;"/>',
                obj.product.image.url
            )
        return "📦"
    product_thumb.short_description = ""

    def subtotal_display(self, obj):
        if obj.pk:
            return format_html(
                '<b>{} so\'m</b>', fmt_price(obj.subtotal)
            )
        return "—"
    subtotal_display.short_description = "Jami"


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'session_key', 'total_items', 'total_price_display', 'updated_at']
    inlines = [CartItemInline]
    readonly_fields = ['total_price_display', 'created_at', 'updated_at']

    def total_price_display(self, obj):
        return format_html(
            '<b style="color:#e8500a">{} so\'m</b>', fmt_price(obj.total_price)
        )
    total_price_display.short_description = "Jami"


# ─── Order ────────────────────────────────────────────────────────────────────
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['product_thumb', 'product_name', 'price', 'quantity', 'unit', 'subtotal_display']
    fields = ['product_thumb', 'product_name', 'price', 'quantity', 'unit', 'subtotal_display']

    def product_thumb(self, obj):
        if obj.product and obj.product.image:
            return format_html(
                '<img src="{}" style="width:50px;height:50px;object-fit:cover;border-radius:6px;"/>',
                obj.product.image.url
            )
        return format_html(
            '<div style="width:50px;height:50px;background:#f0f0f0;border-radius:6px;'
            'display:flex;align-items:center;justify-content:center;">📦</div>'
        )
    product_thumb.short_description = ""

    def subtotal_display(self, obj):
        if obj.pk:
            return format_html(
                '<b style="color:#e8500a">{} so\'m</b>', fmt_price(obj.subtotal)
            )
        return "—"
    subtotal_display.short_description = "Jami"


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'full_name', 'phone', 'city', 'delivery_type',
        'status_badge', 'payment_method', 'is_paid',
        'total_price_display', 'location_link', 'created_at',
    ]
    list_filter = ['status', 'payment_method', 'delivery_type', 'is_paid', 'city']
    list_editable = ['is_paid']
    search_fields = ['full_name', 'phone', 'email', 'tracking_number']
    inlines = [OrderItemInline]
    date_hierarchy = 'created_at'
    readonly_fields = [
        'total_price', 'subtotal', 'created_at', 'updated_at',
        'map_embed', 'map_link_field',
    ]

    STATUS_COLORS = {
        'pending':    ('#ffc107', '#000'),
        'confirmed':  ('#17a2b8', '#fff'),
        'processing': ('#007bff', '#fff'),
        'shipped':    ('#6f42c1', '#fff'),
        'delivered':  ('#28a745', '#fff'),
        'cancelled':  ('#dc3545', '#fff'),
    }

    def status_badge(self, obj):
        bg, fg = self.STATUS_COLORS.get(obj.status, ('#6c757d', '#fff'))
        label = dict(Order.STATUS_CHOICES).get(obj.status, obj.status)
        return format_html(
            '<span style="background:{bg};color:{fg};padding:3px 10px;'
            'border-radius:12px;font-size:11px;font-weight:bold;">{label}</span>',
            bg=bg, fg=fg, label=label
        )
    status_badge.short_description = "Holat"

    def total_price_display(self, obj):
        return format_html(
            '<b style="color:#e8500a">{} so\'m</b>', fmt_price(obj.total_price)
        )
    total_price_display.short_description = "Jami"

    def location_link(self, obj):
        if obj.latitude and obj.longitude:
            gmaps = "https://maps.google.com/?q={},{}".format(
                obj.latitude, obj.longitude
            )
            yandex = "https://yandex.com/maps/?pt={},{}&z=16&l=map".format(
                obj.longitude, obj.latitude
            )
            return format_html(
                '<a href="{gm}" target="_blank" title="Google Maps" '
                'style="text-decoration:none;margin-right:4px;">🗺️</a>'
                '<a href="{ym}" target="_blank" title="Yandex Maps" '
                'style="text-decoration:none;">📍</a>',
                gm=gmaps, ym=yandex
            )
        return format_html('<span style="color:#ccc;">—</span>')
    location_link.short_description = "Joylashuv"

    def map_embed(self, obj):
        if obj.latitude and obj.longitude:
            lat = float(obj.latitude)
            lng = float(obj.longitude)
            gmaps_url  = "https://maps.google.com/?q={},{}".format(lat, lng)
            yandex_url = "https://yandex.com/maps/?pt={},{}&z=16&l=map".format(lng, lat)
            osm_url    = "https://www.openstreetmap.org/?mlat={}&mlon={}&zoom=16".format(lat, lng)
            # OpenStreetMap embed iframe (CDN talab qilmaydi)
            osm_bbox_west  = lng - 0.008
            osm_bbox_south = lat - 0.006
            osm_bbox_east  = lng + 0.008
            osm_bbox_north = lat + 0.006
            osm_embed_url = (
                "https://www.openstreetmap.org/export/embed.html"
                "?bbox={w},{s},{e},{n}&layer=mapnik&marker={lat},{lng}"
            ).format(w=osm_bbox_west, s=osm_bbox_south, e=osm_bbox_east,
                     n=osm_bbox_north, lat=lat, lng=lng)

            location_text = obj.location_address or "{}, {}".format(round(lat,5), round(lng,5))

            html = """
<div style="margin-bottom:16px;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:12px;
              background:#fff8e1;border:1px solid #ffe082;border-radius:8px;padding:12px 16px;">
    <span style="font-size:24px;">📌</span>
    <div>
      <span style="font-size:11px;color:#888;display:block;">GPS koordinatalar</span>
      <b style="font-size:15px;color:#333;">{lat}, {lng}</b>
      <span style="font-size:12px;color:#666;display:block;margin-top:2px;">{location}</span>
    </div>
  </div>

  <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px;">
    <a href="{gmaps}" target="_blank"
       style="display:inline-flex;align-items:center;gap:6px;background:#4285F4;
              color:white;padding:9px 18px;border-radius:8px;text-decoration:none;
              font-size:13px;font-weight:600;box-shadow:0 2px 8px rgba(66,133,244,.3);">🗺️ Google Maps</a>
    <a href="{yandex}" target="_blank"
       style="display:inline-flex;align-items:center;gap:6px;background:#FC3F1D;
              color:white;padding:9px 18px;border-radius:8px;text-decoration:none;
              font-size:13px;font-weight:600;box-shadow:0 2px 8px rgba(252,63,29,.3);">📍 Yandex Maps</a>
    <a href="{osm}" target="_blank"
       style="display:inline-flex;align-items:center;gap:6px;background:#5a9e4b;
              color:white;padding:9px 18px;border-radius:8px;text-decoration:none;
              font-size:13px;font-weight:600;box-shadow:0 2px 8px rgba(90,158,75,.3);">🌍 OpenStreetMap</a>
  </div>

  <!-- OpenStreetMap embed iframe (CDN talab qilmaydi) -->
  <iframe
    src="{osm_embed}"
    style="border:none;width:100%;height:420px;border-radius:12px;
           border:2px solid #e0e0e0;box-shadow:0 4px 16px rgba(0,0,0,.1);"
    allowfullscreen
    loading="lazy"
    title="Yetkazib berish manzili xaritada">
  </iframe>
  <p style="color:#666;font-size:11px;margin:6px 0 0;">
    🗺️ Xarita yuklanmasa — yuqoridagi havolalar orqali oching.
  </p>
</div>""".format(
    lat=round(lat,6), lng=round(lng,6),
    location=location_text[:100],
    gmaps=gmaps_url, yandex=yandex_url, osm=osm_url,
    osm_embed=osm_embed_url
)
            return mark_safe(html)

        return mark_safe(
            '<div style="padding:24px;background:#f8f9fa;border:2px dashed #dee2e6;'
            'border-radius:12px;color:#6c757d;text-align:center;">'
            '<span style="font-size:48px;">📍</span><br><br>'
            '<b>GPS koordinatalar kiritilmagan</b><br>'
            '<span style="font-size:13px;">Mijoz buyurtma berishda joylashuvini ulashmagan</span>'
            '</div>'
        )
    map_embed.short_description = "🗺️ Yetkazib berish joylashuvi"

    def map_link_field(self, obj):
        if obj.latitude and obj.longitude:
            url = "https://maps.google.com/?q={},{}".format(obj.latitude, obj.longitude)
            return format_html(
                '<a href="{}" target="_blank">🗺️ Google Maps-da ko\'rish</a>', url
            )
        return "GPS ma'lumoti yo'q"
    map_link_field.short_description = "Xaritada"

    fieldsets = (
        ("👤 Mijoz ma'lumotlari", {
            'fields': ('user', 'full_name', 'phone', 'email'),
        }),
        ('🚚 Yetkazib berish', {
            'fields': (
                'delivery_type', 'delivery_date', 'city',
                'address', 'zip_code', 'tracking_number',
            ),
        }),
        ('🗺️ Joylashuv (GPS)', {
            'fields': (
                'latitude', 'longitude', 'location_address',
                'map_embed',
            ),
            'description': 'Mijoz yetkazib berish uchun belgilagan GPS joylashuvi.',
        }),
        ('💳 To\'lov', {
            'fields': (
                'payment_method', 'is_paid', 'subtotal',
                'delivery_cost', 'discount_amount', 'total_price',
            ),
        }),
        ('📋 Holat', {
            'fields': ('status', 'note', 'created_at', 'updated_at'),
        }),
    )


# ─── Coupon ───────────────────────────────────────────────────────────────────
@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = [
        'code', 'discount_type', 'discount_value_display',
        'used_count', 'max_uses', 'is_active', 'valid_from', 'valid_until',
    ]
    list_filter = ['is_active', 'discount_type']
    list_editable = ['is_active']
    search_fields = ['code']

    def discount_value_display(self, obj):
        if obj.discount_type == 'percent':
            return format_html(
                '<b style="color:#e74c3c">-{}%</b>', int(obj.discount_value)
            )
        return format_html(
            '<b style="color:#e74c3c">-{} so\'m</b>', fmt_price(obj.discount_value)
        )
    discount_value_display.short_description = "Chegirma"


# ─── Newsletter ───────────────────────────────────────────────────────────────
@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ['email', 'is_active', 'created_at']
    list_editable = ['is_active']
    search_fields = ['email']


# ─── ContactMessage ───────────────────────────────────────────────────────────
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['read_status', 'name', 'email', 'phone', 'subject', 'is_read', 'created_at']
    list_filter = ['is_read']
    list_editable = ['is_read']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['name', 'phone', 'email', 'subject', 'message', 'created_at']

    def read_status(self, obj):
        if not obj.is_read:
            return format_html('<span style="color:#e74c3c;font-size:16px;">🔴</span>')
        return format_html('<span style="color:#2ecc71;font-size:16px;">✅</span>')
    read_status.short_description = ""


# ─── Banner ───────────────────────────────────────────────────────────────────
@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ['banner_thumb', 'title', 'is_active', 'order']
    list_editable = ['is_active', 'order']
    readonly_fields = ['banner_preview']

    def banner_thumb(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:50px;width:120px;object-fit:cover;border-radius:6px;"/>',
                obj.image.url
            )
        return "—"
    banner_thumb.short_description = ""

    def banner_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width:600px;border-radius:8px;"/>',
                obj.image.url
            )
        return "Rasm yuklanmagan"
    banner_preview.short_description = "Ko'rinishi"


# ─── Admin branding ───────────────────────────────────────────────────────────
admin.site.site_header = "⚒️ ProStroy Boshqaruv Paneli"
admin.site.site_title  = "ProStroy Admin"
admin.site.index_title = "Boshqaruv Paneli"
