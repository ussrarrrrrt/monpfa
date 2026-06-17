from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Utilisateur, CategorieReclamation, Priorite, Reclamation, Commentaire, HistoriqueAction

class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Informations Spécifiques', {'fields': ('role', 'telephone')}),
    )

admin.site.register(Utilisateur, CustomUserAdmin)
admin.site.register(CategorieReclamation)
admin.site.register(Priorite)
admin.site.register(Reclamation)
admin.site.register(Commentaire)
admin.site.register(HistoriqueAction)