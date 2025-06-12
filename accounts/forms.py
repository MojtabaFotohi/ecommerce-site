# from django import forms
# from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
# from django.contrib.auth import get_user_model
# from .models import UserProfile, Address

# User = get_user_model()

# class SignUpForm(UserCreationForm):
#     email = forms.EmailField(required=True)
#     phone = forms.CharField(max_length=20, required=True)

#     class Meta:
#         model = User
#         fields = ('username', 'email', 'password1', 'password2')

#     def save(self, commit=True):
#         user = super().save(commit=False)
#         user.email = self.cleaned_data['email']
#         if commit:
#             user.save()
#             # به جای ایجاد UserProfile، فقط phone رو آپدیت می‌کنیم
#             profile, created = UserProfile.objects.get_or_create(user=user)
#             profile.phone = self.cleaned_data['phone']
#             profile.save()
#         return user

# class LoginForm(AuthenticationForm):
#     username = forms.CharField(label="نام کاربری", max_length=150)

# class ProfileForm(forms.ModelForm):
#     class Meta:
#         model = UserProfile
#         fields = ('phone',)
#         widgets = {
#             'phone': forms.TextInput(attrs={'class': 'border rounded p-2 w-full'}),
#         }

# class AddressForm(forms.ModelForm):
#     class Meta:
#         model = Address
#         fields = ('title', 'street', 'city', 'postal_code', 'country')
#         widgets = {
#             field: forms.TextInput(attrs={'class': 'border rounded p-2 w-full'})
#             for field in fields
#         }










from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model
from .models import UserProfile, Address

User = get_user_model()

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True, label="ایمیل")
    phone = forms.CharField(max_length=20, required=True, label="شماره تلفن")
    password1 = forms.CharField(
        label="رمز عبور",
        widget=forms.PasswordInput(attrs={'class': 'border rounded p-2 w-full'}),
        strip=False,
    )
    password2 = forms.CharField(
        label="تأیید رمز عبور",
        widget=forms.PasswordInput(attrs={'class': 'border rounded p-2 w-full'}),
        strip=False,
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'phone')
        labels = {
            'username': 'نام کاربری',
            'email': 'ایمیل',
            'phone': 'شماره تلفن',
            'password1': 'رمز عبور',
            'password2': 'تأیید رمز عبور',
        }
        widgets = {
            'username': forms.TextInput(attrs={'class': 'border rounded p-2 w-full'}),
            'email': forms.EmailInput(attrs={'class': 'border rounded p-2 w-full'}),
            'phone': forms.TextInput(attrs={'class': 'border rounded p-2 w-full'}),
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            profile, created = UserProfile.objects.get_or_create(user=user)
            profile.phone = self.cleaned_data['phone']
            profile.save()
        return user

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="نام کاربری",
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'border rounded p-2 w-full',
            'placeholder': 'نام کاربری خود را وارد کنید',
        })
    )
    password = forms.CharField(
        label="رمز عبور",
        widget=forms.PasswordInput(attrs={
            'class': 'border rounded p-2 w-full',
            'placeholder': 'رمز عبور خود را وارد کنید',
        }),
        strip=False,
    )

    class Meta:
        fields = ('username', 'password')
        labels = {
            'username': 'نام کاربری',
            'password': 'رمز عبور',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].error_messages = {
            'required': 'لطفاً نام کاربری را وارد کنید.',
            'invalid': 'نام کاربری نامعتبر است.',
        }
        self.fields['password'].error_messages = {
            'required': 'لطفاً رمز عبور را وارد کنید.',
        }

class ProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ('phone',)
        widgets = {
            'phone': forms.TextInput(attrs={'class': 'border rounded p-2 w-full'}),
        }
        labels = {
            'phone': 'شماره تلفن',
        }

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ('title', 'street', 'city', 'postal_code', 'country')
        widgets = {
            field: forms.TextInput(attrs={'class': 'border rounded p-2 w-full'})
            for field in fields
        }
        labels = {
            'title': 'عنوان آدرس',
            'street': 'خیابان',
            'city': 'شهر',
            'postal_code': 'کد پستی',
            'country': 'کشور',
        }