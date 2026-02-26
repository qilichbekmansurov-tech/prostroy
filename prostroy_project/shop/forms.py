from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Order, Review, UserProfile


class OrderForm(forms.ModelForm):
    """
    Buyurtma formasi.
    latitude, longitude, location_address — formadan OLIB TASHLANDI,
    ular views.py da request.POST orqali qayta ishlanadi.
    """

    # address va city — delivery_type=pickup bo'lsa majburiy emas
    address = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': "Ko'cha, uy raqami, kvartira...",
            'id': 'address-input',
        }),
        label='Manzil *',
    )
    city = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Toshkent',
        }),
        label='Shahar *',
    )

    class Meta:
        model = Order
        fields = [
            'full_name', 'phone', 'email',
            'city', 'address', 'zip_code',
            'delivery_type', 'delivery_date',
            'payment_method', 'note',
            # latitude, longitude, location_address — bu yerda YO'Q,
            # views.py da request.POST dan o'qiladi
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ism va familiyangiz',
                'autocomplete': 'name',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+998 90 123 45 67',
                'autocomplete': 'tel',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'email@example.com',
                'autocomplete': 'email',
            }),
            'zip_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '100000',
            }),
            'delivery_type': forms.RadioSelect(attrs={'class': 'delivery-radio'}),
            'delivery_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
            'payment_method': forms.RadioSelect(attrs={'class': 'payment-radio'}),
            'note': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': "Qo'shimcha izoh (ixtiyoriy)",
            }),
        }
        labels = {
            'full_name': "To'liq ism *",
            'phone': 'Telefon *',
            'email': 'Email',
            'zip_code': 'Pochta indeksi',
            'delivery_type': 'Yetkazib berish turi',
            'delivery_date': 'Yetkazib berish sanasi',
            'payment_method': "To'lov usuli *",
            'note': 'Izoh',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['email'].required = False
        self.fields['zip_code'].required = False
        self.fields['delivery_date'].required = False
        self.fields['note'].required = False

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        if not phone:
            raise forms.ValidationError("Telefon raqam kiritish majburiy.")
        digits = ''.join(filter(str.isdigit, phone))
        if len(digits) < 9:
            raise forms.ValidationError("Telefon raqam to'g'ri formatda kiriting.")
        return phone

    def clean_full_name(self):
        full_name = self.cleaned_data.get('full_name', '').strip()
        if not full_name:
            raise forms.ValidationError("Ism va familiyangizni kiriting.")
        return full_name

    def clean(self):
        cleaned_data = super().clean()
        delivery_type = cleaned_data.get('delivery_type', 'delivery')

        if delivery_type == 'delivery':
            if not cleaned_data.get('address', '').strip():
                self.add_error('address', "Yetkazib berish manzilini kiriting.")
            if not cleaned_data.get('city', '').strip():
                self.add_error('city', "Shaharni kiriting.")
        else:
            # O'zi olib ketish — avtomatik to'ldirish
            if not cleaned_data.get('address', '').strip():
                cleaned_data['address'] = "O'zi olib ketish (do'kondan)"
            if not cleaned_data.get('city', '').strip():
                cleaned_data['city'] = "Toshkent"

        if not cleaned_data.get('payment_method'):
            cleaned_data['payment_method'] = 'cash'

        return cleaned_data


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.HiddenInput(),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Mahsulot haqida fikringizni yozing...',
            }),
        }
        labels = {
            'rating': 'Reyting',
            'comment': 'Sharh',
        }


class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': ' ',
            'autocomplete': 'email',
        }),
        label="Email *",
    )
    first_name = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': ' ',
            'autocomplete': 'given-name',
        }),
        label="Ism *",
    )
    last_name = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': ' ',
            'autocomplete': 'family-name',
        }),
        label="Familiya *",
    )
    phone = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': ' ',
            'autocomplete': 'tel',
        }),
        label="Telefon",
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'phone', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': ' ',
                'autocomplete': 'username',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': ' '})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': ' '})
        self.fields['username'].label = "Foydalanuvchi nomi *"
        self.fields['password1'].label = "Parol *"
        self.fields['password2'].label = "Parolni tasdiqlash *"

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Bu email allaqachon ro'yxatdan o'tgan.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
            UserProfile.objects.get_or_create(
                user=user,
                defaults={'phone': self.cleaned_data.get('phone', '')}
            )
        return user


class UserProfileForm(forms.ModelForm):
    first_name = forms.CharField(
        max_length=50, required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        label="Ism"
    )
    last_name = forms.CharField(
        max_length=50, required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        label="Familiya"
    )
    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={'class': 'form-control'}),
        label="Email"
    )

    class Meta:
        model = UserProfile
        fields = ['phone', 'address', 'city', 'avatar']
        widgets = {
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+998 90 123 45 67'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'avatar': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'phone': 'Telefon',
            'address': 'Manzil',
            'city': 'Shahar',
            'avatar': 'Profil rasmi',
        }


class NewsletterForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email manzilingiz',
        })
    )
