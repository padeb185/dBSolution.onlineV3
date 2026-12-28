from django.db.models import ProtectedError, RestrictedError
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta

from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.generic import ListView
from django_tenants.utils import tenant_context
from utilisateurs.models import UserLog
from .forms import AssurancePoliceForm
from .models import Sinistre
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import gettext as _, gettext_noop

from .models import AssurancePolice
from utils.securite import peut_supprimer, refuser_suppression







@login_required
def dashboard_assurances(request):
    today = timezone.now().date()
    in_30_days = today + timedelta(days=30)

    polices_actives = AssurancePolice.objects.filter(actif=True).count()
    polices_expirees = AssurancePolice.objects.filter(date_fin__lt=today).count()
    polices_bientot = AssurancePolice.objects.filter(date_fin__range=(today, in_30_days)).count()

    sinistres_ouverts = Sinistre.objects.filter(cloture=False).count()

    cout_total_annuel = AssurancePolice.cout_total_annuel()
    cout_total_mensuel = AssurancePolice.cout_total_mensuel()

    context = {
        'polices_actives': polices_actives,
        'polices_expirees': polices_expirees,
        'polices_bientot': polices_bientot,
        'sinistres_ouverts': sinistres_ouverts,
        'cout_total_annuel': cout_total_annuel,
        'cout_total_mensuel': cout_total_mensuel,
    }

    return render(request, 'assurance_police/dashboard.html', context)




@method_decorator([login_required, never_cache], name="dispatch")
class AssurancePoliceListView(ListView):
    model = AssurancePolice
    template_name = "assurance_police/assurance_police_list.html"
    context_object_name = "assurance_polices"

    def get_queryset(self):
        tenant = self.request.user.societe  # récupération du tenant via le request

        with tenant_context(tenant):
            # Récupérer toutes les polices du tenant, avec select_related pour les relations
            queryset = (
                AssurancePolice.objects
                .select_related("assurance", "voiture_exemplaire")
                .order_by("-date_debut")
            )
            # Filtre depuis les cartes du tableau de bord (mêmes règles que les compteurs)
            today = timezone.now().date()
            etat = self.request.GET.get("etat") or ""
            if etat == "actives":
                queryset = queryset.filter(actif=True)
            elif etat == "expirees":
                queryset = queryset.filter(date_fin__lt=today).order_by("date_fin")
            elif etat == "bientot":
                queryset = queryset.filter(date_fin__range=(today, today + timedelta(days=30))).order_by("date_fin")
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        libelles = {"actives": _("Polices actives"), "expirees": _("Polices expirées"), "bientot": _("Expire bientôt")}
        etat = self.request.GET.get("etat") or ""
        context["filtre_etat"] = etat if etat in libelles else ""
        context["filtre_libelle"] = libelles.get(etat, "")
        return context




@login_required
def ajouter_assurance_all(request):
    tenant = request.user.societe  # si tu utilises tenant
    if request.method == "POST":
        form_assurance_police = AssurancePoliceForm(request.POST, request.FILES)
        if form_assurance_police.is_valid():
            assurance_police = form_assurance_police.save(commit=False)

            assurance_police.societe = tenant
            assurance_police.save()
            messages.success(
                request,
                _("Assurance '%(nom_compagnie)s' créée avec succès !") % {"nom_compagnie": assurance_police.assurance.nom_compagnie})

            return redirect(
                f"{reverse('assurance_police:assurance_police_list')}?saved=1"
            )
        else:
            messages.error(request, _("Le formulaire contient des erreurs."))
    else:
        # Lien « Assurer cette remorque » / « Assurer ce véhicule » : objet pré-choisi
        initial = {}
        if request.GET.get("remorque"):
            initial["remorque"] = request.GET.get("remorque")
        if request.GET.get("vehicule"):
            initial["voiture_exemplaire"] = request.GET.get("vehicule")
        form_assurance_police = AssurancePoliceForm(initial=initial)

    return render(request, "assurance_police/assurance_police_form.html", {
        "form": form_assurance_police
    })


