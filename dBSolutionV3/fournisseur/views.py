from core.suppression import analyser_suppression
from django.urls import reverse
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.generic import  ListView
from utilisateurs.models import UserLog
from .forms import FournisseurForm
from adresse.models import Adresse
from achat_mds.models import AchatMds
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import router, transaction
from django.db.models import ProtectedError, RestrictedError
from django.db.models.deletion import Collector
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import gettext as _, gettext_noop

from .models import Fournisseur
from utils.securite import peut_supprimer, refuser_suppression






@method_decorator([login_required, never_cache], name='dispatch')
class FournisseurListView(ListView):
    model = Fournisseur
    template_name = "fournisseur/fournisseur_list.html"
    context_object_name = "fournisseurs"
    ordering = ["nom"]

    def get_queryset(self):
        tenant = self.request.user.societe
        return Fournisseur.objects.filter(societe=tenant).select_related("garage_officiel__voiture_marque")




@never_cache
@login_required
def fournisseur_detail(request, fournisseur_id):
    tenant = request.user.societe

    fournisseur = get_object_or_404(
        Fournisseur.objects.select_related("adresse"),
        id=fournisseur_id,
        societe=tenant,
    )

    return render(
        request,
        "fournisseur/fournisseur_detail.html",
        {
            "fournisseur": fournisseur,
            "adresse": fournisseur.adresse,
        },
    )


@login_required
def liste_fournisseur_all(request):
    tenant = request.user.societe  # le tenant de l'utilisateur

        # Récupérer tous les fournisseurs liés à ce tenant
    fournisseurs = Fournisseur.objects.filter(societe=tenant).order_by('id')

    return render(
        request,
        'fournisseur/fournisseur_list.html',
        {'fournisseurs': fournisseurs}
    )


@login_required
def ajouter_fournisseur_all(request):
    tenant = request.user.societe

    if request.method == "POST":
        form_fournisseur = FournisseurForm(request.POST)

        if form_fournisseur.is_valid():
            rue = form_fournisseur.cleaned_data.get("rue")
            numero = form_fournisseur.cleaned_data.get("numero")
            boite = form_fournisseur.cleaned_data.get("boite")
            code_postal = form_fournisseur.cleaned_data.get("code_postal")
            ville = form_fournisseur.cleaned_data.get("ville")
            from core.pays import nom_pays_tenant, pays_tenant_defaut
            pays = form_fournisseur.cleaned_data.get("pays") or nom_pays_tenant()
            code_pays = form_fournisseur.cleaned_data.get("code_pays") or pays_tenant_defaut()

            if not all([rue, numero, code_postal, ville]):
                messages.error(
                    request,
                    _("Les champs d'adresse sont obligatoires.")
                )
            else:
                with transaction.atomic():
                    adresse = Adresse.objects.create(
                        rue=rue,
                        numero=numero,
                        boite=boite,
                        code_postal=code_postal,
                        ville=ville,
                        pays=pays,
                        code_pays=code_pays,
                        societe=tenant,
                    )

                    fournisseur = form_fournisseur.save(commit=False)
                    fournisseur.adresse_id = adresse.id
                    fournisseur.societe = tenant
                    fournisseur.save()

                    messages.success(
                        request,
                        _("Fournisseur '%(nom)s' créé avec succès !") % {"nom": fournisseur.nom})

                    if request.GET.get("popup"):
                        # Ouvert par le « + » d'un autre formulaire : le fournisseur y est ajouté et sélectionné
                        return render(request, "fournisseur/fournisseur_cree_popup.html", {
                            "fournisseur": fournisseur,
                            "donnees": {"id": str(fournisseur.pk), "nom": str(fournisseur)},
                        })

                    return redirect(
                        f"{reverse('fournisseur:fournisseur_list')}?saved=1"
                    )

        else:
            messages.error(request, _("Le formulaire contient des erreurs."))
    else:
        form_fournisseur = FournisseurForm()

    return render(request, "fournisseur/fournisseur_form.html", {
        "form": form_fournisseur,
    })




