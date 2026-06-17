# reclamations/forms.py
from django import forms
from .models import Reclamation

class ReclamationForm(forms.ModelForm):
    class Meta:
        model = Reclamation
        # Le client ne choisit que ces 4 champs (le reste est automatique)
        fields = ['titre', 'description', 'categorie', 'priorite']
        
        # On injecte des classes Bootstrap pour que ce soit joli
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Problème de connexion au tableau de bord'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Décrivez précisément votre problème...'}),
            'categorie': forms.Select(attrs={'class': 'form-control'}),
            'priorite': forms.Select(attrs={'class': 'form-control'}),
        }