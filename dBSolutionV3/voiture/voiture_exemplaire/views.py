from django.core.exceptions import ValidationError
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from django.shortcuts import  redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from django.views.decorators.cache import never_cache
from .forms import VoitureExemplaireForm, VoitureExemplaireFinanceForm, FINANCE_FIELDS, FINANCE_FIELDS_OPTIONNELS, \
    FINANCE_FIELDS_USAGE
from .models import VoitureExemplaire
from ..voiture_modele.models import VoitureModele
from ..voiture_moteur.models import MoteurVoiture
from django.utils.translation import gettext as _
from ..voiture_boite.models import VoitureBoite
from ..voiture_embrayage.models import VoitureEmbrayage
from ..voiture_freins_av.models import VoitureFreinsAV
from ..voiture_freins_ar.models import VoitureFreinsAR
from ..voiture_pneus.models import VoiturePneus, TrainPneus
from ..voiture_pneus import services_trains as trains_services
from django.db.models import Q
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.utils.dateparse import parse_date
from django.db.models.deletion import ProtectedError



@never_cache
@login_required
def liste_exemplaires(request, modele_id):
    modele = get_object_or_404(
        VoitureModele,
        id=modele_id,
    )

    exemplaires = (
        VoitureExemplaire.objects
        .filter(voiture_modele=modele)
        .order_by("id")
    )

    # Décomposer l'immatriculation belge (1-ABC-234)
    for ex in exemplaires:
        immat = (ex.immatriculation or "").replace("-", "").upper()

        if len(immat) == 7:
            ex.chiffre = immat[0]
            ex.lettres = immat[1:4]
            ex.chiffres = immat[4:7]
        else:
            ex.chiffre = ""
            ex.lettres = ""
            ex.chiffres = ""

    return render(
        request,
        "voiture_exemplaire/liste_exemplaires.html",
        {
            "modele": modele,
            "exemplaires": exemplaires,
        },
    )


def _statut_ancetre(exemplaire):
    try:
        from core.ancetres import statut_ancetre
        return statut_ancetre(exemplaire)
    except Exception:
        return None


@never_cache
@login_required
def voiture_exemplaire_detail(request, exemplaire_id):
    exemplaire = get_object_or_404(
        VoitureExemplaire,
        id=exemplaire_id,
    )

    modele = exemplaire.voiture_modele
    marque = modele.voiture_marque

    for moteur in exemplaire.moteurs.all():
        moteur.save()

    exemplaire.refresh_from_db()

    trains_services.initialiser_trains(exemplaire)
    trains_pneus = trains_services.resume_trains(exemplaire)

    return render(
        request,
        "voiture_exemplaire/detail_exemplaire.html",
        {
            "exemplaire": exemplaire,
            "modele": modele,
            "marque": marque,
            "trains_pneus": trains_pneus,
            "ancetre": _statut_ancetre(exemplaire),
            "a_tambours_av": exemplaire.freins_tambours.filter(essieu="AV").exists(),
            "a_tambours_ar": exemplaire.freins_tambours.filter(essieu="AR").exists(),
            "a_seconde_monte": any(p["autres_actifs"] or (p["train_monte"] and p["train_monte"].monte == "seconde") for p in trains_pneus),
            "finance_autorisee": _finance_autorise(request.user),
            "jauge_entretien": _jauge_entretien(exemplaire),
            **_depuis_achat(request, exemplaire),
        },
    )


def _jauge_entretien(exemplaire):
    """Part de l'intervalle d'entretien déjà parcourue (barre de la fiche) ; None sans échéance kilométrique."""
    prochain, intervalle = exemplaire.prochain_entretien_km, exemplaire.intervalle_entretien
    if not prochain or not intervalle:
        return None
    parcourus = max(0, (exemplaire.kilometres_chassis or 0) - (prochain - intervalle))
    pct = round(parcourus * 100 / intervalle)
    return {"parcourus": parcourus, "pct": min(pct, 100),
            "niveau": "depasse" if pct > 100 else "attention" if pct >= 85 else ""}


def _depuis_achat(request, exemplaire):
    """Bloc « Depuis l'achat » de la fiche : consommation estimée et, pour les rôles finance, coûts d'entretien."""
    from core.conso_achat import conso_depuis_achat
    res = {"conso_achat": conso_depuis_achat(exemplaire, "carburant"),
           "conso_achat_elec": conso_depuis_achat(exemplaire, "electricite"),
           "couts_achat": None}
    if _finance_autorise(request.user):
        from .cout_km import couts_depuis_achat
        res["couts_achat"] = couts_depuis_achat(exemplaire)
    sources = [res["couts_achat"], res["conso_achat"], res["conso_achat_elec"]]
    res["km_achat"] = next((x["km"] for x in sources if x and x.get("km")), None)
    return res

# ------------------------------------------------------------------
# Liaison moteur / boîte / embrayage : composants compatibles d'abord
# ------------------------------------------------------------------
def _exemplaire_autorise(request, exemplaire_id):
    exemplaire = get_object_or_404(VoitureExemplaire, id=exemplaire_id)
    societe = getattr(request.user, "societe", None)
    if not request.user.is_superuser and societe is not None and exemplaire.societe_id != societe.pk:
        return None
    return exemplaire


def _choix_composants(exemplaire, modele_cls, relation_modele, ordre):
    """
    (compatibles, autres) : les composants liés au modèle du véhicule (référentiel
    populate_voitures) puis le reste du catalogue ; les composants déjà liés sont retirés.
    """
    deja = getattr(exemplaire, relation_modele["exemplaire"]).values_list("pk", flat=True)
    tous = modele_cls.objects.exclude(pk__in=list(deja)).order_by(*ordre)
    compatibles = modele_cls.objects.none()
    if exemplaire.voiture_modele_id:
        compatibles = tous.filter(voitures_modeles=exemplaire.voiture_modele_id).distinct()
    autres = tous.exclude(pk__in=list(compatibles.values_list("pk", flat=True)))
    return compatibles, autres


def _avec_libelles(objets, type_composant):
    """Composants proposés en cartes : ajoute libelle_choix (même libellé que la recherche du catalogue)."""
    from .catalogue import configuration
    cfg = configuration(type_composant)
    liste = list(objets)
    for o in liste:
        o.libelle_choix = cfg["libelle"](o)
    return liste


def _moteurs_du_modele(exemplaire, compatibles):
    from .compatibilite import moteurs_compatibles
    if not exemplaire.voiture_modele_id:
        return compatibles
    deja = set(exemplaire.moteurs.values_list("pk", flat=True))
    return [m for m in moteurs_compatibles(exemplaire.voiture_modele) if m.pk not in deja] or compatibles


def _contexte_liaison(exemplaire, etape):
    """
    Étapes de liaison moteur → boîte → embrayage : ce qui est repris du véhicule (marque, modèle, moteur, boîte)
    et le titre des composants proposés.
    """
    from .compatibilite import libelle_embrayage, libelle_moteur
    from ..voiture_boite.choix import libelle_boite
    modele = exemplaire.voiture_modele
    moteurs = [libelle_moteur(m) for m in exemplaire.moteurs.all()]
    boites = [libelle_boite(b) for b in exemplaire.boites.all()]
    embrayages = [libelle_embrayage(e) for e in exemplaire.embrayages.all()]
    nom_modele = " ".join(x for x in (getattr(modele, "nom_modele", ""), getattr(modele, "generation", ""),
                                      getattr(modele, "nom_variante", "")) if x)
    if etape == "moteur":
        titre = _("Moteurs possibles pour %(modele)s") % {"modele": f"{exemplaire.voiture_marque} {nom_modele}".strip()}
    elif etape == "boite":
        titre = (_("Boîtes possibles avec le moteur %(moteur)s") % {"moteur": ", ".join(moteurs)} if moteurs
                 else _("Boîtes possibles pour ce modèle (aucun moteur lié)"))
    else:
        if boites or moteurs:
            titre = _("Embrayages possibles avec %(composants)s") % {
                "composants": " · ".join(x for x in (", ".join(boites), ", ".join(moteurs)) if x)}
        else:
            titre = _("Embrayages possibles pour ce modèle (ni boîte ni moteur liés)")
    etapes = [("moteur", _("Moteur"), "voiture_exemplaire:lier_moteur_exemplaire"),
              ("boite", _("Boîte"), "voiture_exemplaire:lier_boite_exemplaire"),
              ("embrayage", _("Embrayage"), "voiture_exemplaire:lier_embrayage_exemplaire")]
    return {"etape": etape, "etapes_liaison": etapes, "titre_compatibles": titre, "repris": {
        "marque": str(exemplaire.voiture_marque or ""), "modele": nom_modele,
        "moteurs": moteurs, "boites": boites, "embrayages": embrayages}}


def _etape_suivante(exemplaire, etape):
    """Après un moteur : la boîte ; après une boîte : l'embrayage (s'il y en a un possible) ; puis la fiche."""
    from .compatibilite import embrayages_pour
    if etape == "moteur" and not exemplaire.boites.exists():
        return redirect("voiture_exemplaire:lier_boite_exemplaire", exemplaire_id=exemplaire.id)
    if etape in ("moteur", "boite") and not exemplaire.embrayages.exists() and exemplaire.voiture_modele_id \
            and embrayages_pour(exemplaire.voiture_modele, list(exemplaire.boites.all()), list(exemplaire.moteurs.all())):
        return redirect("voiture_exemplaire:lier_embrayage_exemplaire", exemplaire_id=exemplaire.id)
    return redirect("voiture_exemplaire:voiture_exemplaire_detail", exemplaire_id=exemplaire.id)


def _boites_avec_moteur(exemplaire, compatibles):
    from .compatibilite import boites_pour
    moteurs = list(exemplaire.moteurs.all())
    if not exemplaire.voiture_modele_id or not moteurs:
        return compatibles
    deja = set(exemplaire.boites.values_list("pk", flat=True))
    filtrees = [b for b in boites_pour(exemplaire.voiture_modele, moteurs) if b.pk not in deja]
    return filtrees or compatibles


