from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model
from .models import UserProfile, Address

User = get_user_model()

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=20, required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'phone', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            UserProfile.objects.create(user=user, phone=self.cleaned_data['phone'])
        return user

class LoginForm(AuthenticationForm):
    username = forms.CharField(label="شماره موبایل", max_length=20)

class ProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ('phone',)
        widgets = {
            'phone': forms.TextInput(attrs={'class': 'border rounded p-2 w-full'}),
        }

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ('title', 'street', 'city', 'postal_code', 'country')
        widgets = {
            field: forms.TextInput(attrs={'class': 'border rounded p-2 w-full'})
            for field in fields
        }
