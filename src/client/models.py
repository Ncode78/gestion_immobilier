# Import du module models de Django
# Il permet de créer des modèles (tables) dans la base de données
from django.db import models


# Définition du modèle Client
# Cette classe représente une table "Client" dans la base de données
class Client(models.Model):

    # Liste de choix pour le champ sexe
    # On impose ici deux valeurs possibles :
    # 'M' = Masculin, 'F' = Féminin
    SEXE_CHOICES = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
    ]

    # Champ nom du client
    # CharField = champ texte avec une longueur maximale de 100 caractères
    nom = models.CharField(max_length=100)

    # Champ prénoms du client
    # Permet de stocker plusieurs prénoms jusqu'à 150 caractères
    prenoms = models.CharField(max_length=150)

    # Champ numéro de téléphone
    # Stocké sous forme de texte pour garder les +, espaces, etc.
    telephone = models.CharField(max_length=20)

    # Champ email du client
    # EmailField vérifie automatiquement si le format de l'email est valide
    email = models.EmailField()

    # Champ sexe du client
    # CharField limité à 1 caractère (M ou F)
    # choices permet de restreindre les valeurs possibles selon SEXE_CHOICES
    sexe = models.CharField(max_length=1, choices=SEXE_CHOICES)

    # Méthode spéciale Python (__str__)
    # Elle définit comment afficher un objet Client dans l’admin Django
    # ou dans les interfaces
    def __str__(self):
        # Retourne le nom complet du client (nom + prénoms)
        return f"{self.nom} {self.prenoms}"