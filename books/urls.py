from django.conf.urls.static import static
from django.urls import path

from books import views
from config import settings

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('book_detail/<int:pk>', views.book_detail, name='book_detail'),
    path('book_form/', views.create_book, name='book_form'),
    path('delete_book/<int:pk>', views.delete_book, name='delete_book'),
    path('book_form/<int:pk>/', views.book_update, name='book_update'),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)