@never_cache
@login_required
def assurance_police_detail(request, assurance_police_id):
    tenant = request.user.societe

    assurance_police = get_object_or_404(AssurancePolice, id=assurance_police_id)


    return render(
        request,
        "assurance_police/assurance_police_detail.html",
        {
            "assurance_police": assurance_police,

        },
    )





@login_required
def modifier_assurance_police(request, assurance_police_id):
    tenant = request.user.societe

    # Récupère l'objet AssurancePolice du tenant
    assurance_police = get_object_or_404(
        AssurancePolice,
        pk=assurance_police_id
    )

    if request.method == "POST":
        form = AssurancePoliceForm(
            request.POST,
            request.FILES,
            instance=assurance_police
        )

        if form.is_valid():
            assurance_police = form.save()
            messages.success(request, _("Police d'assurance mise à jour avec succès."))

            return redirect(
                f"{reverse('assurance_police:assurance_police_detail', kwargs={'assurance_police_id': assurance_police.id})}?saved=1"
            )


        else:
            messages.error(request, _("Le formulaire contient des erreurs."))

    else:
        # Pour GET : initialiser le formulaire avec les valeurs existantes
        # et formater les dates correctement si nécessaire
        initial_data = {
            "date_debut": assurance_police.date_debut,
            "date_fin": assurance_police.date_fin,
            # ajouter d'autres champs si nécessaire
        }
        form = AssurancePoliceForm(instance=assurance_police, initial=initial_data)

    return render(
        request,
        "assurance_police/modifier_assurance_police.html",
        {
            "form": form,
            "assurance_police": assurance_police,
        }
    )







ACTION_SUPPRESSION_POLICE = gettext_noop("Suppression de la police d'assurance")


@login_required
def delete_assurance_police_view(request, pk):
    if not peut_supprimer(request.user):
        return refuser_suppression(request)

    police = get_object_or_404(
        AssurancePolice.objects.select_related("assurance", "voiture_exemplaire", "societe"),
        pk=pk,
    )
    sinistres_lies = police.sinistres.all()

    if request.method == "POST":
        numero = police.numero_contrat

        # Fichier PDF : on capture nom + stockage AVANT la suppression
        nom_fichier = police.document_pdf.name if police.document_pdf else None
        stockage = police.document_pdf.storage if police.document_pdf else None

        # Libellé pour le log (capturé AVANT la suppression)
        compagnie = police.assurance.nom_compagnie if police.assurance else "—"
        voiture = str(police.objet_assure) if police.objet_assure else "—"
        nb_sinistres = sinistres_lies.count()
        nom_log = f"{numero} – {compagnie} – {voiture}"
        if nb_sinistres:
            nom_log += f" – {nb_sinistres} sinistre(s) supprimé(s)"

        try:
            with transaction.atomic():
                police.delete()  # supprime aussi les sinistres (CASCADE)

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=f"{ACTION_SUPPRESSION_POLICE} : {nom_log}",
                )

                # Le fichier PDF n'est pas supprimé automatiquement par Django :
                # on l'efface seulement si la transaction est validée
                if nom_fichier:
                    transaction.on_commit(lambda: stockage.delete(nom_fichier))
        except (ProtectedError, RestrictedError):
            messages.error(
                request,
                _("Impossible de supprimer la police « %(numero)s » : elle est encore liée à d'autres éléments.") % {"numero": numero},
            )
            return redirect("assurance_police:delete_assurance_police", pk=pk)

        messages.success(
            request,
            _("La police « %(numero)s » a bien été supprimée.") % {"numero": numero},
        )

        return redirect(
            f"{reverse('assurance_police:assurance_police_list')}?deleted=1"
        )

    return render(
        request,
        "assurance_police/delete_assurance_police.html",
        {
            "police": police,
            "sinistres_lies": sinistres_lies,
        },
    )


@never_cache
@login_required
def document_pdf_view(request, pk):
    """PDF d'une police : servi uniquement aux utilisateurs connectés de la société (schéma du tenant)."""
    from django.http import FileResponse, Http404

    police = get_object_or_404(AssurancePolice, pk=pk)
    if not police.document_pdf:
        raise Http404
    try:
        fichier = police.document_pdf.open("rb")
    except (FileNotFoundError, OSError):
        raise Http404
    nom = f"police_{police.numero_contrat or police.pk}.pdf".replace(" ", "_").replace('"', "")
    reponse = FileResponse(fichier, content_type="application/pdf", as_attachment=False, filename=nom)
    reponse["X-Content-Type-Options"] = "nosniff"
    reponse["Content-Security-Policy"] = "default-src 'none'; sandbox"
    reponse["Cache-Control"] = "private, no-store"
    return reponse


