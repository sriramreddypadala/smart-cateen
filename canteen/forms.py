from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Item, ComboOffer, Order, StudentProfile


class StudentRegistrationForm(UserCreationForm):
    """Registration form for students"""
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    phone_number = forms.CharField(max_length=15, required=True)

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'phone_number', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data['email']
        if commit:
            user.save()
            # Create student profile with phone number
            StudentProfile.objects.create(
                user=user,
                phone_number=self.cleaned_data['phone_number']
            )
        return user


class ItemForm(forms.ModelForm):
    """Form for creating/editing menu items"""
    class Meta:
        model = Item
        fields = ['name', 'description', 'price', 'is_veg', 'is_fast_prep', 'stock_quantity', 'in_stock', 'image_url']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'is_veg': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_fast_prep': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'stock_quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'in_stock': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'image_url': forms.URLInput(attrs={'class': 'form-control'}),
        }


class ComboOfferForm(forms.ModelForm):
    """Form for creating/editing combos and offers"""
    items = forms.ModelMultipleChoiceField(
        queryset=Item.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=True
    )

    class Meta:
        model = ComboOffer
        fields = ['name', 'description', 'items', 'combo_price', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'combo_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class OrderFilterForm(forms.Form):
    """Form for filtering orders"""
    STATUS_CHOICES = [('', 'All Statuses')] + Order._meta.get_field('status').choices
    status = forms.ChoiceField(choices=STATUS_CHOICES, required=False, widget=forms.Select(attrs={'class': 'form-control'}))


class CheckoutForm(forms.Form):
    """Form for checkout and pickup time selection"""
    PICKUP_TIME_CHOICES = [
        ('12:00', '12:00 PM'),
        ('12:30', '12:30 PM'),
        ('1:00', '1:00 PM'),
        ('1:30', '1:30 PM'),
        ('2:00', '2:00 PM'),
        ('2:30', '2:30 PM'),
        ('3:00', '3:00 PM'),
    ]
    
    pickup_time = forms.ChoiceField(choices=PICKUP_TIME_CHOICES, widget=forms.Select(attrs={'class': 'form-control'}))
    notes = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Special instructions (optional)'})
    )
