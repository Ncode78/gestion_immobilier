# Importation des fonctions utiles de Django
# render : permet d'afficher une page HTML
# redirect : permet de rediriger l'utilisateur vers une autre page
# get_object_or_404 : permet de récupérer un objet ou d'afficher une erreur 404 s'il n'existe pas
from django.shortcuts import render, redirect, get_object_or_404

# Importation du modèle Client
# Ce modèle représente la table Client de la base de données
from .models import Client

# Importation du formulaire Client
# Il permet d'ajouter et de modifier les clients
from .forms import ClientForm


# ==========================================================
# Fonction : index
# Rôle : Afficher la liste des clients et ajouter un client
# ==========================================================
def index(request):

    # Récupération de tous les clients enregistrés
    clients = Client.objects.all()

    # Vérifie si le formulaire a été envoyé
    if request.method == "POST":

        # Création du formulaire avec les données envoyées
        form = ClientForm(request.POST)

        # Vérifie si les données sont valides
        if form.is_valid():

            # Enregistrement du client dans la base de données
            form.save()

            # Retour à la page d'accueil
            return redirect('index')

    else:
        # Création d'un formulaire vide
        form = ClientForm()

    # Envoi des données au template accueil.html
    return render(request, 'client/accueil.html', {
        'clients': clients,
        'form': form
    })


# ==========================================================
# Fonction : modifier_client
# Rôle : Modifier les informations d'un client
# ==========================================================
def modifier_client(request, id):

    # Recherche du client à modifier grâce à son identifiant
    client = get_object_or_404(Client, id=id)

    # Vérifie si le formulaire a été soumis
    if request.method == 'POST':

        # Pré-remplit le formulaire avec les anciennes données
        # puis les remplace par les nouvelles données saisies
        form = ClientForm(request.POST, instance=client)

        # Vérifie si les données sont valides
        if form.is_valid():

            # Enregistre les modifications
            form.save()

            # Retour à la page principale
            return redirect('index')

    else:
        # Affiche les informations actuelles du client
        form = ClientForm(instance=client)

    # Affiche le formulaire de modification
    return render(request, 'client/abdet.html', {
        'form': form
    })


# ==========================================================
# Fonction : supprimer_client
# Rôle : Supprimer un client
# ==========================================================
def supprimer_client(request, id):

    # Recherche du client à supprimer
    client = get_object_or_404(Client, id=id)

    # Vérifie si l'utilisateur confirme la suppression
    if request.method == 'POST':

        # Suppression du client de la base de données
        client.delete()

        # Retour à la page principale
        return redirect('index')

    else:
        # Création d'un formulaire contenant les informations du client
        # afin de les afficher dans la page de confirmation
        form = ClientForm(instance=client)

    # Affiche la page de confirmation de suppression
    return render(request, 'client/delete.html', {
        'client': client,
        'form': form
    })