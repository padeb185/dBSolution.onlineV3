from datetime import timezone
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q
from django.shortcuts import render, redirect
from django.views.decorators.cache import never_cache
from django_tenants.utils import tenant_context
from maintenance.autres_interventions.moteur.allumage.models import Allumage
from maintenance.autres_interventions.moteur.injection.models import Injection
from maintenance.autres_interventions.moteur.rodage.models import Rodage
from maintenance.models import Maintenance
from maintenance.types_maintenances import TYPES_MAINTENANCE
from voiture.voiture_exemplaire.models import VoitureExemplaire
from django.shortcuts import get_object_or_404
from utilisateurs.models import Mecanicien
from maintenance.autres_interventions.moteur.admission.models import Admission
from maintenance.autres_interventions.moteur.alternateur.models import Alternateur
from maintenance.autres_interventions.moteur.courroie.models import CourroieDistribution
from maintenance.autres_interventions.moteur.chaine_distribution.models import ChaineDistribution
from maintenance.autres_interventions.moteur.culasse.models import Culasse
from maintenance.autres_interventions.moteur.bas_moteur.models import BasMoteur
from maintenance.autres_interventions.moteur.metrologie_moteur.models import MetrologieMoteur
from maintenance.autres_interventions.moteur.casse_moteur.models import CasseMoteur
from maintenance.autres_interventions.moteur.usinage_moteur.models import UsinageMoteur
from maintenance.autres_interventions.moteur.electronique_moteur.models import ElectroniqueMoteur
from maintenance.autres_interventions.moteur.lubrification.models import Lubrification
from maintenance.autres_interventions.moteur.remplacement_moteur.models import RemplacementMoteur
from maintenance.autres_interventions.moteur.turbo.models import Turbo
from maintenance.autres_interventions.moteur.montage_turbo.models import MontageTurbo
from maintenance.check_up.models import Checkup




@login_required
def liste_moteur_all_view(request):
    exemplaires = (
        VoitureExemplaire.objects.select_related(
            "voiture_marque",
            "voiture_modele",
        )
        .all()
        .order_by("id")
    )

    return render(
        request,
        "autres_interventions/list.html",
        {
            "exemplaires": exemplaires,
        },
    )



