from django.urls import path
from . import views

urlpatterns = [
      path('',views.affichage,name='librairie'),
]