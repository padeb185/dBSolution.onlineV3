
from django.contrib import messages
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.cache import never_cache
from django_tenants.utils import tenant_context, schema_context
from maintenance.autres_interventions.boite_de_vitesse.remplacement_boite.models import RemplacementBoite
from maintenance.autres_interventions.bte_vitesse_auto.remplacement_bte_auto.models import RemplacementBteAuto
from maintenance.autres_interventions.courroie_accessoires.models import CourroieAccessoires
from maintenance.autres_interventions.moteur import rodage
from maintenance.autres_interventions.moteur.allumage.models import Allumage
from maintenance.eclairage.models import Eclairage
from maintenance.essuyage.models import Essuyage
from voiture.voiture_exemplaire.models import VoitureExemplaire
from voiture.voiture_modele.models import VoitureModele
from maintenance.models import Maintenance
from django.utils import timezone
from maintenance.types_maintenances import TYPES_MAINTENANCE
from utilisateurs.models import Mecanicien
from maintenance.jeux_pieces.models import ControleJeuxPieces
from maintenance.esthetique.nettoyage_exterieur.models import NettoyageExterieur
from maintenance.esthetique.views import totaux_esthetique
from maintenance.systeme_freinage.views import totaux_freinage
from maintenance.nettoyage_interieur.models import NettoyageInterieur
from maintenance.freins.models import ControleFreins
from maintenance.niveaux.models import Niveau
from maintenance.entretien.models import Entretien
from maintenance.silent_blocs.models import SilentBloc
from maintenance.pneus.models import ControlePneus
from maintenance.autres_interventions.models import AutresInterventions
from maintenance.carrosserie_interne.models import CarrosserieInterne
from maintenance.checkup_track.models import CheckupTrack
from maintenance.autres_interventions.boite_de_vitesse.models import ControleBoite
from maintenance.autres_interventions.bte_vitesse_auto.models import ControleBteVitesseAuto
from maintenance.autres_interventions.geometrie.models import GeometrieVoiture
from maintenance.autres_interventions.moteur.admission.models import Admission
from maintenance.autres_interventions.moteur.alternateur.models import Alternateur
from maintenance.autres_interventions.abs.models import Abs
from maintenance.autres_interventions.moteur.courroie.models import CourroieDistribution
from maintenance.autres_interventions.moteur.chaine_distribution.models import ChaineDistribution
from maintenance.autres_interventions.moteur.culasse.models import Culasse
from maintenance.autres_interventions.moteur.bas_moteur.models import BasMoteur
from maintenance.autres_interventions.moteur.metrologie_moteur.models import MetrologieMoteur
from maintenance.autres_interventions.moteur.casse_moteur.models import CasseMoteur
from maintenance.autres_interventions.moteur.usinage_moteur.models import UsinageMoteur
from maintenance.autres_interventions.boite_de_vitesse.casse_boite.models import CasseBoite
from maintenance.autres_interventions.moteur.bougies.composants import total_bougies
from maintenance.autres_interventions.moteur.electronique_moteur.models import ElectroniqueMoteur
from maintenance.autres_interventions.moteur.lubrification.models import Lubrification
from maintenance.autres_interventions.batterie.models import Batterie
from maintenance.autres_interventions.moteur.remplacement_moteur.models import RemplacementMoteur
from maintenance.autres_interventions.moteur.turbo.models import Turbo
from maintenance.autres_interventions.moteur.montage_turbo.models import MontageTurbo
from maintenance.check_up.models import Checkup
from maintenance.autres_interventions.echappement.models import Echappement
from maintenance.autres_interventions.echappement.composants import total_composants_echappement
from maintenance.autres_interventions.esp.models import Esp
from maintenance.autres_interventions.aide_stationnement.models import AideStationnement
from maintenance.autres_interventions.ventilation.models import Ventilation
from maintenance.autres_interventions.securite.models import Securite
from maintenance.autres_interventions.fusibles.models import Fusibles
from maintenance.autres_interventions.boitier_electronique.models import BoitierElectronique
from maintenance.autres_interventions.demarreur.models import Demarreur
from maintenance.autres_interventions.suspension.composants import total_suspension
from maintenance.autres_interventions.preparation_course.composants import total_preparation_course


