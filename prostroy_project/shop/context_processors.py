from .models import Cart, Category


def cart_count(request):
    """Barcha templatlar uchun savat soni, kategoriyalar va site info"""
    count = 0
    try:
        if request.user.is_authenticated:
            cart = Cart.objects.filter(user=request.user).first()
        else:
            session_key = request.session.session_key
            cart = Cart.objects.filter(session_key=session_key, user=None).first() if session_key else None
        if cart:
            count = cart.total_items
    except Exception:
        pass

    try:
        categories = Category.objects.filter(is_active=True, parent=None).order_by('sort_order', 'name')
    except Exception:
        categories = []

    return {
        'cart_count': count,
        'categories': categories,
    }