def _embrayages_avec_boite(exemplaire, compatibles):
    from .compatibilite import embrayages_pour
    if not exemplaire.voiture_modele_id:
        return compatibles
    boites, moteurs = list(exemplaire.boites.all()), list(exemplaire.moteurs.all())
    if not boites and not moteurs:
        return compatibles
    deja = set(exemplaire.embrayages.values_list("pk", flat=True))
    return [e for e in embrayages_pour(exemplaire.voiture_modele, boites, moteurs) if e.pk not in deja]


def _pneus_meme_dimension(pneus, pneu):
    """Pneus de même dimension que les pneus actuels (proposés en premier)."""
    if pneu is None:
        return []
    return pneus.filter(pneus_largeur=pneu.pneus_largeur, pneus_hauteur=pneu.pneus_hauteur,
                        pneus_jante=pneu.pneus_jante).order_by("manufacturier", "nom_type")[:30]


def lier_composants_uniques(exemplaire, boite=None, moteur=None, embrayage=None):
    """
    À la création d'un véhicule : lie automatiquement le moteur, la boîte, l'embrayage et les
    freins avant / arrière quand le modèle n'en a qu'un seul de compatible. Retourne la liste des composants liés.

    boite : boîte choisie dans le formulaire (modèle existant en manuelle et en automatique). L'embrayage suit
    la boîte : celui du référentiel lié à cette boîte ; aucun pour une boîte automatique sans embrayage
    (convertisseur, e-CVT, réducteur…).
    """
    from ..voiture_boite.models import TypeBoite
    from ..voiture_embrayage.models import VoitureEmbrayage as _Embrayage
    from ..voiture_freins_tambours.models import VoitureFreinsTambour as _Tambour
    lies = []
    if not exemplaire.voiture_modele_id:
        return lies
    modele_id = exemplaire.voiture_modele_id

    def lier(composant):
        composant.voitures_exemplaires.add(exemplaire)
        lies.append(composant)

    from .compatibilite import boites_pour, embrayages_pour
    # Moteur : celui choisi, sinon le seul de la variante
    if moteur is None:
        moteurs = MoteurVoiture.objects.filter(voitures_modeles=modele_id).distinct()
        if moteurs.count() == 1:
            moteur = moteurs.first()
    if moteur is not None and not exemplaire.moteurs.filter(pk=moteur.pk).exists():
        lier(moteur)

    # Boîte : celle choisie, sinon la seule possible avec ce moteur
    if boite is None:
        boites = boites_pour(exemplaire.voiture_modele, [moteur] if moteur else None)
        if len(boites) == 1:
            boite = boites[0]
    if boite is not None and not exemplaire.boites.filter(pk=boite.pk).exists():
        lier(boite)

    # Embrayage : celui choisi, sinon le seul possible avec cette boîte et ce moteur
    if not exemplaire.embrayages.exists():
        if embrayage is None:
            possibles = embrayages_pour(exemplaire.voiture_modele, [boite] if boite else None,
                                        [moteur] if moteur else None)
            if len(possibles) == 1:
                embrayage = possibles[0]
        if embrayage is not None:
            lier(embrayage)

    # Freins
    # Avant : disques OU tambours avant ; arrière : disques OU tambours arrière (un seul possible par essieu)
    for cls, rel, essieu in ((VoitureFreinsAV, "freins_av", "AV"), (VoitureFreinsAR, "freins_ar", "AR")):
        if getattr(exemplaire, rel).exists() or exemplaire.freins_tambours.filter(essieu=essieu).exists():
            continue
        possibles = list(cls.objects.filter(voitures_modeles=modele_id).distinct()[:2]) + list(
            _Tambour.objects.filter(voitures_modeles=modele_id, essieu=essieu).distinct()[:2])
        if len(possibles) == 1:
            lier(possibles[0])
    return lies


@login_required
def lier_boite_exemplaire(request, exemplaire_id):
    exemplaire = _exemplaire_autorise(request, exemplaire_id)
    if exemplaire is None:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    compatibles, autres = _choix_composants(exemplaire, VoitureBoite, {"exemplaire": "boites"},
                                            ("fabricant", "nom_du_type"))
    boites = autres

    if request.method == "POST":
        boite_id = request.POST.get("boite_id")
        if boite_id:
            boite = get_object_or_404(VoitureBoite, id=boite_id)
            boite.voitures_exemplaires.add(exemplaire)
            messages.success(request, _("La boîte de vitesse a été liée au véhicule '%(voiture_marque)s %(immatriculation)s' avec succès.") % {"voiture_marque": exemplaire.voiture_marque, "immatriculation": exemplaire.immatriculation})


            return _etape_suivante(exemplaire, "boite")
        else:
            messages.error(request, _("Veuillez sélectionner une boîte à lier."))

    return render(request, "voiture_exemplaire/lier_boite.html", {
        "exemplaire": exemplaire,
        "boites": boites,
        # boîtes possibles avec le moteur du véhicule (sinon toutes celles du modèle)
        "compatibles": _avec_libelles(_boites_avec_moteur(exemplaire, compatibles), "boite"),
        **_contexte_liaison(exemplaire, "boite"),
        "title": _("Lier une boîte de vitesse à un véhicule"),
    })




EMPLACEMENTS = VoiturePneus.EmplacementPneus


def _pneus_compatibles(request, position):
    """Pneus du catalogue de la société compatibles avec l'essieu."""
    return (
        VoiturePneus.objects
        .filter(emplacement__in=[position, EMPLACEMENTS.AVANT_ET_ARRIERE])
        .filter(Q(societe=getattr(request.user, "societe", None)) | Q(societe__isnull=True))
        .order_by("manufacturier")
    )


def _monte_demandee(request):
    monte = request.POST.get("monte") or request.GET.get("monte") or TrainPneus.Monte.PREMIERE
    return monte if monte in TrainPneus.Monte.values else TrainPneus.Monte.PREMIERE


def _lier_pneus(request, exemplaire_id, emplacement, url_name, titre):
    exemplaire = get_object_or_404(VoitureExemplaire, id=exemplaire_id)
    monte = _monte_demandee(request)
    pneus = _pneus_compatibles(request, emplacement)

    trains_services.initialiser_trains(exemplaire)

    if request.method == "POST":
        pneu_id = request.POST.get("pneu_id")

        if pneu_id:
            pneu = get_object_or_404(pneus, id=pneu_id)
            trains_services.lier_pneus(exemplaire, emplacement, monte, pneu)

            messages.success(
                request,
                _("Les pneus (%(monte)s) ont été liés au véhicule « %(vehicule)s » avec succès.") % {
                    "monte": TrainPneus.Monte(monte).label,
                    "vehicule": f"{exemplaire.voiture_marque} {exemplaire.immatriculation}",
                },
            )
            return redirect(f"{reverse(url_name, kwargs={'exemplaire_id': exemplaire.id})}?monte={monte}")

        messages.error(request, _("Veuillez sélectionner des pneus à lier."))

    train = trains_services.train_actif(exemplaire, emplacement, monte)
    pneu_actuel = train.voiture_pneus if train else None

    return render(
        request,
        "voiture_exemplaire/lier_pneus.html",
        {
            "exemplaire": exemplaire,
            "pneus": pneus,
            "title": titre,
            "emplacement": emplacement,  # "avant" ou "arriere"
            "monte": monte,              # "premiere" ou "seconde"
            "montes": TrainPneus.Monte.choices,
            "train": train,
            "pneu_actuel": pneu_actuel,
            "compatibles": _avec_libelles(_pneus_meme_dimension(pneus, pneu_actuel), f"pneus_{emplacement}"),
            "type_catalogue": f"pneus_{emplacement}",
        },
    )


@login_required
def lier_pneus_av(request, exemplaire_id):
    return _lier_pneus(
        request,
        exemplaire_id,
        emplacement=EMPLACEMENTS.AVANT,
        url_name="voiture_exemplaire:lier_pneus_av",
        titre=_("Lier des pneus avant à un véhicule"),
    )


@login_required
def lier_pneus_ar(request, exemplaire_id):
    return _lier_pneus(
        request,
        exemplaire_id,
        emplacement=EMPLACEMENTS.ARRIERE,
        url_name="voiture_exemplaire:lier_pneus_ar",
        titre=_("Lier des pneus arrière à un véhicule"),
    )


def _entier_positif(valeur, defaut):
    try:
        valeur = int(str(valeur).replace(" ", "").replace(".", ""))
    except (TypeError, ValueError):
        return defaut
    return valeur if valeur >= 0 else defaut


