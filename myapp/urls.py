from django.urls import path
from . import views  # doit importer views correctement

urlpatterns = [
    path('', views.index, name='index'),  # lien vers la vue index
]