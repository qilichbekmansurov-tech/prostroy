from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.db.models import Q, Avg, F
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import (
    Category, Product, Cart, CartItem, Order, OrderItem,
    Review, Newsletter, Banner, ContactMessage, Wishlist, UserProfile, Coupon
)
from .forms import (
    OrderForm, ReviewForm, RegisterForm, NewsletterForm,
    UserProfileForm
)


# ─────────────────────────── HELPERS ─────────────────────────────────────────

def get_or_create_cart(request):
    if request.user.is_authenticated:
        cart = Cart.objects.filter(user=request.user).first()
        if not cart:
            cart = Cart.objects.create(user=request.user)
        return cart
    else:
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
        cart = Cart.objects.filter(session_key=session_key, user=None).first()
        if not cart:
            cart = Cart.objects.create(session_key=session_key, user=None)
        return cart


def merge_session_cart(request, user):
    session_key = request.session.session_key
    if not session_key:
        return
    session_cart = Cart.objects.filter(session_key=session_key, user=None).first()
    if not session_cart or session_cart.total_items == 0:
        if session_cart:
            session_cart.delete()
        return
    user_cart = Cart.objects.filter(user=user).first()
    if not user_cart:
        user_cart = Cart.objects.create(user=user)
    for s_item in session_cart.items.all():
        u_item, created = CartItem.objects.get_or_create(cart=user_cart, product=s_item.product)
        if not created:
            u_item.quantity += s_item.quantity
        else:
            u_item.quantity = s_item.quantity
        u_item.save()
    session_cart.delete()


# ─────────────────────────── HOME & CATALOGUE ────────────────────────────────

def home(request):
    categories = Category.objects.filter(is_active=True, parent=None)
    featured_products = Product.objects.filter(is_featured=True, is_available=True).select_related('category')[:8]
    new_products = Product.objects.filter(is_new=True, is_available=True).select_related('category')[:8]
    banners = Banner.objects.filter(is_active=True)[:5]
    popular_products = Product.objects.filter(is_available=True).order_by('-views').select_related('category')[:8]
    sale_products = Product.objects.filter(
        is_available=True, old_price__isnull=False
    ).select_related('category')[:8]
    return render(request, 'shop/home.html', {
        'categories': categories,
        'featured_products': featured_products,
        'new_products': new_products,
        'banners': banners,
        'popular_products': popular_products,
        'sale_products': sale_products,
    })


