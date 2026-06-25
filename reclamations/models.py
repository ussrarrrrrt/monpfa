
from django.db import models
from django.contrib.auth.models import AbstractUser


# ==========================
# UTILISATEUR
# ==========================

class Utilisateur(AbstractUser):

    ROLE_CHOICES = [
        ('client', 'Client'),
        ('agent', 'Agent de traitement'),
        ('superviseur', 'Superviseur'),
        ('admin', 'Administrateur'),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='client'
    )

    telephone = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    adresse = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.username


# ==========================
# CATEGORIE
# ==========================

class Categorie(models.Model):

    nom = models.CharField(max_length=100)

    description = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.nom


# ==========================
# RECLAMATION
# ==========================

class Reclamation(models.Model):

    PRIORITES = [
        ('faible', 'Faible'),
        ('moyenne', 'Moyenne'),
        ('haute', 'Haute'),
        ('critique', 'Critique'),
    ]

    STATUTS = [
        ('nouvelle', 'Nouvelle'),
        ('affectee', 'Affectée'),
        ('en_cours', 'En cours'),
        ('attente_client', 'Attente client'),
        ('resolue', 'Résolue'),
        ('cloturee', 'Clôturée'),
    ]

    numero = models.CharField(
        max_length=20,
        unique=True
    )

    client = models.ForeignKey(
        Utilisateur,
        on_delete=models.CASCADE,
        related_name='reclamations'
    )

   
    agent = models.ForeignKey(
    Utilisateur,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name='reclamations_assignees',
    limit_choices_to={'role': 'agent'}
)

    categorie = models.ForeignKey(
        Categorie,
        on_delete=models.SET_NULL,
        null=True
    )

    objet = models.CharField(
        max_length=255
    )

    description = models.TextField()

    priorite = models.CharField(
        max_length=20,
        choices=PRIORITES,
        default='moyenne'
    )

    statut = models.CharField(
        max_length=20,
        choices=STATUTS,
        default='nouvelle'
    )

    reponse_finale = models.TextField(
        blank=True,
        null=True
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )

    date_cloture = models.DateTimeField(
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.numero} - {self.objet}"


# ==========================
# PIECES JOINTES
# ==========================

class PieceJointe(models.Model):

    reclamation = models.ForeignKey(
        Reclamation,
        on_delete=models.CASCADE,
        related_name='pieces_jointes'
    )

    fichier = models.FileField(
        upload_to='pieces_jointes/'
    )

    date_upload = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.fichier.name


# ==========================
# COMMENTAIRES / ECHANGES
# ==========================

class Commentaire(models.Model):

    reclamation = models.ForeignKey(
        Reclamation,
        on_delete=models.CASCADE,
        related_name='commentaires'
    )

    auteur = models.ForeignKey(
        Utilisateur,
        on_delete=models.CASCADE
    )

    contenu = models.TextField()

    interne = models.BooleanField(
        default=False
    )

    date_commentaire = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Commentaire {self.id}"


# ==========================
# HISTORIQUE DES ACTIONS
# ==========================

class Historique(models.Model):

    reclamation = models.ForeignKey(
        Reclamation,
        on_delete=models.CASCADE,
        related_name='historiques'
    )

    utilisateur = models.ForeignKey(
        Utilisateur,
        on_delete=models.SET_NULL,
        null=True
    )

    action = models.TextField()

    date_action = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.reclamation.numero} - {self.action}"


# ==========================
# NOTIFICATIONS
# ==========================

class Notification(models.Model):

    utilisateur = models.ForeignKey(
        Utilisateur,
        on_delete=models.CASCADE,
        related_name='notifications'
    )

    message = models.TextField()

    lu = models.BooleanField(
        default=False
    )

    date_notification = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.message[:50]
