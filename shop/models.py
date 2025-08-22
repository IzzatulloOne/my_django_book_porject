from django.db import models
from django.urls import reverse

class Genre(models.Model):
    name = models.CharField('Nomi', max_length=100, unique=True)
    slug = models.SlugField('Slug', max_length=120, unique=True)

    class Meta:
        verbose_name = 'Janr'
        verbose_name_plural = 'Janrlar'
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('genre_books', args=[self.slug])


class Book(models.Model):
    title = models.CharField('Sarlavha', max_length=200)
    slug = models.SlugField('Slug', max_length=220, unique=True)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, related_name='books', verbose_name='Janr')
    author = models.CharField('Muallif', max_length=150, blank=True)
    price = models.DecimalField('Narx', max_digits=10, decimal_places=2, default=0)
    cover = models.ImageField('Muqova', upload_to='covers/', blank=True, null=True)  # 95–100 ball uchun
    description = models.TextField('Ta\'rif', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Kitob'
        verbose_name_plural = 'Kitoblar'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('home') + f'#book-{self.slug}'
