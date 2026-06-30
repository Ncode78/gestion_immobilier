# Importation de la fonction path
# Elle permet de définir les différentes routes (URL) de l'application
from django.urls import path

# Importation du fichier views.py
# Il contient les fonctions qui traitent les requêtes des utilisateurs
from . import views


# Liste des URL de l'application Client
urlpatterns = [

    # ==============================
    # Page d'accueil
    # ==============================
    # Cette URL affiche la liste des clients
    # et le formulaire d'ajout d'un nouveau client.
    path('', views.index, name='index'),

    # ==============================
    # Modifier un client
    # ==============================
    # <int:id> représente l'identifiant du client à modifier.
    # Exemple : /modifier/5/
    path('modifier/<int:id>/', views.modifier_client, name='modifier_client'),

    # ==============================
    # Supprimer un client
    # ==============================
    # <int:id> représente l'identifiant du client à supprimer.
    # Exemple : /supprimer/5/
    path('supprimer/<int:id>/', views.supprimer_client, name='supprimer_client'),

]