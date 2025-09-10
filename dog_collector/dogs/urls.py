from django.urls import path
from . import views

urlpatterns = [
    path('', views.dog_index, name='dog-index'),
]