def product_list(request):
    products = Product.objects.filter(is_available=True).select_related('category')
    categories = Category.objects.filter(is_active=True)

    query = request.GET.get('q', '').strip()
    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query) |
            Q(brand__icontains=query) | Q(short_description__icontains=query)
        )

    category_slug = request.GET.get('category', '')
    active_category = None
    if category_slug:
        active_category = get_object_or_404(Category, slug=category_slug, is_active=True)
        products = products.filter(category=active_category)

    brand = request.GET.get('brand', '')
    if brand:
        products = products.filter(brand__icontains=brand)

    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    try:
        if min_price:
            products = products.filter(price__gte=float(min_price))
    except ValueError:
        pass
    try:
        if max_price:
            products = products.filter(price__lte=float(max_price))
    except ValueError:
        pass

    in_stock = request.GET.get('in_stock', '')
    if in_stock == '1':
        products = products.filter(stock__gt=0)

    sort = request.GET.get('sort', 'newest')
    sort_map = {
        'price_asc': 'price', 'price_desc': '-price',
        'name': 'name', 'newest': '-created_at',
        'popular': '-views', 'sales': '-sales_count',
    }
    products = products.order_by(sort_map.get(sort, '-created_at'))
    total_count = products.count()

    paginator = Paginator(products, 12)
    page_obj = paginator.get_page(request.GET.get('page'))

    wishlist_ids = []
    if request.user.is_authenticated:
        wishlist_ids = list(
            Wishlist.objects.filter(user=request.user).values_list('product_id', flat=True)
        )

    return render(request, 'shop/product_list.html', {
        'products': page_obj, 'page_obj': page_obj,
        'categories': categories, 'active_category': active_category,
        'query': query, 'sort': sort,
        'min_price': min_price, 'max_price': max_price,
        'total_count': total_count, 'in_stock': in_stock,
        'brand': brand, 'wishlist_ids': wishlist_ids,
    })


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    products = Product.objects.filter(category=category, is_available=True).select_related('category')
    subcategories = category.children.filter(is_active=True)

    sort = request.GET.get('sort', 'newest')
    sort_map = {
        'price_asc': 'price', 'price_desc': '-price',
        'name': 'name', 'newest': '-created_at', 'popular': '-views',
    }
    products = products.order_by(sort_map.get(sort, '-created_at'))
    total_count = products.count()

    paginator = Paginator(products, 12)
    page_obj = paginator.get_page(request.GET.get('page'))

    wishlist_ids = []
    if request.user.is_authenticated:
        wishlist_ids = list(
            Wishlist.objects.filter(user=request.user).values_list('product_id', flat=True)
        )

    return render(request, 'shop/category_detail.html', {
        'category': category,
        'products': page_obj, 'page_obj': page_obj,
        'subcategories': subcategories, 'sort': sort,
        'total_count': total_count, 'wishlist_ids': wishlist_ids,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_available=True)
    Product.objects.filter(pk=product.pk).update(views=F('views') + 1)
    product.refresh_from_db(fields=['views'])

    related_products = Product.objects.filter(
        category=product.category, is_available=True
    ).exclude(id=product.id).select_related('category')[:4]

    reviews = product.reviews.filter(is_approved=True).select_related('user').order_by('-created_at')
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0

    review_form = ReviewForm()
    user_review = None
    in_wishlist = False

    if request.user.is_authenticated:
        user_review = Review.objects.filter(product=product, user=request.user).first()
        in_wishlist = Wishlist.objects.filter(user=request.user, product=product).exists()

    if request.method == 'POST' and request.user.is_authenticated:
        review_form = ReviewForm(request.POST)
        if review_form.is_valid():
            Review.objects.update_or_create(
                product=product, user=request.user,
                defaults={
                    'rating': review_form.cleaned_data['rating'],
                    'comment': review_form.cleaned_data['comment'],
                }
            )
            messages.success(request, "✅ Sharhingiz qabul qilindi!")
            return redirect('shop:product_detail', slug=slug)

    return render(request, 'shop/product_detail.html', {
        'product': product,
        'related_products': related_products,
        'reviews': reviews,
        'avg_rating': round(avg_rating, 1),
        'review_count': reviews.count(),
        'review_form': review_form,
        'user_review': user_review,
        'in_wishlist': in_wishlist,
    })


def search(request):
    query = request.GET.get('q', '').strip()
    products = Product.objects.filter(is_available=True).select_related('category')
    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query) |
            Q(brand__icontains=query) | Q(category__name__icontains=query) |
            Q(short_description__icontains=query)
        )
    paginator = Paginator(products, 12)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'shop/search_results.html', {
        'products': page_obj, 'page_obj': page_obj,
        'query': query, 'total_count': products.count(),
    })


# ─────────────────────────── CART ─────────────────────────────────────────────

def cart_detail(request):
    cart = get_or_create_cart(request)
    return render(request, 'shop/cart.html', {
        'cart': cart,
        'requires_login': not request.user.is_authenticated,
    })


@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_available=True)
    cart = get_or_create_cart(request)
    try:
        quantity = max(1, int(request.POST.get('quantity', 1)))
    except (ValueError, TypeError):
        quantity = 1

    if quantity > product.stock:
        quantity = product.stock

    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity = min(cart_item.quantity + quantity, product.stock)
    else:
        cart_item.quantity = quantity
    cart_item.save()
    cart.refresh_from_db()

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': cart.total_items,
            'cart_total': str(cart.total_price),
            'message': f"✅ {product.name} savatga qo'shildi!",
        })

    messages.success(request, f"✅ '{product.name}' savatga qo'shildi!")
    return redirect(request.META.get('HTTP_REFERER', '/'))


