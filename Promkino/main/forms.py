from django import forms

from .models import Category, Movie

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ('title', 'poster', 'video', 'category', 'published', 'text')
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Nomi',
                'class': 'form-control'
            }),
            'poster': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'video': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control'
            }),
            'published': forms.CheckboxInput(attrs={
                'class': 'form-control'
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Kino haqida qisqacha'
            })
        }
        labels = {
            'title': 'Nomi',
            'poster': 'Poster',
            'video': 'Video',
            'category': 'Kategoriyasi',
            'published': 'Chop etilgan',
            'text': 'Kino haqida'
        }

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ('name',)
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Kategoriya'
            })
        }
        labels = {
            'name': 'Kategoriya nomi'
        }
