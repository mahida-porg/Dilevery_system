from django.shortcuts import render
from .models import Drivers

def support(request):
    drivers = Drivers.objects.all()   # variable = lowercase
    return render(request, "support.html", {"drivers": drivers})