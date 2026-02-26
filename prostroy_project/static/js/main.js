// ProStroy — Asosiy JavaScript

document.addEventListener('DOMContentLoaded', function () {

    // ── 1. Messages auto-hide ──────────────────────────────────────────
    document.querySelectorAll('.alert').forEach(alert => {
        setTimeout(() => {
            alert.style.transition = 'all 0.4s';
            alert.style.opacity = '0';
            alert.style.transform = 'translateX(110%)';
            setTimeout(() => alert.remove(), 400);
        }, 4500);
    });

    // ── 2. Quantity control (product detail) ─────────────────────────
    document.querySelectorAll('.qty-btn').forEach(btn => {
        btn.addEventListener('click', function () {
            const input = this.parentElement.querySelector('input[type="number"]');
            if (!input) return;
            const current = parseInt(input.value) || 1;
            const min = parseInt(input.min) || 1;
            const max = parseInt(input.max) || 9999;
            if (this.dataset.action === 'plus') {
                input.value = Math.min(current + 1, max);
            } else {
                input.value = Math.max(current - 1, min);
            }
        });
    });

    // ── 3. AJAX Add to cart ───────────────────────────────────────────
    document.querySelectorAll('.add-to-cart-form').forEach(form => {
        form.addEventListener('submit', function (e) {
            e.preventDefault();
            const btn = this.querySelector('button[type="submit"]');
            if (btn) { btn.disabled = true; btn.textContent = '⏳'; }

            fetch(this.action, {
                method: 'POST',
                body: new FormData(this),
                headers: { 'X-Requested-With': 'XMLHttpRequest' }
            })
                .then(r => r.json())
                .then(data => {
                    if (data.success) {
                        showToast(data.message, 'success');
                        updateCartBadge(data.cart_count);
                        if (btn) {
                            btn.textContent = '✅ Qo\'shildi!';
                            setTimeout(() => {
                                btn.disabled = false;
                                btn.textContent = '🛒 Savatga qo\'shish';
                            }, 1500);
                        }
                    }
                })
                .catch(() => {
                    if (btn) { btn.disabled = false; btn.textContent = '🛒 Savatga qo\'shish'; }
                    form.submit();
                });
        });
    });

    // ── 4. Image gallery ─────────────────────────────────────────────
    const thumbs = document.querySelectorAll('.thumb-img');
    const mainImg = document.querySelector('.main-img');
    thumbs.forEach(thumb => {
        thumb.addEventListener('click', function () {
            thumbs.forEach(t => t.classList.remove('active'));
            this.classList.add('active');
            if (mainImg) {
                mainImg.style.opacity = '0';
                setTimeout(() => {
                    mainImg.src = this.querySelector('img').src;
                    mainImg.style.opacity = '1';
                }, 150);
            }
        });
    });

    // ── 5. Scroll to top ─────────────────────────────────────────────
    const scrollBtn = document.getElementById('scrollTop');
    if (scrollBtn) {
        window.addEventListener('scroll', () => {
            scrollBtn.style.display = window.scrollY > 400 ? 'flex' : 'none';
        });
        scrollBtn.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // ── 6. Star rating (review form) ─────────────────────────────────
    const stars = document.querySelectorAll('.star-rating .star');
    const ratingInput = document.getElementById('rating-input');
    stars.forEach(star => {
        star.addEventListener('mouseover', function () {
            const val = this.dataset.value;
            stars.forEach(s => {
                s.textContent = parseInt(s.dataset.value) <= parseInt(val) ? '⭐' : '☆';
            });
        });
        star.addEventListener('click', function () {
            const val = this.dataset.value;
            if (ratingInput) ratingInput.value = val;
            stars.forEach(s => {
                s.classList.toggle('selected', parseInt(s.dataset.value) <= parseInt(val));
            });
        });
    });
    document.querySelector('.star-rating')?.addEventListener('mouseleave', function () {
        const selected = ratingInput?.value || 0;
        stars.forEach(s => {
            s.textContent = parseInt(s.dataset.value) <= parseInt(selected) ? '⭐' : '☆';
        });
    });

    // ── 7. Mobile menu toggle ─────────────────────────────────────────
    const menuToggle = document.getElementById('menu-toggle');
    const mobileNav = document.getElementById('mobile-nav');
    if (menuToggle && mobileNav) {
        menuToggle.addEventListener('click', () => {
            mobileNav.classList.toggle('open');
        });
    }
});

// ── Wishlist toggle ────────────────────────────────────────────────────────
function toggleWishlist(productId, btn) {
    fetch(`/istaklarim/toggle/${productId}/`, {
        method: 'POST',
        headers: {
            'X-Requested-With': 'XMLHttpRequest',
            'X-CSRFToken': getCsrfToken(),
        }
    })
        .then(r => r.json())
        .then(data => {
            if (data.success) {
                btn.innerHTML = data.added ? '❤️' : '🤍';
                btn.classList.toggle('active', data.added);
                showToast(data.message, data.added ? 'success' : 'info');
            }
        })
        .catch(() => showToast('Xato yuz berdi', 'error'));
}

// ── Cart badge update ──────────────────────────────────────────────────────
function updateCartBadge(count) {
    document.querySelectorAll('.cart-badge').forEach(el => {
        el.textContent = count;
        el.style.display = count > 0 ? 'flex' : 'none';
    });
}

// ── Toast notification ────────────────────────────────────────────────────
function showToast(message, type = 'success') {
    let container = document.querySelector('.messages-container');
    if (!container) {
        container = document.createElement('div');
        container.className = 'messages-container';
        document.body.appendChild(container);
    }
    const icons = { success: '✅', error: '❌', warning: '⚠️', info: 'ℹ️' };
    const toast = document.createElement('div');
    toast.className = `alert alert-${type}`;
    toast.style.cssText = 'transition: all 0.4s;';
    toast.innerHTML = `${icons[type] || 'ℹ️'} ${message}`;
    container.appendChild(toast);

    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateX(110%)';
        setTimeout(() => toast.remove(), 400);
    }, 3500);
}

// ── CSRF token helper ─────────────────────────────────────────────────────
function getCsrfToken() {
    const cookie = document.cookie.split(';').find(c => c.trim().startsWith('csrftoken='));
    return cookie ? cookie.split('=')[1].trim() : '';
}

// ── Number formatter ──────────────────────────────────────────────────────
function formatNum(n) {
    return parseInt(parseFloat(n)).toLocaleString('uz-UZ');
}