@login_required
def modifier_fournisseur(request, fournisseur_id):
    tenant = request.user.societe


    fournisseur = get_object_or_404(Fournisseur, id=fournisseur_id, societe=tenant)

    if request.method == "POST":
        form = FournisseurForm(request.POST, instance=fournisseur)
        if form.is_valid():
            form.save()
            messages.success(request, _("Fournisseur '%(nom)s' modifié avec succès !") % {"nom": fournisseur.nom})

            return redirect(
                f"{reverse('fournisseur:fournisseur_detail', kwargs={'fournisseur_id': fournisseur.id})}?saved=1"
            )

    else:
        form = FournisseurForm(instance=fournisseur)

    return render(
        request,
        "fournisseur/modifier_fournisseur.html",
        {
            "form": form,
            "fournisseur": fournisseur,
        }
    )


@never_cache
@login_required
def fournisseur_dashboard_view(request):
    user = request.user
    societe = getattr(user, "societe", None)

    fournisseurs = Fournisseur.objects.all()
    achat_mds = AchatMds.objects.all()

    context = {
        "user": user,
        "societe": societe,
        "fournisseurs": fournisseurs,
        "achat_mds": achat_mds,
        "total_fournisseur": fournisseurs.count(),
        "total_achat": achat_mds.count(),
    }

    return render(
        request,
        "fournisseur/fournisseur_dashboard.html",
        context,
    )





@login_required
@require_POST
def check_nom_fournisseur_view(request):
    try:
        tenant = request.user.societe

        # 👇 valeur envoyée par le JS
        nom = request.POST.get("nom_marque", "").strip()

        if not nom:
            return JsonResponse({"exists": False})

        # 👇 contrôle dans TON modèle Fournisseur
        exists = Fournisseur.objects.filter(
            societe=tenant,
            nom__iexact=nom
        ).exists()

        return JsonResponse({
            "exists": exists
        })

    except Exception as e:
        return JsonResponse({
            "error": str(e)
        }, status=500)







def _analyse_suppression(obj):
    """
    Retourne (objets_supprimes, objets_bloquants) :
    - objets_supprimes : liste de (verbose_name_plural, [objets]) supprimés en cascade
    - objets_bloquants : liste d'objets qui empêchent la suppression (PROTECT / RESTRICT)
    """
    collector = Collector(using=router.db_for_write(obj.__class__, instance=obj))
    try:
        collector.collect([obj])
    except (ProtectedError, RestrictedError) as e:
        bloquants = getattr(e, "protected_objects", None) or getattr(e, "restricted_objects", [])
        return [], list(bloquants)

    supprimes = []
    for model, instances in collector.data.items():
        if model is obj.__class__:
            continue
        instances = list(instances)
        if instances:
            supprimes.append((model._meta.verbose_name_plural, instances))
    return supprimes, []






ACTION_SUPPRESSION_FOUR = gettext_noop("Suppression du fournisseur")


@login_required
def delete_fournisseur_view(request, pk):
    if not peut_supprimer(request.user):
        return refuser_suppression(request)

    fournisseur = get_object_or_404(
        Fournisseur.objects.select_related("adresse", "societe"),
        pk=pk,
    )

    analyse = analyser_suppression(fournisseur)
    objets_bloquants = analyse["bloquants"]
    objets_supprimes = analyse["supprimes"]

    if request.method == "POST":
        nom = fournisseur.nom
        numero_tva = fournisseur.numero_tva

        if objets_bloquants:
            messages.error(
                request,
                _("Impossible de supprimer « %(nom)s » : il est encore utilisé ailleurs.") % {"nom": nom},
            )
            return redirect("fournisseur:delete_fournisseur", pk=pk)

        try:
            with transaction.atomic():
                fournisseur.delete()

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=f"{ACTION_SUPPRESSION_FOUR} : {nom} (TVA {numero_tva})",
                )
        except (ProtectedError, RestrictedError):
            messages.error(
                request,
                _("Impossible de supprimer « %(nom)s » : il est encore utilisé ailleurs.") % {"nom": nom},
            )
            return redirect("fournisseur:delete_fournisseur", pk=pk)

        messages.success(request, _("Le fournisseur « %(nom)s » a bien été supprimé.") % {"nom": nom})

        return redirect(
            f"{reverse('fournisseur:fournisseur_list')}?deleted=1"
        )

    return render(
        request,
        "fournisseur/delete_fournisseur.html",
        {
            "fournisseur": fournisseur,
            "objets_supprimes": objets_supprimes,
            "objets_bloquants": objets_bloquants,
        },
    )