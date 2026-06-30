# Importation du module forms de Django
from django import forms

# Importation du modèle Client
from .models import Client


# Formulaire de gestion des clients
class ClientForm(forms.ModelForm):

    # Classe Meta permettant de configurer le formulaire
    class Meta:

        # Modèle associé au formulaire
        model = Client

        # Champs à afficher
        fields = [
            'nom',
            'prenoms',
            'telephone',
            'email',
            'sexe'
        ]

        # Personnalisation de l'apparence des champs
        widgets = {

            # Champ Nom
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Saisir le nom'
            }),

            # Champ Prénoms
            'prenoms': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Saisir les prénoms'
            }),

            # Champ Téléphone
            'telephone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Saisir le numéro de téléphone'
            }),

            # Champ Email
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Saisir l’adresse e-mail'
            }),

            # Champ Sexe
            'sexe': forms.Select(attrs={
                'class': 'form-control'
            }),
        }