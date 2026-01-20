from django.urls import path, include
from .views import *
from . import views

urlpatterns = [
    path('', views.number_view, name='number'),
    path('', views.set_number, name='set_number'),
]