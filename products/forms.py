from django import forms

SORT_CHOICES = [
    ('price_asc', 'کمترین قیمت'),
    ('price_desc', 'بیشترین قیمت'),
]

class ProductFilterForm(forms.Form):
    q = forms.CharField(label="جست‌وجو", required=False,
                        widget=forms.TextInput(attrs={'placeholder': 'جست‌وجو...', 'class':'border rounded p-2'}))
    category = forms.CharField(widget=forms.HiddenInput(), required=False)
    sort = forms.ChoiceField(label="مرتب‌سازی", choices=SORT_CHOICES, required=False)