@login_required
def remplacer_train_pneus(request, exemplaire_id, position):
    exemplaire = get_object_or_404(VoitureExemplaire, id=exemplaire_id)
    if position not in TrainPneus.Position.values:
        return redirect("voiture_exemplaire:voiture_exemplaire_detail", exemplaire_id=exemplaire.id)

    trains_services.initialiser_trains(exemplaire)
    monte = _monte_demandee(request)
    pneus = _pneus_compatibles(request, position)
    km_actuel = exemplaire.kilometres_chassis or 0
    train = trains_services.train_actif(exemplaire, position, monte)

    if request.method == "POST":
        pneu_id = request.POST.get("pneu_id")
        km = _entier_positif(request.POST.get("km_chassis"), km_actuel)
        date = parse_date(request.POST.get("date_remplacement") or "") or timezone.localdate()

        erreurs = []
        if not pneu_id:
            erreurs.append(_("Veuillez sélectionner les nouveaux pneus."))
        if km < km_actuel:
            erreurs.append(
                _("Le kilométrage (%(km)s) ne peut pas être inférieur au kilométrage actuel du véhicule (%(actuel)s).")
                % {"km": km, "actuel": km_actuel}
            )

        if not erreurs:
            pneu = get_object_or_404(pneus, id=pneu_id)
            ancien, nouveau = trains_services.remplacer_train(exemplaire, position, monte, pneu, km, date)
            if ancien:
                messages.success(
                    request,
                    _("Train n°%(ancien)s archivé (%(km)s km). Nouveau train n°%(nouveau)s installé à 0 km.")
                    % {"ancien": ancien.numero, "km": ancien.km_effectues, "nouveau": nouveau.numero},
                )
            else:
                messages.success(
                    request,
                    _("Train n°%(nouveau)s installé.") % {"nouveau": nouveau.numero},
                )
            return redirect("voiture_exemplaire:voiture_exemplaire_detail", exemplaire_id=exemplaire.id)

        for erreur in erreurs:
            messages.error(request, erreur)

    return render(
        request,
        "voiture_exemplaire/remplacer_train_pneus.html",
        {
            "exemplaire": exemplaire,
            "position": position,
            "position_label": TrainPneus.Position(position).label,
            "monte": monte,
            "montes": TrainPneus.Monte.choices,
            "train": train,
            "pneus": pneus,
            "compatibles": _avec_libelles(_pneus_meme_dimension(pneus, train.voiture_pneus if train else None),
                                          f"pneus_{position}"),
            "type_catalogue": f"pneus_{position}",
            "km_actuel": km_actuel,
            "aujourdhui": timezone.localdate(),
        },
    )


@login_required
def basculer_monte_pneus(request, exemplaire_id):
    exemplaire = get_object_or_404(VoitureExemplaire, id=exemplaire_id)
    if request.method != "POST":
        return redirect("voiture_exemplaire:voiture_exemplaire_detail", exemplaire_id=exemplaire.id)

    km_actuel = exemplaire.kilometres_chassis or 0
    km = _entier_positif(request.POST.get("km_chassis"), km_actuel)
    if km < km_actuel:
        messages.error(
            request,
            _("Le kilométrage (%(km)s) ne peut pas être inférieur au kilométrage actuel du véhicule (%(actuel)s).")
            % {"km": km, "actuel": km_actuel},
        )
    else:
        nb = trains_services.basculer_monte(exemplaire, km)
        if nb:
            messages.success(request, _("Monte basculée (première ↔ seconde) au kilométrage %(km)s.") % {"km": km})
        else:
            messages.error(request, _("Aucune seconde monte n'est enregistrée pour ce véhicule."))

    return redirect("voiture_exemplaire:voiture_exemplaire_detail", exemplaire_id=exemplaire.id)





@login_required
def lier_moteur_exemplaire(request, exemplaire_id):
    exemplaire = _exemplaire_autorise(request, exemplaire_id)
    if exemplaire is None:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    compatibles, autres = _choix_composants(exemplaire, MoteurVoiture, {"exemplaire": "moteurs"},
                                            ("motoriste", "code_moteur"))
    moteurs = autres

    if request.method == "POST":
        moteur_id = request.POST.get("moteur_id")
        if moteur_id:
            moteur = get_object_or_404(MoteurVoiture, id=moteur_id)
            premier_moteur = not exemplaire.moteurs.exists()
            moteur.voitures_exemplaires.add(exemplaire)
            # Premier moteur lié : l'intervalle d'entretien du véhicule suit celui du moteur
            from .models import KilometresEntretien, intervalle_moteur
            intervalle = intervalle_moteur(moteur)
            if premier_moteur and intervalle is not None and intervalle != exemplaire.kilometres_entretien:
                exemplaire.kilometres_entretien = intervalle
                exemplaire.save(update_fields=["kilometres_entretien"])
                if intervalle == KilometresEntretien.TEMOIN:
                    messages.info(request, _("Moteur électrique : entretien du véhicule au déclenchement du témoin."))
                else:
                    messages.info(request, _("Intervalle d'entretien du véhicule réglé sur celui du moteur : %(km)s km")
                                  % {"km": f"{intervalle:,}".replace(",", " ")})
            messages.success(request, _("Le moteur a été lié au véhicule '%(voiture_marque)s %(immatriculation)s' avec succès.") % {"voiture_marque": exemplaire.voiture_marque, "immatriculation": exemplaire.immatriculation})


            return _etape_suivante(exemplaire, "moteur")
        else:
            messages.error(request, _("Veuillez sélectionner un moteur à lier."))

    return render(request, "voiture_exemplaire/lier_moteur.html", {
        "exemplaire": exemplaire,
        "moteurs": moteurs,
        # moteurs possibles pour la marque et le modèle du véhicule (variante, sinon sa génération)
        "compatibles": _avec_libelles(_moteurs_du_modele(exemplaire, compatibles), "moteur"),
        **_contexte_liaison(exemplaire, "moteur"),
        "title": _("Lier un moteur à un véhicule"),
    })



@login_required
def lier_embrayage_exemplaire(request, exemplaire_id):
    exemplaire = _exemplaire_autorise(request, exemplaire_id)
    if exemplaire is None:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    compatibles, autres = _choix_composants(exemplaire, VoitureEmbrayage, {"exemplaire": "embrayages"},
                                            ("fabricant", "type_embrayage"))
    embrayages = autres

    if request.method == "POST":
        embrayage_id = request.POST.get("embrayage_id")
        if embrayage_id:
            embrayage = get_object_or_404(VoitureEmbrayage, id=embrayage_id)
            embrayage.voitures_exemplaires.add(exemplaire)
            messages.success(request, _("L'embrayage a été lié au véhicule '%(voiture_marque)s %(immatriculation)s' avec succès.") % {"voiture_marque": exemplaire.voiture_marque, "immatriculation": exemplaire.immatriculation})


            return _etape_suivante(exemplaire, "embrayage")
        else:
            messages.error(request, _("Veuillez sélectionner un embrayage à lier."))

    return render(request, "voiture_exemplaire/lier_embrayage.html", {
        "exemplaire": exemplaire,
        "embrayages": embrayages,
        # embrayages possibles avec la boîte et le moteur du véhicule
        "compatibles": _avec_libelles(_embrayages_avec_boite(exemplaire, compatibles), "embrayage"),
        **_contexte_liaison(exemplaire, "embrayage"),
        "title": _("Lier un embrayage à un véhicule"),
    })



def _lier_systeme_freinage(request, exemplaire_id, modele_cls, relation, ordre, gabarit, nom_url, cote):
    """Lien d'un système de freinage (avant / arrière) : systèmes du modèle du véhicule en premier."""
    exemplaire = _exemplaire_autorise(request, exemplaire_id)
    if exemplaire is None:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    compatibles, autres = _choix_composants(exemplaire, modele_cls, {"exemplaire": relation}, ordre)
    from ..voiture_freins_tambours.models import VoitureFreinsTambour
    essieu = "AV" if cote == "av" else "AR"
    t_compatibles, _t_autres = _choix_composants(exemplaire, VoitureFreinsTambour, {"exemplaire": "freins_tambours"},
                                                ("designation", "diametre_tambour"))
    t_compatibles = t_compatibles.filter(essieu=essieu)

    if request.method == "POST" and request.POST.get("tambour_id"):
        # Freins à tambours de cet essieu
        modele_cls = VoitureFreinsTambour
        frein_id = request.POST.get("tambour_id")
        frein = get_object_or_404(VoitureFreinsTambour, id=frein_id, essieu=essieu)
        frein.voitures_exemplaires.add(exemplaire)
        if exemplaire.voiture_modele_id:
            frein.voitures_modeles.add(exemplaire.voiture_modele_id)
        if getattr(exemplaire, "voiture_marque_id", None):
            frein.fabricants.add(exemplaire.voiture_marque_id)
        msg = (_("Les tambours avant ont été liés au véhicule '%(voiture_marque)s %(immatriculation)s' avec succès.")
               if cote == "av" else
               _("Les tambours arrière ont été liés au véhicule '%(voiture_marque)s %(immatriculation)s' avec succès."))
        messages.success(request, msg % {"voiture_marque": exemplaire.voiture_marque,
                                         "immatriculation": exemplaire.immatriculation})
        return redirect(nom_url, exemplaire_id=exemplaire.id)

    if request.method == "POST":
        frein_id = request.POST.get("frein_id") or request.POST.get("frein_ar_id")
        if not frein_id:
            messages.error(request, _("Veuillez sélectionner un système de freinage à lier."))
            return redirect(nom_url, exemplaire_id=exemplaire.id)
        frein = get_object_or_404(modele_cls, id=frein_id)
        frein.voitures_exemplaires.add(exemplaire)
        # Le modèle du véhicule est équipé de ce système : il rejoint les modèles équipés
        if exemplaire.voiture_modele_id:
            frein.voitures_modeles.add(exemplaire.voiture_modele_id)
        # … et son constructeur rejoint les fabricants du système
        if getattr(exemplaire, "voiture_marque_id", None):
            frein.fabricants.add(exemplaire.voiture_marque_id)
        if cote == "av":
            msg = _("Le système de freinage avant a été lié au véhicule '%(voiture_marque)s %(immatriculation)s' avec succès.")
        else:
            msg = _("Le système de freinage arrière a été lié au véhicule '%(voiture_marque)s  %(immatriculation)s' avec succès.")
        messages.success(request, msg % {"voiture_marque": exemplaire.voiture_marque,
                                         "immatriculation": exemplaire.immatriculation})
        return redirect(nom_url, exemplaire_id=exemplaire.id)

    return {"exemplaire": exemplaire, "compatibles": compatibles, "autres": autres,
            "tambours_compatibles": _avec_libelles(t_compatibles, "tambour_" + cote),
            "type_tambour": "tambour_" + cote}


