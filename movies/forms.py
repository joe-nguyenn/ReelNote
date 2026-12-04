from django import forms
from .models import Movie
from django.utils import timezone




class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'date_watched', 'rating', 'review']
        widgets = {
            'date_watched': forms.DateInput(attrs={'type': 'date'}),
            'rating': forms.NumberInput(attrs={'min': 1, 'max': 10}),
            'review': forms.Textarea(attrs={'rows': 4})
        }





    def clean_date_watched(self):
        date_watched = self.cleaned_data['date_watched']

        if date_watched > timezone.localdate():
            raise forms.ValidationError("Date cannot be in the future.")

        return date_watched

