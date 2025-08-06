from django import forms
from .models import BookCategory, Book

class BookCategoryForm(forms.ModelForm):
    class Meta:
        model = BookCategory
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Business Analytics, Python Programming, Data Science, Mathematics'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'e.g., Books focused on business intelligence, analytics, and data-driven decision making'
            })
        }

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'subtitle', 'author', 'publisher', 'publish_date', 'category', 'distribution_expenses']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Introduction to Business Analytics'
            }),
            'subtitle': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., A Comprehensive Guide for Beginners (optional)'
            }),
            'author': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., John Smith, Dr. Sarah Johnson'
            }),
            'publisher': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., TechBooks Inc., Academic Press'
            }),
            'publish_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control'
            }),
            'distribution_expenses': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., 25.50, 150.00, 299.99',
                'step': '0.01',
                'min': '0.01'
            })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make category field required and add empty choice
        self.fields['category'].empty_label = "Select a category"
        self.fields['category'].required = True 