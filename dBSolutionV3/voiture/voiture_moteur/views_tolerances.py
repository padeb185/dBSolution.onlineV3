"""Référentiel des tolérances constructeur de métrologie (par constructeur et par moteur)."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.http import urlencode
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

from .forms_tolerances import ToleranceMoteurForm
from .models import MoteurVoiture, ToleranceMoteur
from .tolerances import CHAMPS_CHAMBRE, CHAMPS_TOLERANCES, GROUPES, fusionner, references

ROLES_SUPPRESSION = ("direction", "chef_atelier")


def _peut_supprimer(user):
    return user.is_superuser or getattr(user, "role", "") in ROLES_SUPPRESSION


@never_cache
@login_required
def tolerances_liste(request):
    qs = ToleranceMoteur.objects.all()
    motoriste = (request.GET.get("motoriste") or "").strip()
    if motoriste:
        qs = qs.filter(motoriste__iexact=motoriste)
    preparation = request.GET.get("preparation") or ""
    if preparation:
        qs = qs.filter(preparation=preparation)
    from .models import PreparationMoteur
    return render(request, "voiture_moteur/tolerances_list.html", {
        **_moteurs_en_base(request),
        "tolerances": qs,
        "preparations": PreparationMoteur.choices, "preparation": preparation,
        "motoristes": ToleranceMoteur.objects.order_by("motoriste").values_list("motoriste", flat=True).distinct(),
        "motoriste": motoriste,
        "peut_supprimer": _peut_supprimer(request.user),
    })


def _moteurs_en_base(request):
    """
    Moteurs du référentiel (MoteurVoiture) filtrés en cascade : constructeur → cylindrée → nombre de cylindres →
    puissance ; pour chacun, les tolérances déjà saisies (code moteur, règles générales du constructeur, préparations).
    """
    from .tolerances import normaliser_code, normaliser_motoriste
    g = request.GET
    f = {"m_motoriste": (g.get("m_motoriste") or "").strip(), "m_cylindree": g.get("m_cylindree") or "",
         "m_cylindres": g.get("m_cylindres") or "", "m_puissance": g.get("m_puissance") or ""}
    base = MoteurVoiture.objects.all()
    options = {"motoristes_base": sorted({m for m in base.values_list("motoriste", flat=True) if m}, key=str.casefold)}
    qs = base
    if f["m_motoriste"]:
        qs = qs.filter(motoriste__iexact=f["m_motoriste"])
    options["cylindrees"] = sorted({c for c in qs.values_list("cylindree_l", flat=True) if c})
    try:
        if f["m_cylindree"]:
            qs = qs.filter(cylindree_l=float(f["m_cylindree"]))
        options["nb_cylindres"] = sorted({n for n in qs.values_list("nombre_cylindres", flat=True) if n})
        if f["m_cylindres"]:
            qs = qs.filter(nombre_cylindres=int(f["m_cylindres"]))
        options["puissances"] = sorted({p for p in qs.values_list("puissance_ch", flat=True) if p})
        if f["m_puissance"]:
            qs = qs.filter(puissance_ch=int(f["m_puissance"]))
    except ValueError:
        qs = qs.none()
    filtre_actif = any(f.values())
    moteurs = []
    total = 0
    if filtre_actif:
        total = qs.count()
        # Tolérances existantes : {(constructeur, code normalisé): [préparations]}
        refs = {}
        for t in ToleranceMoteur.objects.only("motoriste", "code_moteur", "preparation"):
            refs.setdefault((normaliser_motoriste(t.motoriste), normaliser_code(t.code_moteur)), []).append(t)
        for m in qs.order_by("motoriste", "cylindree_l", "nombre_cylindres", "puissance_ch", "code_moteur")[:200]:
            cle_m = normaliser_motoriste(m.motoriste)
            propres = refs.get((cle_m, normaliser_code(m.code_moteur)), [])
            m.tol_preparations = sorted({t.get_preparation_display() for t in propres}, key=str)
            m.tol_standard = any(t.preparation == "standard" for t in propres)
            m.tol_generale = bool(refs.get((cle_m, "")))
            moteurs.append(m)
    return {"filtres_moteurs": f, "options_moteurs": options, "moteurs_base": moteurs,
            "moteurs_total": total, "moteurs_filtre_actif": filtre_actif}


def _retour(request, tolerance=None):
    suivant = request.POST.get("next") or request.GET.get("next")
    if suivant and suivant.startswith("/"):
        return redirect(suivant)
    return redirect(reverse("voiture_moteur:tolerances_liste"))


@never_cache
@login_required
def tolerance_modifier(request, pk=None):
    """Création (?motoriste=&code_moteur=, ou depuis une fiche moteur) ou modification d'une référence."""
    tolerance = get_object_or_404(ToleranceMoteur, pk=pk) if pk else None
    if request.method == "POST":
        form = ToleranceMoteurForm(request.POST, instance=tolerance)
        if form.is_valid():
            tolerance = form.save()
            messages.success(request, _("Tolérances constructeur « %(t)s » enregistrées.") % {"t": tolerance})
            return _retour(request, tolerance)
        messages.error(request, _("Le formulaire contient des erreurs."))
    else:
        initial = {}
        if not tolerance:
            initial = {"motoriste": request.GET.get("motoriste", ""), "code_moteur": request.GET.get("code_moteur", ""),
                       "preparation": request.GET.get("preparation", "standard")}
        form = ToleranceMoteurForm(instance=tolerance, initial=initial)
    return render(request, "voiture_moteur/tolerance_form.html", {
        "form": form, "tolerance": tolerance, "next": request.GET.get("next", ""),
    })


