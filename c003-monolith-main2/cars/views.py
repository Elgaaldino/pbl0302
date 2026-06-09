from django.shortcuts import render
from .models import TBCars

def index(request):
    return render(request, 'index.html', {
        'appType': 'Django'
    })

def readcar(request):
    rows = TBCars.objects.all()

    return render(request, 'readcar.html', {
        'rows': rows,
        'appType': 'Django'
    })