@login_required
def lier_freins(request, exemplaire_id):
    r = _lier_systeme_freinage(request, exemplaire_id, VoitureFreinsAV, "freins_av",
                               ("designation", "taille_disque_av"), "voiture_exemplaire/lier_frein.html",
                               "voiture_exemplaire:lier_frein", "av")
    if not isinstance(r, dict):
        return r
    return render(request, "voiture_exemplaire/lier_frein.html", {
        **r, "freins": r["autres"], "compatibles": _avec_libelles(r["compatibles"], "frein"),
        "title": _("Lier un système de freinage avant à un véhicule"),
    })


@login_required
def lier_frein_ar(request, exemplaire_id):
    r = _lier_systeme_freinage(request, exemplaire_id, VoitureFreinsAR, "freins_ar",
                               ("designation", "taille_disque_ar"), "voiture_exemplaire/lier_frein_ar.html",
                               "voiture_exemplaire:lier_frein_ar", "ar")
    if not isinstance(r, dict):
        return r
    return render(request, "voiture_exemplaire/lier_frein_ar.html", {
        **r, "freins_ar": r["autres"], "compatibles": _avec_libelles(r["compatibles"], "frein_ar"),
        "title": _("Lier un système de freinage arrière à un véhicule"),
    })







@login_required
def moteur_autocomplete(request):

    code = request.GET.get("code_moteur")
    motoriste = request.GET.get("motoriste")

    if not code or not motoriste:
        return JsonResponse({"error": _("Paramètres manquants")}, status=400)


    moteur = MoteurVoiture.objects.filter(code_moteur=code, motoriste=motoriste).first()
    if not moteur:
        return JsonResponse({"error": _("Moteur non trouvé")}, status=404)

    # Retourne les champs à remplir
    data = {
        "type_moteur": moteur.type_moteur,
        "carburant": moteur.carburant,
        "cylindree_l": moteur.cylindree_l,
        "distribution": moteur.distribution,
        "nombre_cylindres": moteur.nombre_cylindres,
        "architecture": moteur.architecture,
        "puissance_ch": moteur.puissance_ch,
        "puissance_tr_min": moteur.puissance_tr_min,
        "couple_nm": moteur.couple_nm,
        "couple_tr_min": moteur.couple_tr_min,
        "qualite_huile": moteur.qualite_huile,
        "quantite_huile_l": moteur.quantite_huile_l,
        "intervalle_km_entretien": moteur.intervalle_km_entretien,
    }

    return JsonResponse(data)



@login_required
def modifier_exemplaire(request, exemplaire_id):
    tenant = request.user.societe

    exemplaire = get_object_or_404(VoitureExemplaire, id=exemplaire_id)

    if request.method == "POST":
        form = VoitureExemplaireForm(
            request.POST,
            instance=exemplaire,
            user=request.user
        )

        if form.is_valid():
            exemplaire = form.save(commit=False)
            exemplaire.societe = tenant
            exemplaire.save()

            messages.success(
                request,
                _("Véhicule '%(vehicule)s' mis à jour avec succès.") % {
                    "vehicule": f"{exemplaire.voiture_marque} {exemplaire.immatriculation}"
                }
            )

            return redirect(
                f"{reverse('voiture_exemplaire:voiture_exemplaire_detail', kwargs={'exemplaire_id': exemplaire.id})}?saved=1"
            )

    else:
        form = VoitureExemplaireForm(
            instance=exemplaire,
            user=request.user
       )

    return render(request, "voiture_exemplaire/modifier_exemplaire.html", {
        "form": form,
        "exemplaire": exemplaire,
        "modele_couleurs": exemplaire.voiture_modele_id or "",
    })


    
@never_cache
@login_required
def liste_exemplaires_all(request):

    exemplaires = VoitureExemplaire.objects.select_related(
        'voiture_marque', 'voiture_modele', 'voiture_moteur'
    ).all().order_by('id')

    # Véhicules vendus (facture de vente émise) : onglet à part (?vendus=1), retirés de la liste de la flotte
    from voiture.voiture_exemplaire.models import TypeUtilisation, filtre_vendus, precharger_alertes
    vendus = request.GET.get("vendus") == "1"
    nb_vendus = filtre_vendus(exemplaires).count() if not vendus else None
    exemplaires = filtre_vendus(exemplaires, vendus=vendus)

    # Filtre par type d'utilisation (ex. ?utilisation=utilitaire : véhicules utilitaires de la société)
    utilisation = request.GET.get("utilisation", "")
    if utilisation in TypeUtilisation.values:
        exemplaires = exemplaires.filter(type_utilisation=utilisation)
    else:
        utilisation = ""

    # Alertes rodage / entretien : rodages validés chargés en une requête
    exemplaires = precharger_alertes(exemplaires)

    return render(
        request,
        'voiture_exemplaire/list.html',
        {
            'exemplaires': exemplaires,
            'utilisation': utilisation,
            'utilisation_label': dict(TypeUtilisation.choices).get(utilisation, ""),
            'vendus': vendus,
            'nb_vendus': nb_vendus,
        }
    )


@login_required
@require_POST
def temoin_entretien(request, exemplaire_id):
    """Entretien au témoin : signaler le témoin d'entretien allumé (date du jour ou saisie) ou l'éteindre."""
    from datetime import date as _date
    from django.utils import timezone
    societe = request.user.societe
    vehicules = VoitureExemplaire.objects.all() if request.user.is_superuser else VoitureExemplaire.objects.filter(
        Q(client__societe=societe) | Q(client__isnull=True, societe=societe))
    exemplaire = get_object_or_404(vehicules, id=exemplaire_id)
    if request.POST.get("action") == "eteindre":
        exemplaire.temoin_entretien_le = None
        messages.success(request, _("Témoin d'entretien éteint."))
    else:
        try:
            jour = _date.fromisoformat(request.POST.get("date") or "")
        except ValueError:
            jour = timezone.localdate()
        exemplaire.temoin_entretien_le = min(jour, timezone.localdate())
        messages.warning(request, _("Témoin d'entretien allumé : entretien à prévoir."))
    exemplaire.save(update_fields=["temoin_entretien_le"])
    return redirect("voiture_exemplaire:voiture_exemplaire_detail", exemplaire_id=exemplaire.pk)


def _intervalle_propose(modele):
    """Intervalle d'entretien proposé d'après le(s) moteur(s) du modèle (le plus fréquent) : au témoin (0)
    pour un modèle électrique, sinon None si inconnu."""
    from collections import Counter
    from .models import intervalle_moteur
    intervalles = Counter(
        i for i in (intervalle_moteur(m) for m in MoteurVoiture.objects.filter(voitures_modeles=modele)
                    .only("type_moteur", "carburant", "intervalle_km_entretien")) if i is not None
    )
    return intervalles.most_common(1)[0][0] if intervalles else None


def _creer_exemplaire(request, form, modele):
    """Enregistre le véhicule (formulaire valide) pour le modèle choisi ; liaisons automatiques et messages."""
    instance = form.save(commit=False)
    annee = form.cleaned_data.get("annee_production")
    instance.voiture_modele = modele
    instance.voiture_marque = modele.voiture_marque
    instance.societe = request.user.societe
    instance.est_apres_2010 = bool(annee and annee > 2010)
    instance.save()

    # Moteur / boîte / embrayage : boîte choisie (manuelle ou automatique) ou seule compatible ;
    # les autres composants sont liés d'office si le modèle n'en a qu'un de compatible
    for composant in lier_composants_uniques(instance, boite=getattr(form, "boite_choisie", None),
                                             moteur=getattr(form, "moteur_choisi", None),
                                             embrayage=getattr(form, "embrayage_choisi", None)):
        messages.info(request, _("Lié automatiquement : %(composant)s") % {"composant": composant})
    # Intervalle d'entretien : celui du moteur lié (si l'utilisateur n'a rien changé à la proposition)
    moteurs = list(instance.moteurs.all()[:2])
    if len(moteurs) == 1:
        from .models import intervalle_moteur
        intervalle = intervalle_moteur(moteurs[0])
        if intervalle is not None and "kilometres_entretien" not in form.changed_data \
                and intervalle != instance.kilometres_entretien:
            instance.kilometres_entretien = intervalle
            instance.save(update_fields=["kilometres_entretien"])

    messages.success(request, _("Véhicule '%(vehicule)s' créé avec succès.") % {
        "vehicule": f"{instance.voiture_marque} {instance.immatriculation}"})
    manquants = [nom for nom, rel in ((_("moteur"), instance.moteurs), (_("boîte de vitesses"), instance.boites),
                                      (_("embrayage"), instance.embrayages)) if not rel.exists()]
    if manquants:
        messages.info(request, _("À lier plus tard depuis la fiche du véhicule : %(liste)s.") % {"liste": ", ".join(manquants)})
    return instance


@login_required
def ajouter_exemplaire_all(request, modele_id):
    """Ajout d'un véhicule depuis la fiche d'un modèle (modèle déjà choisi)."""
    modele = get_object_or_404(VoitureModele, id=modele_id)
    marque = modele.voiture_marque

    if request.method == "POST":
        form = VoitureExemplaireForm(request.POST, user=request.user, modele=modele)
        if form.is_valid():
            _creer_exemplaire(request, form, modele)
            return redirect(
                f"{reverse('voiture_exemplaire:voiture_exemplaire', kwargs={'modele_id': modele.id})}?saved=1"
            )
    else:
        initial = {"voiture_marque": marque, "voiture_modele": modele}
        intervalle = _intervalle_propose(modele)
        if intervalle is not None:
            initial["kilometres_entretien"] = intervalle
        form = VoitureExemplaireForm(user=request.user, initial=initial, modele=modele)

    return render(request, "voiture_exemplaire/ajouter_exemplaire_all.html", {
        "form": form,
        "modele": modele,
        "marque": marque,
        "modele_couleurs": modele.pk,
    })


