from django.contrib import admin       # importer admin
from .models import Feature            # importer ton modèle Feature

# enregistrer le modèle pour l'interface admin
admin.site.register(Feature)
