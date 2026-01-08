"""django_project URL Configuration"""
from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('quotes/', views.quotes_list, name='quotes_list'),
    path('', views.home, name='home'),
]