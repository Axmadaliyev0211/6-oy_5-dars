from django.shortcuts import render
from django.http import HttpResponse,HttpRequest

from .models import Brand,Car



def home(request: HttpRequest):
    brands = Brand.objects.all()
    cars = Car.objects.all()
    
    context = {
        'brands': brands,
        'cars': cars,
        'title': "Brandlar"
        
    }
    
    return render(request, 'main/index.html', context)


def car_detail(request, car_id):
    car = Car.objects.get(id=car_id)
    
    context = {
        'car': car,
        'title': car.name
    }
    
    return render(request, 'main/detail.html', context)


def car_by_brand(request, brand_id):
    brands = Brand.objects.all()
    brand = Brand.objects.get(id=brand_id)
    cars = Car.objects.filter(brand_id=brand_id)
    
    context = {
        'brands': brands,
        'cars': cars,
        'title': brand.name
        
    }
    
    return render(request, 'main/index.html', context)


