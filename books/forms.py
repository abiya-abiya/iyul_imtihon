from django import forms

from books.models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            'title',
            'author',
            'description',
            'isbn',
            'genre',
            'price',
            'pages',
            'published_date',
            'cover',
            'in_stock'
        ]