@login_required
def ajouter_exemplaire(request):
    """
    Ajout d'un véhicule depuis la liste des véhicules : marque → modèle → génération → variante (référentiel des
    modèles), puis les données du véhicule. ?modele=<id> : sélection préremplie.
    """
    if request.method == "POST":
        form = VoitureExemplaireForm(request.POST, user=request.user, cascade=True)
        if form.is_valid():
            instance = _creer_exemplaire(request, form, form.cleaned_data["voiture_modele"])
            return redirect("voiture_exemplaire:voiture_exemplaire_detail", exemplaire_id=instance.pk)
        modele_choisi = form.cleaned_data.get("voiture_modele") if hasattr(form, "cleaned_data") else None
    else:
        initial = {}
        modele_choisi = None
        modele_id = request.GET.get("modele")
        if modele_id:
            try:
                modele_choisi = VoitureModele.objects.select_related("voiture_marque").get(pk=modele_id)
            except (VoitureModele.DoesNotExist, ValueError, ValidationError):
                modele_choisi = None
        if modele_choisi:
            initial = {"voiture_marque": modele_choisi.voiture_marque, "voiture_modele": modele_choisi}
            intervalle = _intervalle_propose(modele_choisi)
            if intervalle is not None:
                initial["kilometres_entretien"] = intervalle
        form = VoitureExemplaireForm(user=request.user, initial=initial, cascade=True)

    return render(request, "voiture_exemplaire/ajouter_exemplaire.html", {
        "form": form,
        "modele_choisi": modele_choisi,
    })


@login_required
def referentiel_modeles(request):
    """
    Modèles d'une marque (?marque=<id>) pour le formulaire d'ajout : modèle, génération, phase, variante, années,
    portes, places, réservoir / batterie, moteurs compatibles et intervalle d'entretien proposé.
    """
    from collections import Counter
    from .models import intervalle_entretien_valide
    from ..voiture_boite.choix import boites_json, boites_par_variante
    marque = request.GET.get("marque")
    if not marque:
        return JsonResponse({"modeles": []})
    try:
        qs = (VoitureModele.objects.filter(voiture_marque_id=marque)
              .prefetch_related("moteurs", "boites__embrayages", "embrayages__boites").order_by("nom_modele", "annee_debut", "generation", "phase", "nom_variante"))
        from ..voiture_modele.tri import trier_modeles
        modeles = trier_modeles(qs.select_related("voiture_marque"))
    except (ValueError, ValidationError):
        return JsonResponse({"modeles": []})
    # Boîtes par variante (sinon celles de la génération, puis du modèle) : choix si plusieurs
    boites = boites_par_variante(modeles)
    # Moteurs de chaque variante, boîtes possibles par moteur, embrayages (boîtes / moteurs compatibles)
    from .compatibilite import compatibilites_json
    compat = compatibilites_json(modeles, boites)
    from ..voiture_boite.choix import dedoublonner, libelle_boite
    for m in modeles:
        alias = {}
        boites[m.pk] = dedoublonner(boites[m.pk], libelle_boite, alias)
        c = compat.get(m.pk)
        if not c:
            continue
        a = {str(k): str(v) for k, v in alias.items()}
        c["liens_boites"] = {mo: sorted({a.get(b, b) for b in ids}) for mo, ids in c.get("liens_boites", {}).items()}
        vus = {}
        for e in c.get("embrayages", []):
            e["boites"] = sorted({a.get(b, b) for b in e["boites"]})
            cle = " ".join(e["libelle"].split()).casefold()
            if cle in vus:
                # Doublon d'embrayage : boîtes et moteurs fusionnés sur la fiche gardée
                g = vus[cle]
                g["boites"] = sorted(set(g["boites"]) | set(e["boites"]))
                g["moteurs"] = sorted(set(g["moteurs"]) | set(e["moteurs"]))
                g["variante"] = g["variante"] or e["variante"]
            else:
                vus[cle] = e
        c["embrayages"] = list(vus.values())
    resultat = []
    for m in modeles:
        moteurs = list(m.moteurs.all())
        intervalles = Counter(intervalle_entretien_valide(x.intervalle_km_entretien)
                              for x in moteurs if x.intervalle_km_entretien)
        resultat.append({
            "id": str(m.pk),
            "modele": (m.nom_modele or "").strip(),
            "generation": (m.generation or "").strip(),
            "phase": (m.phase or "").strip(),
            "variante": (m.nom_variante or "").strip(),
            "annee_debut": m.annee_debut, "annee_fin": m.annee_fin,
            "mois_debut": m.mois_debut, "mois_fin": m.mois_fin,
            "portes": m.get_nombre_portes_display() if m.nombre_portes else "",
            "places": m.nbre_places,
            "reservoir": float(m.taille_reservoir) if m.taille_reservoir else None,
            "batterie": m.capacite_batterie,
            "moteurs": [" ".join(str(x) for x in (mo.code_moteur, f"{mo.puissance_ch} ch" if mo.puissance_ch else "")
                                 if x).strip() for mo in moteurs][:4],
            "intervalle_entretien": intervalles.most_common(1)[0][0] if intervalles else None,
            # Boîtes compatibles (manuelle d'abord) : choix si plusieurs, liaison d'office si une seule
            "boites": boites_json(boites[m.pk]),
            **compat.get(m.pk, {}),
        })
    return JsonResponse({"modeles": resultat})




@login_required
def supprimer_exemplaire_all(request, exemplaire_id):

    # ==========================================================
    # RÉCUPÉRATION DU VÉHICULE
    # ==========================================================
    exemplaire = get_object_or_404(
        VoitureExemplaire.objects.select_related(
            "voiture_modele",
            "voiture_marque",
            "societe",
        ),
        id=exemplaire_id,
    )

    modele = exemplaire.voiture_modele
    marque = exemplaire.voiture_marque

    # ==========================================================
    # SÉCURITÉ TENANT
    # ==========================================================
    if exemplaire.societe != request.user.societe:
        messages.error(
            request,
            _("Accès refusé")
        )
        return redirect(
            "utilisateurs:dashboard"
        )

    # ==========================================================
    # AUTORISATIONS
    # ==========================================================
    roles_autorises = [
        "direction",
        "chef_atelier",
    ]

    if (
        request.user.role not in roles_autorises
        and not request.user.is_superuser
    ):
        messages.error(
            request,
            _("Accès refusé")
        )
        return redirect(
            "utilisateurs:dashboard"
        )

    # ==========================================================
    # SUPPRESSION
    # ==========================================================
    if request.method == "POST":

        try:
            exemplaire.delete()

            messages.success(
                request,
                _("Véhicule '%(vehicule)s' supprimé avec succès.") % {
                    "vehicule": (
                        f"{marque} "
                        f"{exemplaire.immatriculation}"
                    )
                }
            )

        except ProtectedError:
            messages.error(
                request,
                _(
                    "Impossible de supprimer ce véhicule car "
                    "des données lui sont encore associées."
                )
            )
            # Suppression refusée : retour à la fiche du véhicule
            return redirect("voiture_exemplaire:voiture_exemplaire_detail", exemplaire_id=exemplaire_id)
        # Véhicule supprimé : retour à la liste de tous les véhicules
        return redirect(f"{reverse('voiture_exemplaire:liste_exemplaires_all')}?deleted=1")

    # ==========================================================
    # PAGE DE CONFIRMATION
    # ==========================================================
    return render(
        request,
        "voiture_exemplaire/supprimer_exemplaire_all.html",
        {
            "exemplaire": exemplaire,
            "modele": modele,
            "marque": marque,
        }
    )


# =====================================================================
# DONNÉES FINANCIÈRES — CRUD (onglet Direction)
# =====================================================================

FINANCE_ROLES = ["direction"]


def _finance_autorise(user):
    return user.is_superuser or getattr(user, "role", None) in FINANCE_ROLES


def _finance_manquants(exemplaire):
    """Liste des champs financiers encore vides."""
    return [f for f in FINANCE_FIELDS if getattr(exemplaire, f) is None]


def _finance_queryset(request):
    return (
        VoitureExemplaire.objects
        .select_related("voiture_marque", "voiture_modele", "client")
        .filter(societe=request.user.societe)
    )


def _police_active(exemplaire):
    """Police d'assurance active liée au véhicule (si l'app est utilisée)."""
    polices = getattr(exemplaire, "polices_assurance", None)
    if polices is None:
        return None
    return polices.filter(actif=True).order_by("-date_debut").first()


@never_cache
@login_required
def finances_liste(request):
    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    filtre = request.GET.get("filtre", "tous")
    q = (request.GET.get("q") or "").strip()

    exemplaires = _finance_queryset(request).order_by(
        "voiture_marque__nom_marque", "voiture_modele__nom_modele", "immatriculation"
    )

    if q:
        from django.db.models import Q
        exemplaires = exemplaires.filter(
            Q(immatriculation__icontains=q)
            | Q(numero_vin__icontains=q)
            | Q(voiture_marque__nom_marque__icontains=q)
            | Q(voiture_modele__nom_modele__icontains=q)
        )

    lignes = []
    nb_complets = 0
    for ex in exemplaires:
        manquants = _finance_manquants(ex)
        complet = not manquants
        nb_complets += complet
        if filtre == "incomplets" and complet:
            continue
        if filtre == "complets" and not complet:
            continue
        ex.nb_manquants = len(manquants)
        ex.cout_fixe_annuel = (ex.assurance or 0) + (ex.taxe_roulage or 0)
        lignes.append(ex)

    total = exemplaires.count()

    return render(request, "voiture_exemplaire/finances/liste.html", {
        "exemplaires": lignes,
        "filtre": filtre,
        "q": q,
        "total": total,
        "nb_complets": nb_complets,
        "nb_incomplets": total - nb_complets,
        "nb_champs": len(FINANCE_FIELDS),
    })