@require_POST
def remove_from_cart(request, item_id):
    cart = get_or_create_cart(request)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
    name = cart_item.product.name
    cart_item.delete()

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        cart.refresh_from_db()
        return JsonResponse({
            'success': True,
            'cart_count': cart.total_items,
            'cart_total': str(cart.total_price),
        })

    messages.info(request, f"'{name}' savatdan olib tashlandi.")
    return redirect('shop:cart_detail')


@require_POST
def update_cart(request, item_id):
    cart = get_or_create_cart(request)
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
    try:
        quantity = int(request.POST.get('quantity', 1))
    except (ValueError, TypeError):
        quantity = 1

    if quantity > 0:
        cart_item.quantity = min(quantity, cart_item.product.stock)
        cart_item.save()
    else:
        cart_item.delete()

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        cart.refresh_from_db()
        return JsonResponse({
            'success': True,
            'cart_count': cart.total_items,
            'cart_total': str(cart.total_price),
            'item_subtotal': str(cart_item.subtotal) if quantity > 0 else '0',
        })

    return redirect('shop:cart_detail')


# ─────────────────────────── CHECKOUT ────────────────────────────────────────

def _parse_gps(value):
    """GPS koordinatani xavfsiz o'qib, 7 kasrga yumaloqlaydi. Xato bo'lsa None qaytaradi."""
    try:
        v = str(value).strip()
        if not v:
            return None
        return round(float(v), 7)
    except (ValueError, TypeError):
        return None


def checkout(request):
    cart = get_or_create_cart(request)

    if cart.total_items == 0:
        messages.warning(request, "⚠️ Savat bo'sh! Avval mahsulot qo'shing.")
        return redirect('shop:product_list')

    if not request.user.is_authenticated:
        messages.info(request, "Buyurtma berish uchun tizimga kiring yoki ro'yxatdan o'ting.")
        return redirect('/login/?next=/buyurtma/')

    profile = None
    try:
        profile = request.user.profile
    except UserProfile.DoesNotExist:
        pass

    initial = {
        'full_name': request.user.get_full_name() or request.user.username,
        'email': request.user.email,
        'phone': profile.phone if profile else '',
        'city': profile.city if profile else 'Toshkent',
        'address': profile.address if profile else '',
    }

    # Kupon
    coupon = None
    coupon_code = request.session.get('coupon_code', '')
    if coupon_code:
        try:
            coupon = Coupon.objects.get(code=coupon_code)
            if not coupon.is_valid:
                coupon = None
                del request.session['coupon_code']
        except Coupon.DoesNotExist:
            coupon = None

    discount_amount = 0
    if coupon:
        if coupon.discount_type == 'percent':
            discount_amount = cart.total_price * coupon.discount_value / 100
        else:
            discount_amount = min(coupon.discount_value, cart.total_price)

    final_total = max(0, cart.total_price - discount_amount)
    form = OrderForm(request.POST or None, initial=initial)

    if request.method == 'POST':
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.subtotal = cart.total_price
            order.discount_amount = discount_amount
            order.delivery_cost = 0
            order.total_price = final_total

            # GPS koordinatalar — faqat request.POST dan o'qiymiz, forma validatsiyasidan o'tkazmaymiz
            lat = _parse_gps(request.POST.get('latitude', ''))
            lng = _parse_gps(request.POST.get('longitude', ''))
            loc_addr = request.POST.get('location_address', '').strip()[:500]

            if lat is not None and lng is not None:
                order.latitude = lat
                order.longitude = lng
                order.location_address = loc_addr
            else:
                order.latitude = None
                order.longitude = None
                order.location_address = ''

            order.save()

            # OrderItems
            for item in cart.items.all():
                img_url = ''
                if item.product.image:
                    try:
                        img_url = item.product.image.url
                    except Exception:
                        pass
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    product_name=item.product.name,
                    product_image=img_url,
                    price=item.product.price,
                    quantity=item.quantity,
                    unit=item.product.unit,
                )
                Product.objects.filter(pk=item.product.pk).update(
                    sales_count=F('sales_count') + item.quantity,
                    stock=F('stock') - item.quantity,
                )

            if coupon:
                Coupon.objects.filter(pk=coupon.pk).update(used_count=F('used_count') + 1)
                del request.session['coupon_code']

            cart.items.all().delete()
            request.session['last_order_id'] = order.id

            if profile:
                update_fields = []
                if order.phone and not profile.phone:
                    profile.phone = order.phone
                    update_fields.append('phone')
                if order.city and not profile.city:
                    profile.city = order.city
                    update_fields.append('city')
                if update_fields:
                    profile.save(update_fields=update_fields)

            messages.success(request, f"🎉 Buyurtmangiz #{order.id} qabul qilindi!")
            return redirect('shop:order_success', order_id=order.id)

        else:
            # Xato maydonlarni ko'rsatish
            error_labels = []
            for field_name, errs in form.errors.items():
                if field_name != '__all__':
                    try:
                        lbl = form.fields[field_name].label or field_name
                        error_labels.append(str(lbl).rstrip(' *'))
                    except KeyError:
                        pass
            if error_labels:
                messages.error(request, f"⚠️ Xato maydonlar: {', '.join(error_labels)}")
            else:
                for err in form.non_field_errors():
                    messages.error(request, f"⚠️ {err}")
                if not form.non_field_errors():
                    messages.error(request, "⚠️ Iltimos, barcha majburiy maydonlarni to'ldiring.")

    return render(request, 'shop/checkout.html', {
        'cart': cart,
        'form': form,
        'coupon': coupon,
        'discount_amount': discount_amount,
        'final_total': final_total,
    })


