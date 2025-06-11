from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'input', 'placeholder': 'نام شما'}),
            'email': forms.EmailInput(attrs={'class': 'input', 'placeholder': 'ایمیل'}),
            'phone': forms.TextInput(attrs={'class': 'input', 'placeholder': 'شماره تماس'}),
            'message': forms.Textarea(attrs={'class': 'input', 'placeholder': 'پیام شما'}),
        }