@never_cache
@login_required
def finances_detail(request, exemplaire_id):
    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    exemplaire = get_object_or_404(_finance_queryset(request), id=exemplaire_id)
    manquants = _finance_manquants(exemplaire)

    labels = VoitureExemplaireFinanceForm().fields
    champs = [{"nom": "type_utilisation", "label": labels["type_utilisation"].label,
               "valeur": exemplaire.get_type_utilisation_display()}]
    for f in FINANCE_FIELDS:
        valeur = getattr(exemplaire, f)
        if f == "etat_achat" and valeur is not None:
            valeur = exemplaire.get_etat_achat_display()
        elif f == "kilometrage_achat" and valeur is not None:
            valeur = f"{valeur} km"
        elif f == "date_achat" and valeur is not None:
            valeur = valeur.strftime("%d/%m/%Y")
        champs.append({"nom": f, "label": labels[f].label, "valeur": valeur})
    if exemplaire.frais_achat is not None:
        champs.append({"nom": "frais_achat", "label": labels["frais_achat"].label, "valeur": exemplaire.frais_achat})
    champs.append({"nom": "valeur_revente", "label": labels["valeur_revente"].label, "valeur": exemplaire.valeur_revente or 0})
    if exemplaire.kilometrage_creation is not None:
        champs.append({"nom": "kilometrage_creation", "label": labels["kilometrage_creation"].label,
                       "valeur": f"{exemplaire.kilometrage_creation} km"})
    if exemplaire.consommation_estimee is not None:
        champs.append({"nom": "consommation_estimee", "label": labels["consommation_estimee"].label,
                       "valeur": f"{exemplaire.consommation_estimee} L/100 km"})
    if exemplaire.prix_carburant_estime is not None:
        champs.append({"nom": "prix_carburant_estime", "label": labels["prix_carburant_estime"].label,
                       "valeur": f"{exemplaire.prix_carburant_estime} €/L"})

    # Entretien interne : repris du calcul de rentabilité (évite un second calcul des factures)
    from .forms import CoutAnnuelVehiculeForm
    from .rentabilite import rentabilite
    from django.utils import timezone as _tz

    rent = rentabilite(exemplaire)
    # Seuil de rentabilité (VTC / taxi, location) : hypothèses modifiables par l'URL
    from .rentabilite import seuil as seuil_rentabilite

    def _param(nom, mini, maxi):
        try:
            v = float((request.GET.get(nom) or "").replace(",", "."))
        except ValueError:
            return None
        return v if mini <= v <= maxi else None

    seuil = seuil_rentabilite(exemplaire, rent, _param("jours_semaine", 1, 7), _param("semaines_an", 1, 52),
                              _param("km_jour", 1, 2000))
    # Camemberts 3D (mêmes chiffres que le calcul de rentabilité ci-dessus)
    from .rapport import graphiques_vehicule
    graphiques_json = graphiques_vehicule(exemplaire, rent)
    # Maintenances : 10 par page, les plus récentes d'abord
    from django.core.paginator import Paginator
    page_mt = Paginator(rent["maintenances"]["lignes"], 10).get_page(request.GET.get("page_mt"))

    # Revente du véhicule (module voiture_vente) : vente en cours ou émise
    vente_active = exemplaire.ventes.exclude(statut="ANNULEE").first()
    # Amortissement du véhicule (graphique)
    from .amortissement import amortissement_vehicule
    amortissement = amortissement_vehicule(exemplaire)

    return render(request, "voiture_exemplaire/finances/detail.html", {
        "seuil": seuil,
        "vente_active": vente_active,
        "amortissement": amortissement,
        "amortissement_graphique": amortissement.get("graphique"),
        "rent": rent,
        "graphiques_json": graphiques_json,
        "page_mt": page_mt,
        "form_cout": CoutAnnuelVehiculeForm(initial={"annee": _tz.localdate().year}),
        "entretiens": rent["maintenances"]["internes"],
        "total_entretien": rent["maintenances"]["total_factures_internes"],
        "exemplaire": exemplaire,
        "champs": champs,
        "manquants": manquants,
        "police": _police_active(exemplaire),
        "cout_fixe_annuel": (exemplaire.assurance or 0) + (exemplaire.taxe_roulage or 0),
        "cout_acquisition": (exemplaire.prix_achat or 0) + (exemplaire.taxe_mise_en_circulation or 0)
                            + (exemplaire.frais_achat or 0),
    })


@login_required
def finances_modifier(request, exemplaire_id):
    """Création (compléter les champs vides) et modification des données financières."""
    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    exemplaire = get_object_or_404(_finance_queryset(request), id=exemplaire_id)
    police = _police_active(exemplaire)

    if request.method == "POST":
        form = VoitureExemplaireFinanceForm(request.POST, instance=exemplaire)
        if form.is_valid():
            from django.utils import timezone
            # update() : n'écrit que les champs financiers, sans relancer
            # le décodage VIN ni le recalcul des kilométrages de save().
            VoitureExemplaire.objects.filter(pk=exemplaire.pk).update(
                updated_at=timezone.now(),
                **{f: form.cleaned_data.get(f) for f in FINANCE_FIELDS + FINANCE_FIELDS_OPTIONNELS},
                **{f: form.cleaned_data.get(f) or getattr(exemplaire, f) for f in FINANCE_FIELDS_USAGE},
            )
            # L'usage détermine la TVA déductible et la comptabilisation : financement / immobilisation recalculés
            from .models import FinancementVehicule
            fv = FinancementVehicule.objects.filter(exemplaire_id=exemplaire.pk).select_related("exemplaire").first()
            if fv:
                fv.exemplaire.refresh_from_db()
                fv.save()
            messages.success(
                request,
                _("Données financières de '%(vehicule)s' enregistrées.") % {
                    "vehicule": f"{exemplaire.voiture_marque} {exemplaire.immatriculation}"
                },
            )
            return redirect("voiture_exemplaire:finances_detail", exemplaire_id=exemplaire.id)
    else:
        initial = {}
        # Pré-remplissage de l'assurance depuis la police active si vide
        if exemplaire.assurance is None and police and police.prime_annuelle is not None:
            initial["assurance"] = police.prime_annuelle
        form = VoitureExemplaireFinanceForm(instance=exemplaire, initial=initial)

    return render(request, "voiture_exemplaire/finances/form.html", {
        "form": form,
        "exemplaire": exemplaire,
        "police": police,
        "manquants": _finance_manquants(exemplaire),
        "estimation_revente": exemplaire.estimation_revente(),
    })


@login_required
def finances_supprimer(request, exemplaire_id):
    """Efface les données financières (le véhicule lui-même est conservé)."""
    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    exemplaire = get_object_or_404(_finance_queryset(request), id=exemplaire_id)

    if request.method == "POST":
        from django.utils import timezone
        VoitureExemplaire.objects.filter(pk=exemplaire.pk).update(
            updated_at=timezone.now(),
            **{f: None for f in FINANCE_FIELDS + FINANCE_FIELDS_OPTIONNELS},
        )
        messages.success(
            request,
            _("Données financières de '%(vehicule)s' supprimées.") % {
                "vehicule": f"{exemplaire.voiture_marque} {exemplaire.immatriculation}"
            },
        )
        return redirect("voiture_exemplaire:finances_liste")

    return render(request, "voiture_exemplaire/finances/supprimer.html", {
        "exemplaire": exemplaire,
    })



@login_required
def finances_cout_annuel(request, exemplaire_id):
    """Ajout / modification / suppression d'un coût annuel (assurance, taxe, vignette…)."""
    from .forms import CoutAnnuelVehiculeForm
    from .models import CoutAnnuelVehicule

    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    exemplaire = get_object_or_404(_finance_queryset(request), id=exemplaire_id)
    retour = redirect(f"{reverse('voiture_exemplaire:finances_detail', kwargs={'exemplaire_id': exemplaire.id})}#couts-annuels")
    if request.method != "POST":
        return retour

    action = request.POST.get("action", "ajouter")
    objet = None
    if request.POST.get("cout_id"):
        objet = get_object_or_404(CoutAnnuelVehicule, pk=request.POST.get("cout_id"), exemplaire=exemplaire)

    if action == "supprimer" and objet:
        objet.delete()
        messages.success(request, _("Coût annuel supprimé."))
        return retour

    form = CoutAnnuelVehiculeForm(request.POST, instance=objet)
    if form.is_valid():
        cout = form.save(commit=False)
        cout.exemplaire = exemplaire
        cout.save()
        messages.success(request, _("Coût annuel enregistré."))
    else:
        for champ, erreurs in form.errors.items():
            for e in erreurs:
                messages.error(request, f"{form.fields[champ].label if champ in form.fields else ''} : {e}")
    return retour