@require_POST
def apply_coupon(request):
    code = request.POST.get('coupon_code', '').strip().upper()
    if code:
        try:
            coupon = Coupon.objects.get(code=code)
            if coupon.is_valid:
                request.session['coupon_code'] = code
                messages.success(request, f"✅ Kupon qo'llandi: {coupon}")
            else:
                messages.error(request, "❌ Kupon muddati tugagan yoki noto'g'ri.")
        except Coupon.DoesNotExist:
            messages.error(request, "❌ Bunday kupon topilmadi.")
    return redirect('shop:checkout')


@require_POST
def remove_coupon(request):
    if 'coupon_code' in request.session:
        del request.session['coupon_code']
    messages.info(request, "Kupon olib tashlandi.")
    return redirect('shop:checkout')


def order_success(request, order_id):
    if request.user.is_authenticated:
        order = get_object_or_404(Order, id=order_id, user=request.user)
    else:
        recent = request.session.get('last_order_id')
        if str(order_id) != str(recent):
            return redirect('shop:home')
        order = get_object_or_404(Order, id=order_id)
    return render(request, 'shop/order_success.html', {'order': order})


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items').order_by('-created_at')
    paginator = Paginator(orders, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'shop/my_orders.html', {'orders': page_obj, 'page_obj': page_obj})


# ─────────────────────────── WISHLIST ────────────────────────────────────────

@login_required
def toggle_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    obj, created = Wishlist.objects.get_or_create(user=request.user, product=product)
    if not created:
        obj.delete()
        added = False
        msg = f"'{product.name}' istaklar ro'yxatidan olib tashlandi."
    else:
        added = True
        msg = f"✅ '{product.name}' istaklar ro'yxatiga qo'shildi!"

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'added': added, 'message': msg})

    messages.info(request, msg)
    return redirect(request.META.get('HTTP_REFERER', '/'))


@login_required
def wishlist(request):
    items = Wishlist.objects.filter(user=request.user).select_related('product', 'product__category')
    return render(request, 'shop/wishlist.html', {'items': items})


# ─────────────────────────── AUTH ────────────────────────────────────────────