@login_required
def liste_maintenance_all(request):
    tenant = request.user.societe

    with tenant_context(tenant):
        exemplaires = VoitureExemplaire.objects.select_related(
            'voiture_marque', 'voiture_modele', 'voiture_moteur'
        ).all().order_by('id')
        # Alertes rodage / entretien : rodages validés chargés en une requête
        from voiture.voiture_exemplaire.models import precharger_alertes
        exemplaires = precharger_alertes(exemplaires)
        # Véhicules vendus (facture de vente émise) en dessous des véhicules de la flotte
        for ex in exemplaires:
            ex.est_vendu = ex.vendu_le is not None
        exemplaires.sort(key=lambda ex: ex.est_vendu)

    return render(
        request,
        'maintenance/list.html',
        {
            'exemplaires': exemplaires
        }
    )


def _total_boites(exemplaire):
    """Total des interventions boîte de vitesse (manuelle, automatique, transfert, entretiens de boîte)."""
    from maintenance.autres_interventions.boites_composants import total_boites
    return total_boites(exemplaire)


@never_cache
@login_required
def choisir_type_maintenance(request, exemplaire_id):
    tenant = getattr(request, "tenant", None) or request.user.societe

    with tenant_context(tenant):
        exemplaire = get_object_or_404(
            VoitureExemplaire,
            id=exemplaire_id
        )

        # --------------------------------------------------
        # QuerySets liés au véhicule
        # --------------------------------------------------

        checkup = Checkup.objects.filter(
            voiture_exemplaire=exemplaire
        )

        entretien = Entretien.objects.filter(
            voiture_exemplaire=exemplaire
        )

        freins = ControleFreins.objects.filter(
            voiture_exemplaire=exemplaire
        )

        pneus = ControlePneus.objects.filter(
            voiture_exemplaire=exemplaire
        )

        niveaux = Niveau.objects.filter(
            voiture_exemplaire=exemplaire
        )

        nettoyage_exterieur = NettoyageExterieur.objects.filter(
            voiture_exemplaire=exemplaire
        )

        nettoyage_interieur = NettoyageInterieur.objects.filter(
            voiture_exemplaire=exemplaire
        )

        autres = AutresInterventions.objects.filter(
            voiture_exemplaire=exemplaire
        )

        jeux_pieces = ControleJeuxPieces.objects.filter(
            voiture_exemplaire=exemplaire
        )

        silent = SilentBloc.objects.filter(
            voiture_exemplaire=exemplaire
        )

        carrosserie_interne = CarrosserieInterne.objects.filter(
            voiture_exemplaire=exemplaire
        )

        checkup_track = CheckupTrack.objects.filter(
            voiture_exemplaire=exemplaire
        )

        essuyage = Essuyage.objects.filter(
            voiture_exemplaire=exemplaire
        )

        eclairage = Eclairage.objects.filter(
            voiture_exemplaire=exemplaire
        )

        # --------------------------------------------------
        # Autres interventions
        # --------------------------------------------------

        boite = ControleBoite.objects.filter(
            voiture_exemplaire=exemplaire
        )

        boite_auto = ControleBteVitesseAuto.objects.filter(
            voiture_exemplaire=exemplaire
        )

        geometrie = GeometrieVoiture.objects.filter(
            voiture_exemplaire=exemplaire
        )

        admission = Admission.objects.filter(
            voiture_exemplaire=exemplaire
        )

        alternateur = Alternateur.objects.filter(
            voiture_exemplaire=exemplaire
        )

        courroie = CourroieDistribution.objects.filter(
            voiture_exemplaire=exemplaire
        )

        chaine = ChaineDistribution.objects.filter(
            voiture_exemplaire=exemplaire
        )

        culasse = Culasse.objects.filter(
            voiture_exemplaire=exemplaire
        )

        bas_moteur = BasMoteur.objects.filter(
            voiture_exemplaire=exemplaire
        )

        electronique = ElectroniqueMoteur.objects.filter(
            voiture_exemplaire=exemplaire
        )

        lubrification = Lubrification.objects.filter(
            voiture_exemplaire=exemplaire
        )

        turbo = Turbo.objects.filter(
            voiture_exemplaire=exemplaire
        )

        remplacement_moteur = RemplacementMoteur.objects.filter(
            voiture_exemplaire=exemplaire
        )
        remplacement_boite = RemplacementBoite.objects.filter(
            voiture_exemplaire=exemplaire
        )
        remplacement_bte_auto = RemplacementBteAuto.objects.filter(
            voiture_exemplaire=exemplaire
        )

        allumage = Allumage.objects.filter(
            voiture_exemplaire=exemplaire
        )

        abs_qs = Abs.objects.filter(
            voiture_exemplaire=exemplaire
        )

        courroie_access = CourroieAccessoires.objects.filter(
            voiture_exemplaire=exemplaire
        )

        echappement = Echappement.objects.filter(
            voiture_exemplaire=exemplaire
        )
        composants_ech_total = total_composants_echappement(exemplaire)

        batterie = Batterie.objects.filter(
            voiture_exemplaire=exemplaire
        )

        # --------------------------------------------------
        # Totaux
        # --------------------------------------------------

        total_checkup = checkup.count()
        total_entretien = entretien.count()
        total_freins = freins.count()
        total_pneus = pneus.count()
        total_niveaux = niveaux.count()
        total_nettoyage_exterieur = nettoyage_exterieur.count()
        total_nettoyage_interieur = nettoyage_interieur.count()
        total_jeux_pieces = jeux_pieces.count()
        total_silent = silent.count()
        total_carrosserie_interne = carrosserie_interne.count()
        total_essuyage = essuyage.count()
        total_checkup_track = checkup_track.count()
        total_echappement = echappement.count() + composants_ech_total
        total_allumage = allumage.count()
        total_remplacement_boite = remplacement_boite.count()
        total_eclairage = eclairage.count()


        total_autres = (
            autres.count()
            + boite.count()
            + boite_auto.count()
            + geometrie.count()
            + admission.count()
            + alternateur.count()
            + courroie.count()
            + chaine.count()
            + culasse.count()
            + bas_moteur.count()
            + MetrologieMoteur.objects.filter(voiture_exemplaire=exemplaire).count()
            + CasseMoteur.objects.filter(voiture_exemplaire=exemplaire).count()
            + UsinageMoteur.objects.filter(voiture_exemplaire=exemplaire).count()
            + CasseBoite.objects.filter(voiture_exemplaire=exemplaire).count()
            + total_bougies(exemplaire)
            + electronique.count()
            + lubrification.count()
            + turbo.count()
            + MontageTurbo.objects.filter(voiture_exemplaire=exemplaire).count()
            + remplacement_moteur.count()
            + abs_qs.count()
            + Esp.objects.filter(voiture_exemplaire=exemplaire).count()
            + AideStationnement.objects.filter(voiture_exemplaire=exemplaire).count()
            + Ventilation.objects.filter(voiture_exemplaire=exemplaire).count()
            + Securite.objects.filter(voiture_exemplaire=exemplaire).count()
            + total_preparation_course(exemplaire)
            + Fusibles.objects.filter(voiture_exemplaire=exemplaire).count()
            + BoitierElectronique.objects.filter(voiture_exemplaire=exemplaire).count()
            + Demarreur.objects.filter(voiture_exemplaire=exemplaire).count()
            + courroie_access.count()
            + echappement.count()
            + composants_ech_total
            + total_suspension(exemplaire)
            + batterie.count()
            + remplacement_boite.count()
            + remplacement_bte_auto.count()

        )

        modeles = VoitureModele.objects.all()

        # --------------------------------------------------
        # Création d'une maintenance
        # --------------------------------------------------

        if request.method == "POST":
            type_choisi = request.POST.get("type_maintenance")
            date_intervention = request.POST.get("date_intervention")
            description = request.POST.get("description", "")

            if type_choisi and date_intervention:
                Maintenance.objects.create(
                    societe=tenant,
                    voiture_exemplaire=exemplaire,
                    type_maintenance=type_choisi,
                    immatriculation=exemplaire.immatriculation,
                    date_intervention=date_intervention,
                    description=description,
                )

                return redirect(
                    "maintenance:list",
                    modele_id=exemplaire.voiture_modele_id
                )

        # --------------------------------------------------
        # Contexte
        # --------------------------------------------------

        context = {
            "exemplaire": exemplaire,

            "is_checkup_allowed": request.user.role in [
                "direction",
                "mecanicien",
                "chef_mecanicien", "chef_atelier",
                "magasinier",
            ],

            "types_maintenance": TYPES_MAINTENANCE,

            "total_checkup": total_checkup,
            "total_entretien": total_entretien,
            "total_boites": _total_boites(exemplaire),
            "total_essuyage": total_essuyage,
            "total_freins": totaux_freinage(exemplaire)["total_freinage"],
            "total_pneus": total_pneus,
            "total_niveaux": total_niveaux,
            "total_autres": total_autres,
            "total_nettoyage_exterieur": total_nettoyage_exterieur,
            "total_esthetique": totaux_esthetique(exemplaire)["total_esthetique"],
            "total_nettoyage_interieur": total_nettoyage_interieur,
            "total_jeux_pieces": total_jeux_pieces,
            "total_silent": total_silent,
            "total_carrosserie_interne": total_carrosserie_interne,
            "total_checkup_track": total_checkup_track,
            "total_echappement": total_echappement,
            "total_remplacement_boite": total_remplacement_boite,
            "total_allumage": total_allumage,
            "total_eclairage": total_eclairage,

            "checkup": checkup,
            "entretien": entretien,
            "freins": freins,
            "pneus": pneus,
            "essuyage": essuyage,
            "niveaux": niveaux,
            "nettoyage_exterieur": nettoyage_exterieur,
            "nettoyage_interieur": nettoyage_interieur,
            "autres": autres,
            "jeux_pieces": jeux_pieces,
            "silent": silent,
            "carrosserie_interne": carrosserie_interne,
            "checkup_track": checkup_track,
            "echappement": echappement,
            "remplacement_boite": remplacement_boite,
            "allumage": allumage,
            "eclairage": eclairage,


            "modeles": modeles,
        }

        return render(
            request,
            "maintenance/choisir_type.html",
            context
        )