# ------------------------------------------------------------
# Composants liés (moteur, boîte, embrayage) : supprimer le lien avec le véhicule
# Le composant n'est pas supprimé du catalogue : il peut être relié à nouveau.
# ------------------------------------------------------------
COMPOSANTS_LIES = {
    "moteur": {
        "modele": MoteurVoiture, "relation": "moteurs", "icone": "icons/engine.png",
        "detail": ("voiture_moteur:moteur_detail", "moteur_id"),
        "modifier": ("voiture_moteur:modifier_moteur", "moteur_id"),
        "lier": "voiture_exemplaire:lier_moteur_exemplaire",
    },
    "boite": {
        "modele": VoitureBoite, "relation": "boites", "icone": "icons/boite-de-vitesse.png",
        "detail": ("voiture_boite:boite_detail", "boite_id"),
        "modifier": ("voiture_boite:modifier_boite", "boite_id"),
        "lier": "voiture_exemplaire:lier_boite_exemplaire",
    },
    "embrayage": {
        "modele": VoitureEmbrayage, "relation": "embrayages", "icone": "icons/disque-dembrayage.png",
        "detail": ("voiture_embrayage:embrayage_detail", "embrayage_id"),
        "modifier": ("voiture_embrayage:modifier_embrayage", "embrayage_id"),
        "lier": "voiture_exemplaire:lier_embrayage_exemplaire",
    },
    "frein_av": {
        "modele": VoitureFreinsAV, "relation": "freins_av", "icone": "icons/disque-de-frein.png",
        "detail": ("voiture_freins_av:freins_av_detail", "frein_av_id"),
        "modifier": ("voiture_freins_av:modifier_freins_av", "frein_av_id"),
        "lier": "voiture_exemplaire:lier_frein",
    },
    "frein_ar": {
        "modele": VoitureFreinsAR, "relation": "freins_ar", "icone": "icons/disque-de-frein.png",
        "detail": ("voiture_freins_ar:freins_ar_detail", "frein_ar_id"),
        "modifier": ("voiture_freins_ar:modifier_freins_ar", "frein_ar_id"),
        "lier": "voiture_exemplaire:lier_frein_ar",
    },
    "tambour": {
        "modele": None, "relation": "freins_tambours", "icone": "icons/tambour-de-frein.png",
        "detail": ("voiture_freins_tambours:tambour_detail", "tambour_id"),
        "modifier": ("voiture_freins_tambours:modifier_tambour", "tambour_id"),
        "lier": "voiture_exemplaire:lier_frein",  # arrière : lier_frein_ar (voir delier_composant)
    },
}


def _libelle_composant(type_composant, obj):
    if type_composant == "moteur":
        return " ".join(str(x) for x in (obj.motoriste, f"{obj.cylindree_l} L" if obj.cylindree_l else "",
                                         obj.code_moteur or "", f"{obj.puissance_ch} ch" if obj.puissance_ch else "") if x)
    if type_composant == "boite":
        return " ".join(str(x) for x in (obj.fabricant, obj.get_type_de_boite_display(), obj.nom_du_type or "") if x)
    if type_composant in ("frein_av", "frein_ar", "tambour"):
        return obj.libelle
    return " ".join(str(x) for x in (obj.get_fabricant_display() if obj.fabricant else "", obj.nom_du_type or "",
                                     obj.get_type_embrayage_display() if obj.type_embrayage else "",
                                     obj.diametre_affichage) if x)


@login_required
def delier_composant(request, exemplaire_id, type_composant, composant_id):
    from utilisateurs.models import UserLog

    conf = COMPOSANTS_LIES.get(type_composant)
    if conf is None:
        messages.error(request, _("Composant inconnu."))
        return redirect("voiture_exemplaire:voiture_exemplaire_detail", exemplaire_id=exemplaire_id)

    exemplaire = get_object_or_404(VoitureExemplaire, id=exemplaire_id)
    societe = getattr(request.user, "societe", None)
    if not request.user.is_superuser and societe is not None and exemplaire.societe_id != societe.pk:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    composant = get_object_or_404(getattr(exemplaire, conf["relation"]), pk=composant_id)
    libelle = _libelle_composant(type_composant, composant)
    retour = request.GET.get("retour") or request.POST.get("retour") or ""

    if request.method == "POST":
        composant.voitures_exemplaires.remove(exemplaire)
        UserLog.objects.create(
            utilisateur=request.user,
            action=f"{_('Lien supprimé')} : {libelle} – {exemplaire.immatriculation or exemplaire.pk}",
        )
        messages.success(request, _("Le lien avec « %(composant)s » a été supprimé du véhicule %(immatriculation)s. "
                                    "Le composant reste dans le catalogue.")
                         % {"composant": libelle, "immatriculation": exemplaire.immatriculation or ""})
        if retour == "lier":
            lier = conf["lier"]
            if type_composant == "tambour" and composant.essieu == "AR":
                lier = "voiture_exemplaire:lier_frein_ar"
            return redirect(lier, exemplaire_id=exemplaire.id)
        return redirect("voiture_exemplaire:voiture_exemplaire_detail", exemplaire_id=exemplaire.id)

    return render(request, "voiture_exemplaire/delier_composant.html", {
        "exemplaire": exemplaire,
        "composant": composant,
        "type_composant": type_composant,
        "libelle": libelle,
        "icone": conf["icone"],
        "url_detail": reverse(conf["detail"][0], kwargs={conf["detail"][1]: composant.pk}),
        "retour": retour,
    })


def _options_form_financement(exemplaire):
    from .financement import duree_amortissement_auto, tva_deductible_auto
    from core.pays import pays_societe
    pays = pays_societe(exemplaire.societe)
    return {"tva_auto": tva_deductible_auto(exemplaire, pays), "duree_auto": duree_amortissement_auto(pays)}


@login_required
def finances_financement(request, exemplaire_id):
    """Financement du véhicule (achat, crédit, leasing financier, renting) : création, modification, suppression."""
    from .forms import FinancementVehiculeForm
    from .models import FinancementVehicule

    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    exemplaire = get_object_or_404(_finance_queryset(request), id=exemplaire_id)
    financement = FinancementVehicule.objects.filter(exemplaire=exemplaire).first()
    retour = f"{reverse('voiture_exemplaire:finances_detail', kwargs={'exemplaire_id': exemplaire.id})}#financement"

    if request.method == "POST" and request.POST.get("action") == "supprimer" and financement:
        financement.delete()
        messages.success(request, _("Financement supprimé (et immobilisation liée)."))
        return redirect(retour)

    if request.method == "POST":
        form = FinancementVehiculeForm(request.POST, instance=financement, societe=request.user.societe,
                                       **_options_form_financement(exemplaire))
        if form.is_valid():
            f = form.save(commit=False)
            f.exemplaire = exemplaire
            f.save()
            messages.success(request, _("Financement du véhicule enregistré."))
            return redirect(retour)
    else:
        initial = {}
        if financement is None:
            initial = {"date_debut": exemplaire.date_achat or timezone.localdate(),
                       "valeur_htva": exemplaire.prix_achat}
        form = FinancementVehiculeForm(instance=financement, initial=initial, societe=request.user.societe,
                                       **_options_form_financement(exemplaire))

    from .financement import comptabilise, libelle_usage, tva_deductible_auto, usage
    from core.pays import pays_societe
    pays = pays_societe(exemplaire.societe)
    return render(request, "voiture_exemplaire/finances/financement_form.html", {
        "form": form, "exemplaire": exemplaire, "financement": financement,
        "usage": libelle_usage(usage(exemplaire)), "comptabilise": comptabilise(exemplaire),
        "tva_auto": tva_deductible_auto(exemplaire, pays), "pays": pays,
        "textes_js": {
            "desc": {
                "achat": _("Payé comptant : immobilisation et amortissement."),
                "credit": _("Prêt bancaire : le véhicule vous appartient, mensualités capital + intérêts."),
                "leasing": _("Location-financement : loyers puis option d'achat en fin de contrat."),
                "renting": _("Location longue durée : loyers en charge, pas de propriété."),
            },
            "labels": {
                "achat": {"valeur_htva": _("Prix d'achat HTVA"), "date_debut": _("Date d'achat"), "contrat": _("N° de facture")},
                "credit": {"valeur_htva": _("Prix d'achat HTVA"), "date_debut": _("Date d'achat"), "mensualite_htva": _("Mensualité (TVAC)"),
                           "apport": _("Apport payé comptant (TVAC)"), "organisme": _("Banque")},
                "leasing": {"valeur_htva": _("Valeur financée HTVA"), "date_debut": _("Début du contrat"), "mensualite_htva": _("Loyer mensuel HTVA"),
                            "apport": _("Premier loyer majoré HTVA"), "organisme": _("Société de leasing")},
                "renting": {"date_debut": _("Début du contrat"), "mensualite_htva": _("Loyer mensuel HTVA"),
                            "apport": _("Premier loyer majoré HTVA"), "organisme": _("Société de renting")},
            },
            "aides": {
                "credit": {"mensualite_htva": _("Laisser vide pour la calculer à partir du taux et de la durée.")},
                "leasing": {"mensualite_htva": _("Laisser vide pour le calculer à partir du taux, de la durée et de l'option d'achat.")},
                "renting": {"mensualite_htva": _("Loyer hors TVA indiqué au contrat (entretien, assurance… compris le cas échéant).")},
            },
            "calculee": _("Mensualité calculée (annuité constante)."),
            "mens_credit": _("Mensualité"),
            "mens_loyer": _("Loyer mensuel"),
            "htva": _("HTVA"),
            "tva_loyer": _("TVA par loyer : %s"),
        },
    })


# ======================================================================
# RAPPORT DES VOITURES (Direction) : statistiques et camemberts 3D
# ======================================================================
@never_cache
@login_required
def rapport_voitures(request):
    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    from .models import TypeUtilisation
    from societe.modules import ModulesActifs
    from .rapport import (_annees_factures, _annees_locations, rapport_bilan, rapport_clients,
                          rapport_locations, rapport_societe)

    societe = request.user.societe
    onglets = ["societe", "bilan", "clients"] + (["locations"] if "location" in ModulesActifs(societe) else [])
    onglet = request.GET.get("onglet") if request.GET.get("onglet") in onglets else "societe"
    contexte = {"onglet": onglet, "onglets": onglets}

    def annee_demandee():
        try:
            return int(request.GET.get("annee")) if request.GET.get("annee") else None
        except ValueError:
            return None

    flotte = (_finance_queryset(request).filter(type_utilisation=TypeUtilisation.SOCIETE)
              .order_by("voiture_marque__nom_marque", "voiture_modele__nom_modele", "immatriculation"))
    if onglet == "societe":
        contexte["rapport"] = rapport_societe(flotte)
    elif onglet == "bilan":
        contexte["rapport"] = rapport_bilan(flotte, request.GET.get("vehicule") or None)
    elif onglet == "clients":
        annee = annee_demandee()
        contexte.update({"annees": _annees_factures(societe), "annee": annee,
                         "rapport": rapport_clients(societe, annee)})
    else:
        annee = annee_demandee()
        contexte.update({"annees": _annees_locations(societe), "annee": annee,
                         "rapport": rapport_locations(societe, annee)})

    contexte["graphiques_json"] = list(contexte["rapport"]["graphiques"].values())
    return render(request, "voiture_exemplaire/rapport/rapport.html", contexte)


