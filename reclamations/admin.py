
from django.contrib import admin
from .models import *

admin.site.register(Utilisateur)
admin.site.register(Categorie)
admin.site.register(Reclamation)
admin.site.register(Commentaire)
admin.site.register(Historique)
admin.site.register(Notification)
admin.site.register(PieceJointe)