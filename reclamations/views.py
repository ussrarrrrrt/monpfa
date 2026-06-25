import uuid

from django.db.models import Count, Avg, F, ExpressionWrapper, DurationField
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import (
    Reclamation,
    Commentaire,
    Notification,
    Historique,
    Utilisateur,
    Categorie,
)

from .forms import ReclamationForm


# ==================================
# DASHBOARD
# ==================================
@login_required
def dashboard(request):

    if request.user.role == 'client':
    
        total_reclamations = Reclamation.objects.filter(
            client=request.user
        ).count()

        en_cours = Reclamation.objects.filter(
            client=request.user,
            statut='en_cours'
        ).count()

        resolues = Reclamation.objects.filter(
            client=request.user,
            statut='resolue'
        ).count()

        return render(
            request,
            'dashboard_client.html',
            {
                'total_reclamations': total_reclamations,
                'en_cours': en_cours,
                'resolues': resolues
            }
        )


    elif request.user.role == 'agent':

        dossiers_affectes = Reclamation.objects.filter(
            agent=request.user
        ).count()

        en_cours = Reclamation.objects.filter(
            agent=request.user,
            statut='en_cours'
        ).count()

        attente_client = Reclamation.objects.filter(
            agent=request.user,
            statut='attente_client'
        ).count()

        resolues = Reclamation.objects.filter(
            agent=request.user,
            statut='resolue'
        ).count()

        reclamations = Reclamation.objects.filter(
            agent=request.user
        )

        return render(
            request,
            'dashboard_agent.html',
            {
                'dossiers_affectes': dossiers_affectes,
                'en_cours': en_cours,
                'attente_client': attente_client,
                'resolues': resolues,
                'reclamations': reclamations
            }
        )

    elif request.user.role == 'superviseur':
    
        total = Reclamation.objects.count()

        en_cours = Reclamation.objects.filter(
            statut='en_cours'
        ).count()

        resolues = Reclamation.objects.filter(
            statut='resolue'
        ).count()

        agents = Utilisateur.objects.filter(
            role='agent'
        ).count()

        return render(
            request,
            'dashboard_superviseur.html',
            {
                'total': total,
                'en_cours': en_cours,
                'resolues': resolues,
                'agents': agents
            }
        )

    elif request.user.role == 'admin':

        context = {

            'nb_utilisateurs':
                Utilisateur.objects.count(),

            'nb_reclamations':
                Reclamation.objects.count(),

            'nb_agents':
                Utilisateur.objects.filter(
                    role='agent'
                ).count(),

            'nb_categories':
                Categorie.objects.count(),

            'nb_resolues':
                Reclamation.objects.filter(
                    statut='resolue'
                ).count(),

            'nb_en_cours':
                Reclamation.objects.filter(
                    statut='en_cours'
                ).count(),

        }

        return render(
            request,
            'dashboard_admin.html',
            context
        )

    return redirect('login')


# ==================================
# LISTE DES RECLAMATIONS
# ==================================

@login_required
def liste_reclamations(request):

    if request.user.role == 'client':

        reclamations = Reclamation.objects.filter(
            client=request.user
        ).order_by('-date_creation')

    else:

        reclamations = Reclamation.objects.all().order_by(
            '-date_creation'
        )

    return render(
        request,
        'liste.html',
        {
            'reclamations': reclamations
        }
    )

# ==================================
# CREATION RECLAMATION
# ==================================

@login_required
def creer_reclamation(request):

    if request.user.role != 'client':
        return redirect('liste_reclamations')

    if request.method == 'POST':

        form = ReclamationForm(request.POST)

        if form.is_valid():

            reclamation = form.save(
                commit=False
            )

            reclamation.client = request.user

            reclamation.numero = (
                f"REC-{uuid.uuid4().hex[:6].upper()}"
            )

            reclamation.save()

            return redirect(
                'liste_reclamations'
            )

    else:

        form = ReclamationForm()

    return render(
        request,
        'creer.html',
        {
            'form': form
        }
    )


# ==================================
# DETAIL RECLAMATION
# ==================================

@login_required
def detail_reclamation(request, id):

    reclamation = get_object_or_404(
        Reclamation,
        id=id
    )

    if (
        request.user.role == 'client'
        and reclamation.client != request.user
    ):
        return redirect(
            'liste_reclamations'
        )

    commentaires = Commentaire.objects.filter(
        reclamation=reclamation,
        interne=False
    ).order_by('date_commentaire')

    return render(
        request,
        'detail.html',
        {
            'reclamation': reclamation,
            'commentaires': commentaires
        }
    )


# ==================================
# AJOUT COMMENTAIRE CLIENT
# ==================================

@login_required
def ajouter_commentaire(request, id):

    reclamation = get_object_or_404(
        Reclamation,
        id=id
    )

    if request.method == 'POST':

        contenu = request.POST.get(
            'contenu'
        )

        if contenu:

            Commentaire.objects.create(
                reclamation=reclamation,
                auteur=request.user,
                contenu=contenu,
                interne=False
            )

    return redirect(
        'detail_reclamation',
        id=id
    )


# ==================================
# MES RECLAMATIONS
# ==================================

@login_required
def mes_reclamations(request):

    reclamations = Reclamation.objects.filter(
        client=request.user
    ).order_by(
        '-date_creation'
    )

    return render(
        request,
        'liste.html',
        {
            'reclamations': reclamations
        }
    )


