# reclamations/views.py

import uuid

from django.shortcuts import (
    render,
    get_object_or_404,
    redirect
)

from django.contrib.auth.decorators import login_required

from .models import Reclamation
from .forms import ReclamationForm


# =========================
# LISTE DES RECLAMATIONS
# =========================

@login_required
def liste_reclamations(request):

    # CLIENT
    if request.user.role == 'client':

        reclamations = Reclamation.objects.filter(
            client=request.user
        ).order_by('-date_creation')

    # AGENT + SUPERVISEUR
    else:

        reclamations = Reclamation.objects.all().order_by(
            '-date_creation'
        )

    return render(
        request,
        'liste.html',
        {'reclamations': reclamations}
    )


# =========================
# CREER RECLAMATION
# =========================

@login_required
def creer_reclamation(request):

    # Seuls les clients créent des réclamations

    if request.user.role != 'client':

        return redirect('liste_reclamations')

    if request.method == 'POST':

        form = ReclamationForm(request.POST)

        if form.is_valid():

            reclamation = form.save(commit=False)

            reclamation.client = request.user

            reclamation.numero_unique = (
                f"REC-{uuid.uuid4().hex[:6].upper()}"
            )

            reclamation.save()

            return redirect('liste_reclamations')

    else:

        form = ReclamationForm()

    return render(
        request,
        'creer.html',
        {'form': form}
    )


# =========================
# DETAIL RECLAMATION
# =========================

@login_required
def detail_reclamation(request, id):

    reclamation = get_object_or_404(
        Reclamation,
        id=id
    )

    # Sécurité :
    # le client ne peut voir que ses réclamations

    if (
        request.user.role == 'client'
        and reclamation.client != request.user
    ):

        return redirect('liste_reclamations')

    return render(
        request,
        'detail.html',
        {'reclamation': reclamation}
    )


# =========================
# DASHBOARD
# =========================

@login_required
def dashboard(request):

    # CLIENT
    if request.user.role == 'client':

        return redirect('liste_reclamations')

    # AGENT
    elif request.user.role == 'agent':

        return render(
            request,
            'dashboard_agent.html'
        )

    # SUPERVISEUR
    elif request.user.role == 'superviseur':

        return render(
            request,
            'dashboard_superviseur.html'
        )