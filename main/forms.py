from django import forms
from django.forms import ModelForm
from .models import *

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['name', 'description', 'genres', 'image_upload', 'release_date']
        labels = {
            'name': '',
            'description': '',
            'genres': 'Genres',
            'image_upload': '',
            'release_date': 'Release Date',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Movie Title'}),
            'description': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Movie Description'}),
            'genres': forms.SelectMultiple(attrs={'class':'form-control'}),
            'image_upload': forms.ClearableFileInput(attrs={'class':'form-control'}),
            'release_date': forms.DateInput(attrs={'class':'form-control', 'type':'date'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        image_upload = cleaned_data.get('image_upload')
        if not image_upload:
            raise forms.ValidationError("You must upload an image.")
        return cleaned_data

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['comment', 'rating']
        labels = {
            'comment': '',
            'rating': '',
        }
        widgets = {
            'comment': forms.Textarea(attrs={'class':'form-control bg-gray-800 text-white rounded-lg p-3 focus:ring-2 focus:ring-red-600', 'placeholder': 'Leave your comment here...', 'style': 'resize:vertical;'}),
            'rating': forms.NumberInput(attrs={'class':'form-control', 'placeholder': 'Rating'})
        }