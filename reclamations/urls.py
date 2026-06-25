
from django.urls import path
from . import views

urlpatterns = [

    # Dashboard
    path(
        '',
        views.dashboard,
        name='dashboard'
    ),

    # Liste des réclamations
    path(
        'reclamations/',
        views.liste_reclamations,
        name='liste_reclamations'
    ),

    # Création
    path(
        'reclamation/nouvelle/',
        views.creer_reclamation,
        name='creer_reclamation'
    ),

    # Détail
    path(
        'reclamation/<int:id>/',
        views.detail_reclamation,
        name='detail_reclamation'
    ),

    # Commentaires
    path(
        'reclamation/<int:id>/commentaire/',
        views.ajouter_commentaire,
        name='ajouter_commentaire'
    ),

    # Modification
    path(
        'reclamation/<int:id>/modifier/',
        views.modifier_reclamation,
        name='modifier_reclamation'
    ),

    # Historique
    path(
        'reclamation/<int:id>/historique/',
        views.historique_reclamation,
        name='historique_reclamation'
    ),

    # Notifications
    path(
        'notifications/',
        views.notifications,
        name='notifications'
    ),
    #Affectation-reclamation 
    path(
    'reclamation/<int:id>/affecter/',
    views.affecter_reclamation,
    name='affecter_reclamation'
),
    #Changer_statu_réclamation
    path(
    'reclamation/<int:id>/changer-statut/',
    views.changer_statut,
    name='changer_statut'
),
    #rapport_statistique
    path('rapport/', views.rapport_statistique, name='rapport_statistique'),
 

]