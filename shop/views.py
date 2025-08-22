from django.shortcuts import render, get_object_or_404
from .models import Genre, Book

def home(request):
    genres = Genre.objects.all()
    books = Book.objects.select_related('genre').all()
    return render(request, 'shop/index.html', {
        'genres': genres,
        'books': books,
        'page_title': 'Barcha janrlar va kitoblar',
    })

def genre_books(request, slug):
    genre = get_object_or_404(Genre, slug=slug)
    books = genre.books.select_related('genre').all()
    genres = Genre.objects.all()  # yon panel/filtr uchun
    return render(request, 'shop/genre_books.html', {
        'genres': genres,
        'genre': genre,
        'books': books,
        'page_title': f'{genre.name} janridagi kitoblar',
    })
