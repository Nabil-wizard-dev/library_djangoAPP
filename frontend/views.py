from django.shortcuts import render
from backend.models import *


# Create your views here.

def affichage(request):
    livres = Livres.objects.all()
    
    context = {'livres': livres}
    return render(request , 'affichage.html' , context)