@login_required
def maintenance_tenant_view(request, exemplaire_id):
    tenant = request.user.societe

    with tenant_context(tenant):

        exemplaire = get_object_or_404(
            VoitureExemplaire.objects.filter(
                Q(client__societe=tenant) | Q(client__isnull=True, societe=tenant)
            ),
            id=exemplaire_id
        )

        # 🔴 AUTORISATION CORRIGÉE
        if request.user.role not in ["mecanicien", "chef_mecanicien", "chef_atelier", "apprenti"]:
            messages.error(request, "Vous n'êtes pas autorisé à effectuer un check-up.")
            return redirect("maintenance:choisir_type", exemplaire.id)

        mecanicien = get_object_or_404(Mecanicien, id=request.user.id)

        if request.method == "POST":
            try:
                with transaction.atomic():

                    maintenance = Maintenance.objects.create(
                        voiture_exemplaire=exemplaire,
                        immatriculation=exemplaire.immatriculation,
                        date_intervention=timezone.now().date(),
                        kilometres_total=exemplaire.kilometres_total,
                        kilometres_derniere_entretien=exemplaire.kilometres_derniere_entretien,
                        type_maintenance="checkup",
                        tag=Maintenance.Tag.JAUNE,
                    )

                    # 🔴 ASSIGNATION SELON RÔLE
                    if request.user.role == "mecanicien":
                        maintenance.mecanicien = request.user

                    elif request.user.role in ("chef_mecanicien", "chef_atelier"):
                        maintenance.chef_mecanicien = request.user

                    maintenance.save()

                    # 🔴 M2M APPRENTI
                    if request.user.role == "apprenti":
                        maintenance.apprentis.add(request.user)

                    # 🔧 contrôle général
                    Checkup.objects.create(
                        maintenance=maintenance
                    )

                    # 👤 tracking
                    exemplaire.last_maintained_by = request.user
                    exemplaire.save(update_fields=["last_maintained_by"])

                messages.success(request, "Check-up créé avec succès.")

                return redirect(
                    "maintenance:controle_total_view",
                    exemplaire_id=exemplaire.id
                )

            except Exception as e:
                messages.error(request, f"Erreur lors de la création : {e}")

        return render(
            request,
            "maintenance/creer_maintenance.html",
            {
                "exemplaire": exemplaire,
                "now": timezone.now(),
            },
        )




