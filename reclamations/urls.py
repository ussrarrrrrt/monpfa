# reclamations/urls.py

from . import views
from django.urls import path

urlpatterns = [
    

    path('', views.liste_reclamations, name='liste_reclamations'),

    path(
        'nouvelle/',
        views.creer_reclamation,
        name='creer_reclamation'
    ),

    path(
        'detail/<int:id>/',
        views.detail_reclamation,
        name='detail'
    ),
    path(
    'dashboard/',
    views.dashboard,
    name='dashboard'
),
    
]