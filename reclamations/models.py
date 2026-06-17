from django.db import models
from django.contrib.auth.models import AbstractUser

# 1. Modèle Utilisateur Personnalisé (Rôles du système)
class Utilisateur(AbstractUser):
    ROLE_CHOICES = [
        ('client', 'Client'),
        ('agent', 'Agent de traitement'),
        ('superviseur', 'Superviseur / Responsable'),
        ('admin', 'Administrateur'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='client')
    telephone = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

# 2. Catégories de réclamation
class CategorieReclamation(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nom

# 3. Niveaux de Priorité
class Priorite(models.Model):
    niveau = models.CharField(max_length=50, unique=True)
    couleur_code = models.CharField(max_length=7, default="#FFFFFF") # Pour l'affichage UI

    def __str__(self):
        return self.niveau

# 4. Entité Centrale : Réclamation
class Reclamation(models.Model):
    STATUT_CHOICES = [
        ('nouvelle', 'Nouvelle'),
        ('attente_affectation', 'En attente d’affectation'),
        ('affectee', 'Affectée'),
        ('en_cours', 'En cours de traitement'),
        ('attente_infos', 'En attente d’informations'),
        ('resolue', 'Résolue'),
        ('cloturee', 'Clôturée'),
        ('rejetee', 'Rejetée'),
    ]

    numero_unique = models.CharField(max_length=50, unique=True)
    titre = models.CharField(max_length=200)
    description = models.TextField()
    
    # Relations clés
    client = models.ForeignKey(Utilisateur, on_delete=models.CASCADE, limit_choices_to={'role': 'client'}, related_name='mes_reclamations')
    agent = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={'role': 'agent'}, related_name='reclamations_assignees')
    categorie = models.ForeignKey(CategorieReclamation, on_delete=models.PROTECT)
    priorite = models.ForeignKey(Priorite, on_delete=models.PROTECT)
    
    statut = models.CharField(max_length=30, choices=STATUT_CHOICES, default='nouvelle')
    date_creation = models.DateTimeField(auto_now_add=True)
    date_mise_a_jour = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"#{self.numero_unique} - {self.titre}"

# 5. Échanges et Commentaires
class Commentaire(models.Model):
    reclamation = models.ForeignKey(Reclamation, on_delete=models.CASCADE, related_name='commentaires')
    auteur = models.ForeignKey(Utilisateur, on_delete=models.CASCADE)
    message = models.TextField()
    est_interne = models.BooleanField(default=False) # True = visible uniquement par les agents/superviseurs
    date_publication = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Commentaire de {self.auteur.username} sur #{self.reclamation.numero_unique}"

# 6. Journal de Traçabilité
class HistoriqueAction(models.Model):
    reclamation = models.ForeignKey(Reclamation, on_delete=models.CASCADE, related_name='historique')
    action = models.CharField(max_length=255)
    modifie_par = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, null=True)
    date_action = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Action sur #{self.reclamation.numero_unique} le {self.date_action}"