# ==================================
# NOTIFICATIONS
# ==================================

@login_required
def notifications(request):

    notifications = Notification.objects.filter(
        utilisateur=request.user
    ).order_by('-date_notification')

    return render(
        request,
        'notifications.html',
        {
            'notifications': notifications
        }
    )


# ==================================
# HISTORIQUE
# ==================================

@login_required
def historique_reclamation(request, id):

    reclamation = get_object_or_404(
        Reclamation,
        id=id
    )

    historiques = Historique.objects.filter(
        reclamation=reclamation
    ).order_by('-date_action')

    return render(
        request,
        'historique.html',
        {
            'reclamation': reclamation,
            'historiques': historiques
        }
    )


# ==================================
# MODIFIER RECLAMATION
# ==================================

@login_required
def modifier_reclamation(request, id):

    reclamation = get_object_or_404(
        Reclamation,
        id=id
    )

    if request.method == 'POST':

        form = ReclamationForm(
            request.POST,
            instance=reclamation
        )

        if form.is_valid():

            form.save()

            return redirect(
                'detail_reclamation',
                id=reclamation.id
            )

    else:

        form = ReclamationForm(
            instance=reclamation
        )

    return render(
        request,
        'modifier.html',
        {
            'form': form,
            'reclamation': reclamation
        }
    )


# ==================================
# AFFECTER RECLAMATION
# ==================================

@login_required
def affecter_reclamation(request, id):

    reclamation = get_object_or_404(
        Reclamation,
        id=id
    )

    agents = Utilisateur.objects.filter(
        role='agent'
    )

    if request.method == 'POST':

        agent_id = request.POST.get('agent')

        agent = Utilisateur.objects.get(
            id=agent_id
        )

        reclamation.agent = agent
        reclamation.statut = 'affectee'

        reclamation.save()

        return redirect(
            'liste_reclamations'
        )

    return render(
        request,
        'affecter.html',
        {
            'reclamation': reclamation,
            'agents': agents
        }
    )
    
    ##changer_status_réclamation
    
@login_required
def changer_statut(request, id):

    reclamation = get_object_or_404(
        Reclamation,
        id=id
    )

    if request.method == 'POST':

        nouveau_statut = request.POST.get(
            'statut'
        )

        reclamation.statut = nouveau_statut

        reclamation.save()

    return redirect(
        'detail_reclamation',
        id=id
    )
    
    
def format_duree(duree):
    
    if not duree:
        return "N/A"

    total_seconds = int(duree.total_seconds())
    jours = total_seconds // 86400
    heures = (total_seconds % 86400) // 3600

    if jours > 0:
        return f"{jours} j {heures} h"

    return f"{heures} h"

##Rapport_statistique

@login_required
def rapport_statistique(request):

    if request.user.role not in ['agent', 'superviseur']:
        return redirect('dashboard')

    if request.user.role == 'superviseur':
        reclamations = Reclamation.objects.all()
    else:
        reclamations = Reclamation.objects.filter(agent=request.user)

    # Stats par statut
    stats_statut = []
    for code, label in Reclamation.STATUTS:
        stats_statut.append({
            'label': label,
            'count': reclamations.filter(statut=code).count()
        })

    # Stats par priorité
    stats_priorite = []
    for code, label in Reclamation.PRIORITES:
        stats_priorite.append({
            'label': label,
            'count': reclamations.filter(priorite=code).count()
        })

    # Stats par catégorie
    stats_categorie = (
        reclamations
        .values('categorie__nom')
        .annotate(count=Count('id'))
        .order_by('-count')
    )

    # Performance
    if request.user.role == 'superviseur':

        performance_agents = []

        for agent in Utilisateur.objects.filter(role='agent'):

            recs_agent = Reclamation.objects.filter(agent=agent)

            duree_moyenne = recs_agent.filter(
                date_cloture__isnull=False
            ).annotate(
                duree=ExpressionWrapper(
                    F('date_cloture') - F('date_creation'),
                    output_field=DurationField()
                )
            ).aggregate(moyenne=Avg('duree'))['moyenne']

            performance_agents.append({
                'nom': agent.username,
                'nb_traitees': recs_agent.count(),
                'nb_resolues': recs_agent.filter(
                    statut__in=['resolue', 'cloturee']
                ).count(),
                'duree_moyenne': format_duree(duree_moyenne)
            })

    else:

        duree_moyenne = reclamations.filter(
            date_cloture__isnull=False
        ).annotate(
            duree=ExpressionWrapper(
                F('date_cloture') - F('date_creation'),
                output_field=DurationField()
            )
        ).aggregate(moyenne=Avg('duree'))['moyenne']

        performance_agents = [{
            'nom': request.user.username,
            'nb_traitees': reclamations.count(),
            'nb_resolues': reclamations.filter(
                statut__in=['resolue', 'cloturee']
            ).count(),
            'duree_moyenne': format_duree(duree_moyenne)
        }]

    return render(
        request,
        'rapport.html',
        {
            'total': reclamations.count(),
            'stats_statut': stats_statut,
            'stats_priorite': stats_priorite,
            'stats_categorie': stats_categorie,
            'performance_agents': performance_agents
        }
    )