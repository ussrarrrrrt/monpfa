
from django import forms
from .models import Reclamation

class ReclamationForm(forms.ModelForm):

    class Meta:
        model = Reclamation

        fields = [
            'objet',
            'description',
            'categorie',
            'priorite'
        ]

        widgets = {
            'objet': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ex: Problème de connexion au tableau de bord'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5,
                    'placeholder': 'Décrivez précisément votre problème...'
                }
            ),

            'categorie': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'priorite': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),
        }