@never_cache
@login_required
def carte_verte_view(request, pk):
    """Carte verte d'une police : servie uniquement aux utilisateurs connectés de la société."""
    from django.http import FileResponse, Http404
    from .lecture import type_media

    police = get_object_or_404(AssurancePolice, pk=pk)
    if not police.carte_verte:
        raise Http404
    try:
        fichier = police.carte_verte.open("rb")
        debut = fichier.read(16)
        fichier.seek(0)
    except (FileNotFoundError, OSError):
        raise Http404
    media = type_media(debut) or "application/octet-stream"
    ext = {"application/pdf": "pdf", "image/jpeg": "jpg", "image/png": "png", "image/webp": "webp"}.get(media, "bin")
    nom = f"carte_verte_{police.numero_contrat or police.pk}.{ext}".replace(" ", "_").replace('"', "")
    reponse = FileResponse(fichier, content_type=media, as_attachment=False, filename=nom)
    reponse["X-Content-Type-Options"] = "nosniff"
    reponse["Content-Security-Policy"] = "default-src 'none'; img-src 'self'; sandbox"
    reponse["Cache-Control"] = "private, no-store"
    return reponse


@login_required
def lire_document(request):
    """
    Lecture d'une police ou d'une carte verte (PDF ou photo) : renvoie les valeurs à mettre dans le
    formulaire (rien n'est enregistré). Voir assurance_police/lecture.py.
    """
    from django.http import JsonResponse
    from . import lecture
    if request.method != "POST":
        return JsonResponse({"error": _("Méthode non autorisée.")}, status=405)
    fichier = request.FILES.get("fichier")
    if not fichier:
        return JsonResponse({"error": _("Aucun fichier reçu.")}, status=400)
    if not lecture.disponible():
        return JsonResponse({"error": _("La lecture automatique n'est pas configurée (clé de l'API Claude "
                                        "manquante). Remplissez le formulaire à la main.")}, status=503)
    if fichier.size > lecture.TAILLE_MAX:
        return JsonResponse({"error": _("Le fichier dépasse la taille maximale de 10 Mo.")}, status=400)
    type_doc = "carte_verte" if request.POST.get("type") == "carte_verte" else "police"
    try:
        res = lecture.lire(fichier.read(), type_doc)
    except lecture.LectureImpossible as e:
        messages_erreur = {
            "format": _("Formats acceptés : PDF, JPEG, PNG ou WebP."),
            "taille": _("Le fichier dépasse la taille maximale de 10 Mo."),
        }
        return JsonResponse({"error": messages_erreur.get(str(e), _("Le document n'a pas pu être lu. "
                                                                     "Réessayez ou remplissez à la main."))},
                            status=400 if str(e) in messages_erreur else 502)
    corresp = lecture.correspondances(res, getattr(request.user, "societe", None))
    champs = {k: res[k] for k in ("numero_contrat", "date_debut", "date_fin", "prime_annuelle", "prime_mensuelle",
                                  "franchise", "franchise_detail", "type_couverture", "bonus_malus",
                                  "frequence_paiement", "mode_paiement", "carte_verte_numero", "carte_verte_debut",
                                  "carte_verte_fin") if res.get(k)}
    if type_doc == "carte_verte":
        champs = {k: v for k, v in champs.items() if k.startswith("carte_verte") or k == "numero_contrat"}
    champs.update({k: v for k, v in corresp.items() if v})
    resume = res.get("texte", "")
    if res.get("compagnie") and not corresp.get("assurance"):
        resume = (_("Assureur « %(nom)s » absent de vos assureurs : ajoutez-le ou choisissez-le dans la liste.")
                  % {"nom": res["compagnie"]})
    return JsonResponse({"champs": champs, "resume": resume, "brut": res})