@never_cache
@login_required
def dashboard_moteur_view(request, exemplaire_id):
    tenant = request.user.societe



    user = request.user
    context = {}

    # 🔹 Récupérer l'exemplaire AVANT
    exemplaire = get_object_or_404(VoitureExemplaire, id=exemplaire_id)

    # --- Sécurité tenant ---
    tenant_schema = getattr(request, 'tenant', None)
    schema_name = tenant_schema.schema_name if tenant_schema else None


    total_admission = total_injection = total_alternateur = total_courroie = total_remplacement_moteur = total_turbo = total_rodage = total_int_moteur = 0

    admission = alternateur = courroie = moteur_remplacement = turbo = rodage = injection =  []




                # ✅ FILTRAGE PAR EXEMPLAIRE

    admission = Admission.objects.filter(voiture_exemplaire=exemplaire)
    alternateur = Alternateur.objects.filter(voiture_exemplaire=exemplaire)
    courroie = CourroieDistribution.objects.filter(voiture_exemplaire=exemplaire)
    chaine = ChaineDistribution.objects.filter(voiture_exemplaire=exemplaire)
    culasse = Culasse.objects.filter(voiture_exemplaire=exemplaire)
    bas_moteur = BasMoteur.objects.filter(voiture_exemplaire=exemplaire)
    metrologie = MetrologieMoteur.objects.filter(voiture_exemplaire=exemplaire)
    casse = CasseMoteur.objects.filter(voiture_exemplaire=exemplaire)
    electronique = ElectroniqueMoteur.objects.filter(voiture_exemplaire=exemplaire)
    lubrification = Lubrification.objects.filter(voiture_exemplaire=exemplaire)
    moteur_remplacement = RemplacementMoteur.objects.filter(voiture_exemplaire=exemplaire)
    turbo = Turbo.objects.filter(voiture_exemplaire=exemplaire)
    rodage = Rodage.objects.filter(voiture_exemplaire=exemplaire)
    allumage = Allumage.objects.filter(voiture_exemplaire=exemplaire)
    injection = Injection.objects.filter(voiture_exemplaire=exemplaire)



        # ✅ COUNTS CORRECTS
    total_admission = admission.count()
    total_alternateur = alternateur.count()
    total_courroie = courroie.count()
    total_chaine = chaine.count()
    total_culasse = culasse.count()
    total_bas_moteur = bas_moteur.count()
    total_metrologie = metrologie.count()
    total_casse = casse.count()
    total_usinage = UsinageMoteur.objects.filter(voiture_exemplaire=exemplaire).count()
    total_electronique = electronique.count()
    total_lubrification = lubrification.count()
    total_remplacement_moteur = moteur_remplacement.count()
    total_turbo = turbo.count()
    total_montage_turbo = MontageTurbo.objects.filter(voiture_exemplaire=exemplaire).count()
    total_rodage = rodage.count()
    total_allumage = allumage.count()
    total_injection = injection.count()

    from maintenance.autres_interventions.moteur.bougies.composants import total_bougies
    total_bougies_moteur = total_bougies(exemplaire)

    # Démarreur et courroie d'accessoires (rangés dans les interventions moteur)
    from maintenance.autres_interventions.demarreur.models import Demarreur
    from maintenance.autres_interventions.courroie_accessoires.models import CourroieAccessoires
    total_demarreur = Demarreur.objects.filter(voiture_exemplaire=exemplaire).count()
    total_access = CourroieAccessoires.objects.filter(voiture_exemplaire=exemplaire).count()

    total_int_moteur = total_demarreur + total_access + total_bougies_moteur + total_admission + total_injection + total_allumage + total_alternateur + total_courroie + total_chaine + total_culasse + total_bas_moteur + total_metrologie + total_casse + total_usinage + total_electronique + total_lubrification + total_remplacement_moteur + total_turbo + total_montage_turbo + total_rodage


    # --- POST ---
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
                description=description
            )
            return redirect('maintenance:list', modele_id=exemplaire.voiture_modele.id)

    # --- CONTEXT ---
    context.update({
        "exemplaire": exemplaire,
        "is_checkup_allowed": request.user.role in [
            "direction",
            "mecanicien",
            "chef_mecanicien", "chef_atelier",
            "magasinier",
        ],
        "types_maintenance": TYPES_MAINTENANCE,

        "total_admission": total_admission,
        "total_alternateur": total_alternateur,
        "total_courroie": total_courroie,
        "total_chaine": total_chaine,
        "total_culasse": total_culasse,
        "total_bas_moteur": total_bas_moteur,
        "total_metrologie": total_metrologie,
        "total_casse": total_casse,
        "total_usinage": total_usinage,
        "total_bougies": total_bougies_moteur,
        "total_electronique": total_electronique,
        "total_lubrification": total_lubrification,
        "total_remplacement_moteur": total_remplacement_moteur,
        "total_turbo": total_turbo,
        "total_montage_turbo": total_montage_turbo,
        "total_rodage": total_rodage,
        "total_allumage": total_allumage,
        "total_injection": total_injection,
        "total_demarreur": total_demarreur,
        "total_access": total_access,

        "admission": admission,
        "alternateur": alternateur,
        "courroie": courroie,
        "chaine": chaine,
        "culasse": culasse,
        "bas_moteur": bas_moteur,
        "electronique": electronique,
        "lubrification": lubrification,
        "moteur_remplacement": moteur_remplacement,
        "turbo": turbo,
        "rodage": rodage,
        "allumage": allumage,
        "injection": injection,

        "total_int_moteur": total_int_moteur,



    })

    return render(request, "moteur/dashboard_moteur.html", context)





@login_required
def maintenance_tenant_view(request, exemplaire_id):
    tenant = request.user.societe

    with tenant_context(tenant):
        # 🔎 Vérifie que l'exemplaire appartient au tenant
        exemplaire = get_object_or_404(
            VoitureExemplaire.objects.filter(
                Q(client__societe=tenant) | Q(client__isnull=True, societe=tenant)
            ),
            id=exemplaire_id
        )

        # Vérifie que l'utilisateur est mécanicien
        if request.user.role != "mécanicien":
            messages.error(request, "Seuls les mécaniciens peuvent effectuer un check-up.")
            return redirect("maintenance:choisir_type", exemplaire.id)

        mecanicien = get_object_or_404(Mecanicien, id=request.user.id)

        if request.method == "POST":
            try:
                with transaction.atomic():

                    # 🧰 Création de la maintenance
                    maintenance = Maintenance.objects.create(
                        voiture_exemplaire=exemplaire,
                        mecanicien=mecanicien,
                        immatriculation=exemplaire.immatriculation,
                        date_intervention=timezone.now().date(),
                        kilometres_total=exemplaire.kilometres_total,
                        kilometres_derniere_intervention=exemplaire.kilometres_derniere_intervention,
                        type_maintenance="checkup",
                        tag=Maintenance.Tag.JAUNE,
                    )

                    # 🔧 Création du contrôle général
                    Checkup.objects.create(
                        maintenance=maintenance
                    )

                    # 👤 Dernier mécanicien ayant fait la maintenance
                    exemplaire.last_maintained_by = request.user
                    exemplaire.save(update_fields=["last_maintained_by"])

                messages.success(request, "Check-up créé avec succès.")

                # 🚀 Redirection vers le contrôle complet
                return redirect(
                    "maintenance:controle_total_view",
                    exemplaire_id=exemplaire.id
                )

            except Exception as e:
                messages.error(request, f"Erreur lors de la création : {e}")

        # GET → affiche la page de confirmation
        return render(
            request,
            "maintenance/creer_maintenance.html",
            {
                "exemplaire": exemplaire,
                "now": timezone.now(),
            },
        )