# ------------------------------------------------------------------
# Coût au kilomètre par poste (camembert)
# ------------------------------------------------------------------
@never_cache
@login_required
def cout_km_vehicule_view(request, exemplaire_id):
    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    from .cout_km import cout_km_vehicule
    exemplaire = get_object_or_404(_finance_queryset(request), id=exemplaire_id)
    avec_achat = request.GET.get("achat", "1") != "0"
    return render(request, "voiture_exemplaire/finances/cout_km.html", {
        "exemplaire": exemplaire, "avec_achat": avec_achat,
        "cout": cout_km_vehicule(exemplaire, avec_achat),
    })


@never_cache
@login_required
def cout_km_flotte_view(request):
    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    from .cout_km import POSTES
    from .models import TypeUtilisation
    ctx = _contexte_cout_km_flotte(request)
    ctx.update({"usages": TypeUtilisation.choices, "postes": [(k, v[0]) for k, v in POSTES.items()]})
    return render(request, "voiture_exemplaire/finances/cout_km_flotte.html", ctx)


def _contexte_cout_km_flotte(request):
    from django.db.models import Q
    from .cout_km import cout_km_flotte
    from .models import TypeUtilisation
    avec_achat = request.GET.get("achat", "1") != "0"
    q = (request.GET.get("q") or "").strip()
    usage = request.GET.get("usage") or ""
    exemplaires = _finance_queryset(request).order_by("voiture_marque__nom_marque", "immatriculation")
    if q:
        exemplaires = exemplaires.filter(
            Q(immatriculation__icontains=q) | Q(voiture_marque__nom_marque__icontains=q)
            | Q(voiture_modele__nom_modele__icontains=q))
    if usage:
        exemplaires = exemplaires.filter(type_utilisation=usage)
    return {"avec_achat": avec_achat, "q": q, "usage": usage,
            "usage_libelle": dict(TypeUtilisation.choices).get(usage, ""),
            "cout": cout_km_flotte(exemplaires, avec_achat)}


def _pdf_cout_km(request, ctx, nom_fichier):
    """PDF du coût au km (flotte ou véhicule) : camemberts en SVG (pas de JavaScript dans WeasyPrint)."""
    from datetime import datetime
    from django.http import HttpResponse
    from django.template.loader import render_to_string
    from weasyprint import HTML
    from core.camembert_svg import camembert_svg

    cout = ctx["cout"]
    ctx.update({
        "societe": request.user.societe, "date_export": datetime.now(),
        "svg_couts": camembert_svg([{"label": c["libelle"], "valeur": c["montant"], "couleur": c["couleur"]}
                                    for c in cout["camembert"]]),
        "svg_global": camembert_svg([{"label": (str(_("Recette")) + " : " if c["sens"] == "recette" else "") + c["libelle"],
                                      "valeur": c["montant"], "couleur": c["couleur"]}
                                     for c in cout.get("camembert_global", [])]),
    })
    html = render_to_string("voiture_exemplaire/finances/cout_km_pdf.html", ctx, request=request)
    pdf = HTML(string=html, base_url=request.build_absolute_uri()).write_pdf()
    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = f'inline; filename="{nom_fichier}.pdf"'
    return response


@never_cache
@login_required
def cout_km_flotte_pdf(request):
    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    ctx = _contexte_cout_km_flotte(request)
    ctx["flotte"] = True
    return _pdf_cout_km(request, ctx, f"cout_km_flotte_{timezone.localdate():%Y%m%d}")


@never_cache
@login_required
def cout_km_vehicule_pdf(request, exemplaire_id):
    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    from .cout_km import cout_km_vehicule
    exemplaire = get_object_or_404(_finance_queryset(request), id=exemplaire_id)
    avec_achat = request.GET.get("achat", "1") != "0"
    ctx = {"exemplaire": exemplaire, "avec_achat": avec_achat, "cout": cout_km_vehicule(exemplaire, avec_achat)}
    nom = "".join(c for c in (exemplaire.immatriculation or "vehicule") if c.isalnum() or c in "-_")
    return _pdf_cout_km(request, ctx, f"cout_km_{nom}_{timezone.localdate():%Y%m%d}")


# ------------------------------------------------------------------
# Rappels d'entretien et prévision des frais (petit / gros entretien, freins avant / arrière)
# ------------------------------------------------------------------
HORIZONS_PREVISION = (12, 24, 36, 60)


def _km_depasse(prochaine):
    """Kilomètres de dépassement (positifs) pour l'affichage."""
    kr = prochaine.get("km_restants")
    prochaine["km_depasse"] = -kr if kr is not None and kr < 0 else None
    return prochaine


@never_cache
@login_required
def prevision_entretien_view(request, exemplaire_id):
    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    from datetime import date as _date
    from .prevision_entretien import courroie as _courroie, prevision
    exemplaire = get_object_or_404(_finance_queryset(request), id=exemplaire_id)
    if request.method == "POST":
        def entier(nom, mini):
            v = (request.POST.get(nom) or "").strip()
            return int(v) if v.isdigit() and int(v) >= mini else None
        exemplaire.intervalle_gros_entretien = entier("intervalle_gros_entretien", 1000)
        exemplaire.intervalle_freins_avant = entier("intervalle_freins_avant", 5000) or 60000
        exemplaire.intervalle_freins_arriere = entier("intervalle_freins_arriere", 5000) or 80000
        exemplaire.save(update_fields=["intervalle_gros_entretien", "intervalle_freins_avant",
                                       "intervalle_freins_arriere"])
        messages.success(request, _("Intervalles enregistrés."))
        return redirect("voiture_exemplaire:prevision_entretien", exemplaire.id)
    horizon = request.GET.get("horizon", "")
    horizon = int(horizon) if horizon.isdigit() and int(horizon) in HORIZONS_PREVISION else 36
    simuler_km = request.GET.get("simuler_km", "").strip()
    simuler_km = int(simuler_km) if simuler_km.isdigit() else None
    try:
        simuler_date = _date.fromisoformat(request.GET["simuler_date"]) if request.GET.get("simuler_date") else None
    except ValueError:
        simuler_date = None
    plan = prevision(exemplaire, horizon, simuler_km, simuler_date)
    for p in plan["postes"]:
        _km_depasse(p["prochaine"])
    return render(request, "voiture_exemplaire/finances/prevision_entretien.html", {
        "exemplaire": exemplaire, "plan": plan, "horizon": horizon, "horizons": HORIZONS_PREVISION,
        "simuler_km": simuler_km, "simuler_date": simuler_date,
        "intervalle_gros_defaut": exemplaire.intervalle_entretien * 2,
        "courroie": (lambda c: {"km": c[0], "ans": (c[1] // 12) if c[1] else None} if c else None)(_courroie(exemplaire)),
        "annees": [{"annee": a["annee"], "total": float(a["total"])} for a in plan["prevision"]["par_annee"]],
    })


@never_cache
@login_required
def rappels_entretien_flotte_view(request):
    if not _finance_autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    from django.db.models import Q
    from .prevision_entretien import rappels_flotte
    q = (request.GET.get("q") or "").strip()
    statut = request.GET.get("statut") or ""
    horizon = request.GET.get("horizon", "")
    horizon = int(horizon) if horizon.isdigit() and int(horizon) in HORIZONS_PREVISION else 12
    exemplaires = _finance_queryset(request).order_by("voiture_marque__nom_marque", "immatriculation")
    if q:
        exemplaires = exemplaires.filter(
            Q(immatriculation__icontains=q) | Q(voiture_marque__nom_marque__icontains=q)
            | Q(voiture_modele__nom_modele__icontains=q))
    rappels = rappels_flotte(exemplaires, horizon)
    lignes = rappels["lignes"]
    for l in lignes:
        _km_depasse(l["prochaine"])
    if statut:
        lignes = [l for l in lignes if l["prochaine"]["statut"] == statut]
    return render(request, "voiture_exemplaire/finances/rappels_entretien_flotte.html", {
        "rappels": rappels, "lignes": lignes, "q": q, "statut": statut, "horizons": HORIZONS_PREVISION,
    })



@login_required
def catalogue_composants(request, exemplaire_id, type_composant):
    """Recherche en cascade dans le catalogue (JSON) pour les formulaires de liaison."""
    from .catalogue import configuration, queryset_base, cascade
    exemplaire = _exemplaire_autorise(request, exemplaire_id)
    cfg = configuration(type_composant)
    if exemplaire is None or cfg is None:
        return JsonResponse({"error": _("Accès refusé")}, status=403 if exemplaire is None else 404)
    valeurs = []
    for i in range(len(cfg["niveaux"])):
        v = request.GET.get(f"n{i}")
        if v is None or v == "":
            break
        valeurs.append(v)
    tout = request.GET.get("tout") == "1"
    qs = queryset_base(request, exemplaire, type_composant, cfg, tout=tout)
    res = cascade(qs, cfg, valeurs)
    res["filtre"] = [] if tout else _libelle_filtre(exemplaire, type_composant, cfg)
    return JsonResponse(res)


def _libelle_filtre(exemplaire, type_composant, cfg):
    """Critères appliqués à la recherche (constructeur, modèle, moteur, boîte) pour l'afficher."""
    from .catalogue import filtre_vehicule
    if type_composant.startswith("pneus_"):
        return []
    deja = getattr(exemplaire, cfg["relation"]).values_list("pk", flat=True)
    return filtre_vehicule(exemplaire, type_composant, cfg["modele"].objects.exclude(pk__in=list(deja)))[1]
