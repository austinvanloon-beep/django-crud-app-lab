from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Dog

def dog_index(request):
    # Get all dogs from the database
    dogs = Dog.objects.all()
    return render(request, 'dogs/index.html', {'dogs': dogs})