@login_required
def tolerances_du_moteur(request, moteur_id):
    """Saisie des tolérances du code moteur d'une fiche moteur (référence existante ou nouvelle)."""
    moteur = get_object_or_404(MoteurVoiture, id=moteur_id)
    _generale, specifique = references(moteur.motoriste, moteur.code_moteur)
    suivant = reverse("voiture_moteur:moteur_detail", kwargs={"moteur_id": moteur.id})
    if specifique:
        return redirect(f"{reverse('voiture_moteur:tolerance_modifier', kwargs={'pk': specifique.pk})}?"
                        + urlencode({"next": suivant}))
    return redirect(f"{reverse('voiture_moteur:tolerance_ajouter')}?" + urlencode({
        "motoriste": moteur.motoriste, "code_moteur": moteur.code_moteur, "next": suivant}))


@login_required
def tolerance_supprimer(request, pk):
    tolerance = get_object_or_404(ToleranceMoteur, pk=pk)
    if not _peut_supprimer(request.user):
        messages.error(request, _("Accès refusé"))
    elif request.method == "POST":
        nom = str(tolerance)
        tolerance.delete()
        messages.success(request, _("Tolérances constructeur « %(t)s » supprimées.") % {"t": nom})
    return _retour(request)


def tableau_tolerances(moteur):
    """Tolérances applicables à un moteur, par groupe : [(titre, [{libelle, valeur, origine}])], sources."""
    from .data.tolerances_ref import reference_livree
    generale, specifique = references(moteur.motoriste, moteur.code_moteur)
    livree = reference_livree(moteur.motoriste, moteur.code_moteur)
    valeurs_obj = lambda t: {c: getattr(t, c) for c, _l, _g in CHAMPS_TOLERANCES + CHAMPS_CHAMBRE} if t else {}  # noqa: E731
    valeurs, origine = fusionner(valeurs_obj(generale), valeurs_obj(specifique), livree.valeurs if livree else None)
    groupes = []
    for cle, titre in GROUPES:
        lignes = [{"libelle": lib, "valeur": valeurs[c], "origine": origine[c]}
                  for c, lib, g in CHAMPS_TOLERANCES + CHAMPS_CHAMBRE if g == cle and c in valeurs]
        if lignes:
            groupes.append((titre, lignes))
    if livree is not None and "referentiel" not in origine.values():
        livree = None
    return groupes, generale, specifique, livree
