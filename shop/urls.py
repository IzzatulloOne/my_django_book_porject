from django.urls import path
from . import views
from django.conf.urls.static import static
from config import settings

urlpatterns = [
    path('', views.home, name='home'),                              # barcha janrlar + barcha kitoblar
    path('genre/<slug:slug>/', views.genre_books, name='genre_books'),  # janr bo‘yicha filtrlash
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
