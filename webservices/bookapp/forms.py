from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    pageCount = forms.IntegerField(min_value=1, label="Page Count")

    class Meta:
        model = Book
        fields = ["title", "author", "pageCount"]