from django.urls import path
from AppCactus import views

urlpatterns = [
    path('', views.home, name= 'index'),
]