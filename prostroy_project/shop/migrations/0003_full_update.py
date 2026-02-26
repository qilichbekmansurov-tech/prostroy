from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('shop', '0002_contactmessage'),
    ]

    operations = [
        # Category yangilanishlari
        migrations.AddField(
            model_name='category',
            name='parent',
            field=models.ForeignKey(
                blank=True, null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name='children',
                to='shop.category',
                verbose_name='Ota kategoriya'
            ),
        ),
        migrations.AddField(
            model_name='category',
            name='is_active',
            field=models.BooleanField(default=True, verbose_name='Faol'),
        ),
        migrations.AddField(
            model_name='category',
            name='sort_order',
            field=models.PositiveIntegerField(default=0, verbose_name='Tartib raqami'),
        ),
        migrations.AlterModelOptions(
            name='category',
            options={'ordering': ['sort_order', 'name'], 'verbose_name': 'Kategoriya', 'verbose_name_plural': 'Kategoriyalar'},
        ),

        # Product yangilanishlari
        migrations.AddField(
            model_name='product',
            name='short_description',
            field=models.CharField(blank=True, max_length=500, verbose_name='Qisqa tavsif'),
        ),
        migrations.AddField(
            model_name='product',
            name='image4',
            field=models.ImageField(blank=True, null=True, upload_to='products/', verbose_name='Rasm 4'),
        ),
        migrations.AddField(
            model_name='product',
            name='min_order_qty',
            field=models.PositiveIntegerField(default=1, verbose_name='Minimal buyurtma miqdori'),
        ),
        migrations.AddField(
            model_name='product',
            name='sku',
            field=models.CharField(blank=True, max_length=100, null=True, unique=True, verbose_name='Artikul (SKU)'),
        ),
        migrations.AddField(
            model_name='product',
            name='length',
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=8, null=True, verbose_name='Uzunligi (m)'),
        ),
        migrations.AddField(
            model_name='product',
            name='width',
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=8, null=True, verbose_name='Kengligi (m)'),
        ),
        migrations.AddField(
            model_name='product',
            name='height',
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=8, null=True, verbose_name='Balandligi (m)'),
        ),
        migrations.AddField(
            model_name='product',
            name='meta_title',
            field=models.CharField(blank=True, max_length=200, verbose_name='SEO sarlavha'),
        ),
        migrations.AddField(
            model_name='product',
            name='meta_description',
            field=models.CharField(blank=True, max_length=300, verbose_name='SEO tavsif'),
        ),
        migrations.AddField(
            model_name='product',
            name='sales_count',
            field=models.PositiveIntegerField(default=0, verbose_name='Sotilganlar soni'),
        ),

        # Review yangilanishlari
        migrations.AddField(
            model_name='review',
            name='is_approved',
            field=models.BooleanField(default=True, verbose_name='Tasdiqlangan'),
        ),
        migrations.AddField(
            model_name='review',
            name='updated_at',
            field=models.DateTimeField(auto_now=True),
        ),

        # Cart session_key — db_index qo'shish
        migrations.AlterField(
            model_name='cart',
            name='session_key',
            field=models.CharField(blank=True, db_index=True, max_length=40, null=True),
        ),
        migrations.AddField(
            model_name='cartitem',
            name='added_at',
            field=models.DateTimeField(auto_now_add=True, null=True),
        ),
        migrations.AlterUniqueTogether(
            name='cartitem',
            unique_together={('cart', 'product')},
        ),

        # Order yangilanishlari
        migrations.AddField(
            model_name='order',
            name='latitude',
            field=models.DecimalField(blank=True, decimal_places=7, max_digits=10, null=True, verbose_name='Kenglik (GPS)'),
        ),
        migrations.AddField(
            model_name='order',
            name='longitude',
            field=models.DecimalField(blank=True, decimal_places=7, max_digits=10, null=True, verbose_name='Uzunlik (GPS)'),
        ),
        migrations.AddField(
            model_name='order',
            name='location_address',
            field=models.TextField(blank=True, verbose_name='GPS manzili'),
        ),
        migrations.AddField(
            model_name='order',
            name='zip_code',
            field=models.CharField(blank=True, max_length=20, verbose_name='Pochta indeksi'),
        ),
        migrations.AddField(
            model_name='order',
            name='delivery_type',
            field=models.CharField(
                choices=[('delivery', 'Yetkazib berish'), ('pickup', "O'zi olib ketish")],
                default='delivery', max_length=20, verbose_name='Yetkazib berish turi'
            ),
        ),
        migrations.AddField(
            model_name='order',
            name='delivery_date',
            field=models.DateField(blank=True, null=True, verbose_name='Yetkazib berish sanasi'),
        ),
        migrations.AddField(
            model_name='order',
            name='is_paid',
            field=models.BooleanField(default=False, verbose_name="To'langan"),
        ),
        migrations.AddField(
            model_name='order',
            name='subtotal',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=12, verbose_name='Mahsulotlar narxi'),
        ),
        migrations.AddField(
            model_name='order',
            name='delivery_cost',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name='Yetkazib berish narxi'),
        ),
        migrations.AddField(
            model_name='order',
            name='discount_amount',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10, verbose_name='Chegirma miqdori'),
        ),
        migrations.AddField(
            model_name='order',
            name='tracking_number',
            field=models.CharField(blank=True, max_length=100, verbose_name='Kuzatuv raqami'),
        ),
        migrations.AlterField(
            model_name='order',
            name='payment_method',
            field=models.CharField(
                choices=[('cash', 'Naqd pul'), ('card', 'Karta'),
                         ('transfer', "Bank o'tkazmasi"), ('online', "Online to'lov")],
                default='cash', max_length=20, verbose_name="To'lov usuli"
            ),
        ),

        # OrderItem yangilanishlari
        migrations.AddField(
            model_name='orderitem',
            name='product_image',
            field=models.CharField(blank=True, max_length=500, verbose_name='Mahsulot rasmi URL'),
        ),
        migrations.AddField(
            model_name='orderitem',
            name='unit',
            field=models.CharField(default='dona', max_length=50, verbose_name="O'lchov birligi"),
        ),

        # ContactMessage yangilanishi
        migrations.AddField(
            model_name='contactmessage',
            name='reply',
            field=models.TextField(blank=True, verbose_name='Javob'),
        ),

        # Banner yangilanishi
        migrations.AddField(
            model_name='banner',
            name='button_text',
            field=models.CharField(blank=True, default="Ko'rish", max_length=100, verbose_name='Tugma matni'),
        ),

        # Yangi modellar
        migrations.CreateModel(
            name='UserProfile',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('phone', models.CharField(blank=True, max_length=20, verbose_name='Telefon')),
                ('avatar', models.ImageField(blank=True, null=True, upload_to='avatars/', verbose_name='Rasm')),
                ('address', models.TextField(blank=True, verbose_name='Manzil')),
                ('city', models.CharField(blank=True, max_length=100, verbose_name='Shahar')),
                ('latitude', models.DecimalField(blank=True, decimal_places=7, max_digits=10, null=True, verbose_name='Kenglik')),
                ('longitude', models.DecimalField(blank=True, decimal_places=7, max_digits=10, null=True, verbose_name='Uzunlik')),
                ('location_address', models.TextField(blank=True, verbose_name='Joylashuv manzili')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('user', models.OneToOneField(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='profile',
                    to='auth.user'
                )),
            ],
            options={
                'verbose_name': 'Foydalanuvchi profili',
                'verbose_name_plural': 'Foydalanuvchi profillari',
            },
        ),

        migrations.CreateModel(
            name='Wishlist',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('user', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='wishlist',
                    to='auth.user',
                    verbose_name='Foydalanuvchi'
                )),
                ('product', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='wishlisted_by',
                    to='shop.product',
                    verbose_name='Mahsulot'
                )),
            ],
            options={
                'verbose_name': "Istaklar ro'yxati",
                'verbose_name_plural': "Istaklar ro'yxatlari",
                'unique_together': {('user', 'product')},
            },
        ),

        migrations.CreateModel(
            name='Coupon',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('code', models.CharField(max_length=50, unique=True, verbose_name='Kupon kodi')),
                ('discount_type', models.CharField(
                    choices=[('percent', 'Foiz'), ('fixed', 'Miqdor')],
                    default='percent', max_length=10
                )),
                ('discount_value', models.DecimalField(decimal_places=2, max_digits=10, verbose_name='Chegirma miqdori')),
                ('min_order_amount', models.DecimalField(decimal_places=2, default=0, max_digits=12, verbose_name='Minimal buyurtma summasi')),
                ('max_uses', models.PositiveIntegerField(default=100, verbose_name='Maksimal ishlatish')),
                ('used_count', models.PositiveIntegerField(default=0, verbose_name='Ishlatilgan marta')),
                ('is_active', models.BooleanField(default=True, verbose_name='Faol')),
                ('valid_from', models.DateTimeField(verbose_name='Boshlanish sanasi')),
                ('valid_until', models.DateTimeField(verbose_name='Tugash sanasi')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'verbose_name': 'Kupon',
                'verbose_name_plural': 'Kuponlar',
            },
        ),
    ]
