
# from django.contrib import admin
from django.urls import path
from .views import BookListCreateAPIView, AddNumberAPI, RegisterAPIView, LoginAPIView

urlpatterns = [
    path('books/', BookListCreateAPIView.as_view(),name='book-list-create'),
    path('add/', AddNumberAPI.as_view(), name='add'),
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
]