@login_required
def maintenance_detail_view(request, maintenance_id):
    tenant = request.user.societe

    # Récupère la maintenance uniquement si elle appartient au tenant
    maintenance = get_object_or_404(
        Maintenance.objects.select_related(
            "voiture_exemplaire", "voiture_exemplaire__voiture_marque", "voiture_exemplaire__voiture_modele",
            "mecanicien", "chef_mecanicien", "apprentis",
        ).filter(
            Q(societe=tenant) |
            Q(voiture_exemplaire__client__societe=tenant) |
            Q(voiture_exemplaire__client__isnull=True, voiture_exemplaire__societe=tenant)
        ).distinct(),
        id=maintenance_id
    )

    return render(request, "maintenance/detail.html", {
        "maintenance": maintenance
    })



@login_required
def maintenance_liste_view(request):
    maintenances = Maintenance.objects.all().order_by("-date_intervention")

    context = {
        "maintenances": maintenances,
        "is_mecanicien": request.user.role in [
            "mecanicien",
            "chef_mecanicien", "chef_atelier",
            "direction",
            "magasinier",
        ],
    }

    return render(request, "maintenance/liste.html", context)


@never_cache
@login_required
def mes_maintenances_list(request):
    """
    Maintenances effectuées par l'utilisateur connecté (mécanicien,
    chef mécanicien, apprenti ou technicien) — même critère que la carte
    « Maintenance / Effectuées » du tableau de bord.
    """
    tenant = request.user.societe
    user_id = request.user.id

    with tenant_context(tenant):
        maintenances = list(
            Maintenance.objects
            .filter(societe=tenant)
            .filter(
                Q(mecanicien_id=user_id)
                | Q(chef_mecanicien_id=user_id)
                | Q(apprentis_id=user_id)
                | Q(tech_technicien_id=user_id)
            )
            .select_related(
                "voiture_exemplaire",
                "voiture_exemplaire__voiture_marque",
                "voiture_exemplaire__voiture_modele",
                "voiture_exemplaire__voiture_modele__voiture_marque",
            )
            .distinct()
            .order_by("-date_intervention")
        )

        for m in maintenances:
            if m.chef_mecanicien_id == user_id:
                m.mon_role = _("Chef mécanicien")
            elif m.mecanicien_id == user_id:
                m.mon_role = _("Mécanicien")
            elif m.apprentis_id == user_id:
                m.mon_role = _("Apprenti")
            else:
                m.mon_role = m.tech_role_technicien or _("Technicien")

    return render(
        request,
        "maintenance/mes_maintenances_list.html",
        {"maintenances": maintenances},
    )
