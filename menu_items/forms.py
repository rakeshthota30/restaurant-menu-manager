
from django import forms
from .models import Food

from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


# Food Form
class FoodForm(forms.ModelForm):

    class Meta:
        model = Food
        fields = [
            'name',
            'description',
            'price',
            'category',
            'food_type',
            'image',
            'is_available',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter food name'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter food description',
                'rows': 3
            }),

            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter price'
            }),

            'category': forms.Select(attrs={
                'class': 'form-control'
            }),

            'food_type': forms.Select(attrs={
                'class': 'form-control'
            }),

            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }


# User Registration Form
class RegisterForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email'
        })
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter username'
            }),
        }