def register_view(request):
    if request.user.is_authenticated:
        return redirect('shop:home')
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        merge_session_cart(request, user)
        login(request, user)
        messages.success(request, f"🎉 Xush kelibsiz, {user.first_name or user.username}!")
        next_url = request.GET.get('next', '')
        return redirect(next_url if next_url else 'shop:home')
    return render(request, 'registration/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('shop:home')
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        merge_session_cart(request, user)
        login(request, user)
        messages.success(request, f"✅ Xush kelibsiz, {user.first_name or user.username}!")
        next_url = request.GET.get('next', '')
        return redirect(next_url if next_url else 'shop:home')
    return render(request, 'registration/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, "Tizimdan chiqdingiz.")
    return redirect('shop:home')


@login_required
def profile_view(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            request.user.first_name = form.cleaned_data.get('first_name', '')
            request.user.last_name = form.cleaned_data.get('last_name', '')
            request.user.email = form.cleaned_data.get('email', '')
            request.user.save(update_fields=['first_name', 'last_name', 'email'])
            form.save()
            messages.success(request, "✅ Profil muvaffaqiyatli yangilandi!")
            return redirect('shop:profile')
    else:
        form = UserProfileForm(
            instance=profile,
            initial={
                'first_name': request.user.first_name,
                'last_name': request.user.last_name,
                'email': request.user.email,
            }
        )

    recent_orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]
    wishlist_count = Wishlist.objects.filter(user=request.user).count()

    return render(request, 'shop/profile.html', {
        'form': form,
        'profile': profile,
        'recent_orders': recent_orders,
        'wishlist_count': wishlist_count,
    })


# ─────────────────────────── NEWSLETTER ──────────────────────────────────────

def subscribe_newsletter(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        if email and '@' in email and '.' in email:
            obj, created = Newsletter.objects.get_or_create(email=email)
            if created:
                msg = "✅ Obuna bo'ldingiz!"
            elif not obj.is_active:
                obj.is_active = True
                obj.save(update_fields=['is_active'])
                msg = "✅ Obuna qayta faollashtirildi!"
            else:
                msg = "ℹ️ Siz allaqachon obunasiz."
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': msg})
            messages.success(request, msg)
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'message': "To'g'ri email kiriting."})
            messages.error(request, "Iltimos, to'g'ri email kiriting.")
    return redirect(request.META.get('HTTP_REFERER', '/'))


# ─────────────────────────── STATIC PAGES ────────────────────────────────────

def about(request):
    return render(request, 'shop/about.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_text = request.POST.get('message', '').strip()
        if name and email and message_text:
            ContactMessage.objects.create(
                name=name, phone=phone, email=email,
                subject=subject, message=message_text,
            )
            messages.success(request, "✅ Xabaringiz qabul qilindi!")
        else:
            messages.error(request, "Iltimos, barcha majburiy maydonlarni to'ldiring.")
        return redirect('shop:contact')
    return render(request, 'shop/contact.html')


# ─────────────────────────── GEOLOCATION API ─────────────────────────────────

@require_POST
def save_location(request):
    """GPS koordinatani sessiyaga va foydalanuvchi profiliga saqlash."""
    try:
        import json
        # JSON body o'qish
        try:
            data = json.loads(request.body)
        except (json.JSONDecodeError, ValueError):
            data = {}

        lat = _parse_gps(data.get('latitude', ''))
        lng = _parse_gps(data.get('longitude', ''))
        address = str(data.get('address', '') or '').strip()[:500]

        # Sessiyaga har doim saqlash
        request.session['user_latitude']  = str(lat) if lat is not None else ''
        request.session['user_longitude'] = str(lng) if lng is not None else ''
        request.session['user_location_address'] = address
        request.session.modified = True

        # Autentifikatsiya bo'lgan foydalanuvchi profiliga ham saqlash
        if request.user.is_authenticated and lat is not None and lng is not None:
            try:
                profile, _ = UserProfile.objects.get_or_create(user=request.user)
                profile.latitude         = lat
                profile.longitude        = lng
                profile.location_address = address
                profile.save(update_fields=['latitude', 'longitude', 'location_address'])
            except Exception:
                pass  # Profil saqlash xatosi umumiy muvaffaqiyatga ta'sir qilmasin

        return JsonResponse({
            'success': True,
            'address': address,
            'lat': float(lat) if lat is not None else None,
            'lng': float(lng) if lng is not None else None,
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)
