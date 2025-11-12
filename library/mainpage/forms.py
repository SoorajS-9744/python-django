from django import forms
from .models import booklist

class bookform(forms.ModelForm):
    class Meta:
        model = booklist
        fields = ['book_name', 'author', 'pub_date', 'rate']