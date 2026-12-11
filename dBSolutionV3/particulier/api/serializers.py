from django.conf import settings
from django.contrib.auth import password_validation
from django.utils.translation import gettext as _
from django.utils.translation import gettext_lazy
from django.urls import reverse
from rest_framework import serializers

from ..models import CarteCarburantParticulier, DommageLocationParticulier, RevenuVTC, LocationParticulier, Depense, Document, Entretien, Financement, MaintenanceParticulier, Plein, TrainPneus, VenteParticulier, ProfilFiscal, Rappel, ReleveKilometrique, Vehicule
from .. import calculs


class FichierMixin:
    """Les champs fichier sont exposés comme URL de l'API (jamais /media/)."""
    fichiers = {}   # champ → nom de route

    def to_representation(self, instance):
        data = super().to_representation(instance)
        for champ, route in self.fichiers.items():
            data[champ] = (self.context["request"].build_absolute_uri(reverse(route, args=[instance.pk]))
                           if getattr(instance, champ) else None)
        return data


class VehiculeChampMixin:
    """Le véhicule doit appartenir à l'utilisateur."""

    def get_fields(self):
        fields = super().get_fields()
        request = self.context.get("request")
        if "vehicule" in fields and request is not None:
            fields["vehicule"].queryset = Vehicule.objects.filter(proprietaire=request.user)
        return fields


class VehiculeSerializer(FichierMixin, serializers.ModelSerializer):
    fichiers = {"photo": "api_particulier:vehicule-photo"}
    kilometrage_actuel = serializers.IntegerField(read_only=True)
    # Estimation automatique de la valeur de revente (core/decote.py) : valeur, décote, coefficient de marque…
    valeur_estimee_auto = serializers.SerializerMethodField()

    class Meta:
        model = Vehicule
        exclude = ["proprietaire"]
        read_only_fields = ["id", "created_at", "updated_at"]

    def get_valeur_estimee_auto(self, obj):
        e = obj.estimation_revente()
        if not e:
            return None
        return {**e, "valeur": str(e["valeur"]), "decote_pct": str(e["decote_pct"]),
                "correction_km_pct": str(e["correction_km_pct"])}

    def validate_pays_immatriculation(self, v):
        return valider_pays(v)

    def validate_vin(self, v):
        v = (v or "").upper().replace(" ", "")
        if v and len(v) != 17:
            raise serializers.ValidationError(_("Le VIN doit contenir 17 caractères."))
        return v

    def validate(self, data):
        """Plaque comme dans dBSolution : numéro mis au format officiel du pays (s'il en suit un),
        État / province pour les États-Unis, le Canada et le Mexique, comté pour les États-Unis."""
        from .. import plaques
        inst = self.instance
        pays = data.get("pays_immatriculation", getattr(inst, "pays_immatriculation", "")) or ""
        perso = data.get("plaque_personnalisee", getattr(inst, "plaque_personnalisee", False))
        if "immatriculation" in data or "pays_immatriculation" in data or "plaque_personnalisee" in data:
            numero = data.get("immatriculation", getattr(inst, "immatriculation", ""))
            if perso and numero:
                propre = plaques.plaque_personnalisee(numero)
                if propre is None:
                    raise serializers.ValidationError({"immatriculation": _(
                        "Plaque personnalisée : de %(min)d à %(max)d caractères, lettres A-Z et chiffres uniquement.")
                        % {"min": plaques.PERSO_MIN, "max": plaques.PERSO_MAX}})
                data["immatriculation"] = propre
            else:
                data["immatriculation"] = plaques.mettre_en_forme(numero, pays)
        region = (data.get("region_plaque", getattr(inst, "region_plaque", "")) or "").upper()
        if pays.upper() in plaques.REGIONS_ISO:
            if region and not plaques.region_valide(pays, region):
                raise serializers.ValidationError({"region_plaque": _("État, province ou département inconnu pour ce pays.")})
            data["region_plaque"] = region
        else:
            data["region_plaque"] = ""
        if pays.upper() != "US":
            data["comte_plaque"] = ""
        elif "comte_plaque" in data or "region_plaque" in data:
            # Comté de l'État choisi (comme dBSolution) : doit appartenir à l'État
            comte = (data.get("comte_plaque", getattr(inst, "comte_plaque", "")) or "").strip()
            etat = data.get("region_plaque", region)
            inchange = inst is not None and comte == inst.comte_plaque and etat == inst.region_plaque
            if comte and not inchange and comte not in plaques.comtes(etat):
                raise serializers.ValidationError({"comte_plaque": _("Ce comté n'appartient pas à l'État choisi.")})
            data["comte_plaque"] = comte
        return data


class ReleveSerializer(VehiculeChampMixin, serializers.ModelSerializer):
    class Meta:
        model = ReleveKilometrique
        fields = ["id", "vehicule", "date", "kilometrage", "created_at"]
        read_only_fields = ["id", "created_at"]


class PleinSerializer(VehiculeChampMixin, FichierMixin, serializers.ModelSerializer):
    """Plein de carburant : carburant restant ¾, ½, ¼, réserve ou fin de réserve."""
    fichiers = {"ticket": "api_particulier:plein-ticket"}
    prix_unitaire = serializers.DecimalField(max_digits=10, decimal_places=3, read_only=True)
    unite = serializers.CharField(read_only=True)

    class Meta:
        model = Plein
        fields = "__all__"
        read_only_fields = ["id", "created_at", "electrique", "montant_htva", "montant_tva"]

    def validate_pays(self, v):
        return valider_pays(v) if v else v

    def validate_niveau_restant(self, v):
        if v == "minimum":
            raise serializers.ValidationError(_("Choix invalide pour le carburant restant."))
        return v

    def validate_carburant(self, v):
        if v == "electricite":
            raise serializers.ValidationError(_("Une recharge électrique s'enregistre dans les recharges."))
        return v

    def get_fields(self):
        fields = super().get_fields()
        request = self.context.get("request")
        if "carte" in fields and request is not None:
            fields["carte"].queryset = CarteCarburantParticulier.objects.filter(proprietaire=request.user)
        return fields

    def validate(self, data):
        # Pays changé sans taux : taux du nouveau pays (recalculé à l'enregistrement)
        if "pays" in data and "taux_tva" not in data:
            data["taux_tva"] = None
        carte = data.get("carte")
        if carte:
            electrique = (data.get("carburant") or getattr(self.instance, "carburant", "")) == "electricite" \
                or isinstance(self, RechargeSerializer)
            if not carte.accepte(electrique):
                raise serializers.ValidationError({"carte": _("Cette carte n'accepte pas ce type de dépense (%(type)s).")
                                                   % {"type": carte.get_type_carte_display()}})
            vehicule = data.get("vehicule") or getattr(self.instance, "vehicule", None)
            if carte.vehicule_id and vehicule and carte.vehicule_id != vehicule.pk:
                raise serializers.ValidationError({"carte": _("Cette carte est attribuée à un autre véhicule.")})
        return data


class RechargeSerializer(PleinSerializer):
    """Recharge électrique : même enregistrement qu'un plein, carburant « electricite »."""
    fichiers = {"ticket": "api_particulier:recharge-ticket"}

    class Meta(PleinSerializer.Meta):
        read_only_fields = PleinSerializer.Meta.read_only_fields + ["carburant"]

    def validate_carburant(self, v):
        return v

    def validate_niveau_restant(self, v):
        # Batterie restante : ¾, ½, ¼ ou au minimum
        if v and v not in ("3/4", "1/2", "1/4", "minimum"):
            raise serializers.ValidationError(_("Choix invalide pour la batterie restante."))
        return v


class CarteSerializer(VehiculeChampMixin, serializers.ModelSerializer):
    """Carte carburant / recharge du particulier."""
    type_libelle = serializers.CharField(source="get_type_carte_display", read_only=True)
    est_expiree = serializers.BooleanField(read_only=True)
    vehicule_libelle = serializers.SerializerMethodField()

    class Meta:
        model = CarteCarburantParticulier
        exclude = ["proprietaire"]
        read_only_fields = ["id", "created_at"]
        extra_kwargs = {"vehicule": {"required": False, "allow_null": True}}

    def get_vehicule_libelle(self, obj):
        v = obj.vehicule
        return " ".join(x for x in (v.marque, v.modele, v.immatriculation) if x) if v else ""

    def validate_numero_fin(self, v):
        v = (v or "").strip()
        if v and (len(v) != 4 or not v.isdigit()):
            raise serializers.ValidationError(_("Indiquez les 4 derniers chiffres de la carte."))
        return v

    def validate_reseau(self, v):
        from core.paiement import CODES_RESEAUX
        v = (v or "").strip().lower()
        if v and v not in CODES_RESEAUX:
            raise serializers.ValidationError(_("Réseau de carte inconnu."))
        return v


class EntretienSerializer(VehiculeChampMixin, FichierMixin, serializers.ModelSerializer):
    fichiers = {"facture": "api_particulier:entretien-facture"}

    class Meta:
        model = Entretien
        fields = "__all__"
        read_only_fields = ["id", "created_at"]


class DocumentSerializer(VehiculeChampMixin, FichierMixin, serializers.ModelSerializer):
    fichiers = {"fichier": "api_particulier:document-fichier"}
    type_libelle = serializers.CharField(source="get_type_display", read_only=True)
    prime_annuelle = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    prime_mensuelle = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)

    class Meta:
        model = Document
        fields = "__all__"
        read_only_fields = ["id", "created_at"]

    def validate(self, data):
        debut, fin = data.get("date_debut"), data.get("date_expiration")
        if debut and fin and fin < debut:
            raise serializers.ValidationError({"date_expiration": _("L'expiration précède le début de validité.")})
        return data


class RappelSerializer(VehiculeChampMixin, serializers.ModelSerializer):
    statut = serializers.SerializerMethodField()

    class Meta:
        model = Rappel
        fields = "__all__"
        read_only_fields = ["id", "created_at", "document"]

    def get_statut(self, obj):
        km = self.context.get("km_par_vehicule", {}).get(obj.vehicule_id)
        if km is None:
            km = obj.vehicule.kilometrage_actuel
        return calculs.statut_rappel(obj, km)

    def validate(self, data):
        date_, km = data.get("echeance_date"), data.get("echeance_km")
        if self.instance is None and not date_ and km is None:
            raise serializers.ValidationError("Indiquez une échéance (date ou kilométrage).")
        return data


class DepenseSerializer(VehiculeChampMixin, serializers.ModelSerializer):
    class Meta:
        model = Depense
        fields = "__all__"
        read_only_fields = ["id", "created_at"]


# ------------------------------------------------------------------
# Comptes
# ------------------------------------------------------------------
LANGUES = [code for code, _nom in settings.LANGUAGES]


def valider_pays(v):
    from ..pays import CODES_PAYS
    v = (v or "").upper()
    if v not in CODES_PAYS:
        raise serializers.ValidationError(_("Pays d'immatriculation inconnu (code ISO à 2 lettres attendu)."))
    return v


class InscriptionSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, trim_whitespace=False)
    prenom = serializers.CharField(max_length=100)
    nom = serializers.CharField(max_length=100)
    langue = serializers.ChoiceField(choices=LANGUES, required=False, default="fr")
    # Pays de l'utilisateur : pays par défaut des véhicules et unités (miles / gallons aux États-Unis…)
    pays = serializers.CharField(max_length=2, required=False)
    unite_distance = serializers.ChoiceField(choices=["km", "mi"], required=False)
    unite_volume = serializers.ChoiceField(choices=["L", "gal_us", "gal_uk"], required=False)
    systeme_mesure = serializers.ChoiceField(choices=["metrique", "imperial"], required=False)

    def validate_pays(self, v):
        return valider_pays(v)

    def validate_email(self, v):
        from utilisateurs.models import Utilisateur
        v = v.strip().lower()
        if Utilisateur.objects.filter(email__iexact=v).exists():
            raise serializers.ValidationError(_("Un compte existe déjà avec cet email."))
        return v

    def validate(self, data):
        from utilisateurs.models import Utilisateur
        password_validation.validate_password(
            data["password"], Utilisateur(email=data["email"], nom=data["nom"], prenom=data["prenom"]))
        return data


class UtilisateurSerializer(serializers.Serializer):
    """Profil + préférences (langue, pays par défaut, rangées dans le schéma des particuliers)."""
    id = serializers.UUIDField(read_only=True)
    email = serializers.EmailField(read_only=True)
    prenom = serializers.CharField(max_length=100)
    nom = serializers.CharField(max_length=100)
    telephone = serializers.CharField(max_length=20, allow_blank=True, required=False, allow_null=True)
    langue = serializers.ChoiceField(choices=LANGUES, required=False)
    pays_defaut = serializers.CharField(max_length=2, required=False)
    unite_distance = serializers.ChoiceField(choices=["km", "mi"], required=False)
    unite_volume = serializers.ChoiceField(choices=["L", "gal_us", "gal_uk"], required=False)
    systeme_mesure = serializers.ChoiceField(choices=["metrique", "imperial"], required=False)

    PREFERENCES = ("langue", "pays_defaut", "unite_distance", "unite_volume", "systeme_mesure")

    def validate_pays_defaut(self, v):
        return valider_pays(v)

    def to_representation(self, instance):
        from ..models import PreferencesParticulier
        data = {
            "id": str(instance.pk), "email": instance.email, "prenom": instance.prenom, "nom": instance.nom,
            "telephone": instance.telephone,
        }
        prefs = PreferencesParticulier.objects.filter(utilisateur=instance).first()
        data["langue"] = prefs.langue if prefs else "fr"
        data["pays_defaut"] = prefs.pays_defaut if prefs else "BE"
        data["unite_distance"] = prefs.unite_distance if prefs else "km"
        data["unite_volume"] = prefs.unite_volume if prefs else "L"
        data["systeme_mesure"] = prefs.systeme_mesure if prefs else "metrique"
        return data

    def update(self, instance, data):
        from ..models import PreferencesParticulier, systeme_par_defaut
        prefs = {k: data.pop(k) for k in self.PREFERENCES if k in data}
        # Distances en miles → pneus en livres, pouces et mph (sauf choix explicite du système de mesure) ;
        # retour aux kilomètres → système du pays
        if "unite_distance" in prefs and "systeme_mesure" not in prefs:
            actuelles = PreferencesParticulier.objects.filter(utilisateur=instance).first()
            pays = prefs.get("pays_defaut") or (actuelles.pays_defaut if actuelles else "")
            prefs["systeme_mesure"] = "imperial" if prefs["unite_distance"] == "mi" else systeme_par_defaut(pays)
        for k, v in data.items():
            setattr(instance, k, v)
        if data:
            instance.save(update_fields=list(data) + ["updated_at"])
        if prefs:
            PreferencesParticulier.objects.update_or_create(utilisateur=instance, defaults=prefs)
        return instance


class MotDePasseSerializer(serializers.Serializer):
    ancien = serializers.CharField(trim_whitespace=False)
    nouveau = serializers.CharField(trim_whitespace=False)

    def validate_ancien(self, v):
        if not self.context["request"].user.check_password(v):
            raise serializers.ValidationError(_("Mot de passe actuel incorrect."))
        return v

    def validate(self, data):
        password_validation.validate_password(data["nouveau"], self.context["request"].user)
        return data


class EmailSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(trim_whitespace=False)

    def validate_password(self, v):
        if not self.context["request"].user.check_password(v):
            raise serializers.ValidationError(_("Mot de passe incorrect."))
        return v

    def validate_email(self, v):
        from django_tenants.utils import get_public_schema_name, schema_context
        from utilisateurs.models import Utilisateur
        v = v.strip().lower()
        with schema_context(get_public_schema_name()):
            if Utilisateur.objects.filter(email__iexact=v).exclude(pk=self.context["request"].user.pk).exists():
                raise serializers.ValidationError(_("Un compte existe déjà avec cet email."))
        return v


class FinancementSerializer(serializers.ModelSerializer):
    """Type d'achat du véhicule (comptant, prêt, leasing, renting)."""

    class Meta:
        model = Financement
        exclude = ["id", "vehicule"]
        read_only_fields = ["updated_at"]

    def validate(self, data):
        type_achat = data.get("type_achat", getattr(self.instance, "type_achat", "comptant"))
        if type_achat in ("pret", "leasing", "renting") and not data.get("duree_mois", getattr(self.instance, "duree_mois", None)):
            raise serializers.ValidationError({"duree_mois": _("Indiquez la durée du contrat en mois.")})
        if type_achat in ("leasing", "renting") and data.get("mensualite", getattr(self.instance, "mensualite", None)) is None:
            raise serializers.ValidationError({"mensualite": _("Indiquez le loyer mensuel.")})
        if type_achat != "leasing":
            data["option_levee"] = False
        # Les champs d'un autre type d'achat sont vidés (changement de type)
        champs_pret = ("apport", "montant_emprunte", "taux_annuel")
        champs_location = ("premier_loyer", "km_annuels", "prix_km_supplementaire", "services_inclus")
        vider = {
            "comptant": champs_pret + champs_location + ("valeur_residuelle", "mensualite", "duree_mois", "date_debut"),
            "pret": champs_location + ("valeur_residuelle",),
            "leasing": champs_pret,
            "renting": champs_pret + ("valeur_residuelle",),
        }[type_achat]
        for champ in vider:
            data[champ] = "" if champ == "services_inclus" else None
        return data


class ProfilFiscalSerializer(serializers.ModelSerializer):
    """Profil de déductibilité du véhicule (statut, usage professionnel, CO2, taux imposés)."""

    class Meta:
        model = ProfilFiscal
        exclude = ["id", "vehicule"]
        read_only_fields = ["updated_at"]


class MaintenanceSerializer(VehiculeChampMixin, FichierMixin, serializers.ModelSerializer):
    """Maintenance par un garage : pièces et main-d'œuvre HTVA ; TVA et totaux calculés."""
    fichiers = {"facture": "api_particulier:maintenance-facture"}
    type_libelle = serializers.CharField(source="get_type_maintenance_display", read_only=True)

    class Meta:
        model = MaintenanceParticulier
        fields = "__all__"
        read_only_fields = ["id", "created_at"]

    def validate_pays(self, v):
        return valider_pays(v) if v else ""


class TrainPneusSerializer(VehiculeChampMixin, serializers.ModelSerializer):
    """Train de pneus. À la création, position « les_deux » crée les trains avant et arrière (prix partagé),
    et monter_maintenant monte les nouveaux pneus (l'autre monte est démontée, ses km sont mémorisés)."""
    position = serializers.ChoiceField(choices=[("avant", gettext_lazy("Avant")), ("arriere", gettext_lazy("Arrière")),
                                                ("les_deux", gettext_lazy("Avant et arrière"))])
    monter_maintenant = serializers.BooleanField(write_only=True, required=False, default=True)
    km_montage = serializers.IntegerField(min_value=0, required=False, allow_null=True)
    km_effectues = serializers.SerializerMethodField()
    taille = serializers.CharField(read_only=True)
    # Système impérial : charge en livres, dimension US ; saisie possible d'une dimension US (P / LT / flottaison)
    charge_lbs = serializers.SerializerMethodField()
    taille_us = serializers.SerializerMethodField()
    dimension_us = serializers.CharField(write_only=True, required=False, allow_blank=True, max_length=30)
    monte_libelle = serializers.CharField(source="get_monte_display", read_only=True)
    type_libelle = serializers.CharField(source="get_type_pneus_display", read_only=True)

    class Meta:
        model = TrainPneus
        fields = "__all__"
        read_only_fields = ["id", "numero", "actif", "est_monte", "km_cumules", "date_remplacement",
                            "km_remplacement", "train_remplace", "created_at"]

    def get_km_effectues(self, obj):
        return obj.km_effectues()

    # Affichage selon les préférences (système de mesure, distances) : « 91V · 1356 lb · 149 mph »
    charge_kg = serializers.SerializerMethodField()
    vitesse_kmh = serializers.SerializerMethodField()
    vitesse_mph = serializers.SerializerMethodField()
    indices_affiches = serializers.SerializerMethodField()
    taille_affichee = serializers.SerializerMethodField()

    def _unites(self):
        if "_unites_pneus" not in self.context:
            from voiture.voiture_pneus.imperial import preferences_affichage
            from ..models import PreferencesParticulier
            user = getattr(self.context.get("request"), "user", None)
            prefs = PreferencesParticulier.objects.filter(utilisateur=user).first() \
                if getattr(user, "is_authenticated", False) else None
            self.context["_unites_pneus"] = preferences_affichage(
                prefs.pays_defaut if prefs else "", prefs.systeme_mesure if prefs else "",
                prefs.unite_distance if prefs else "")
        return self.context["_unites_pneus"]

    def get_charge_kg(self, obj):
        from voiture.voiture_pneus.imperial import charge_kg
        return charge_kg(obj.indice_charge)

    def get_vitesse_kmh(self, obj):
        from voiture.voiture_pneus.imperial import vitesse_kmh
        return vitesse_kmh(obj.indice_vitesse)

    def get_vitesse_mph(self, obj):
        from voiture.voiture_pneus.imperial import vitesse_mph
        return vitesse_mph(obj.indice_vitesse)

    def get_indices_affiches(self, obj):
        from voiture.voiture_pneus.imperial import libelle_indices
        u = self._unites()
        return libelle_indices(obj.indice_charge, obj.indice_vitesse, imperial=u["imperial"], mph=u["mph"])

    def get_taille_affichee(self, obj):
        """Dimension et indices selon les unités du compte :
        « 225/45 R17 91V » ; impérial : « 225/45 R17 91V · P225/45R17 · 25.0x8.9R17 · 1356 lb · 149 mph »."""
        taille = obj.taille if hasattr(obj, "taille") else ""
        taille = (taille() if callable(taille) else taille) or ""
        parties = [taille] if taille else []
        if self._unites()["imperial"]:
            us = self.get_taille_us(obj)
            if us:
                parties.append(us)
        parties += self.get_indices_affiches(obj).split(" · ")[1:]     # livres, mph
        return " · ".join(parties)

    def get_charge_lbs(self, obj):
        from voiture.voiture_pneus.imperial import charge_lbs
        return charge_lbs(obj.indice_charge)

    def get_taille_us(self, obj):
        from voiture.voiture_pneus.imperial import dimension_us
        d = dimension_us(obj.largeur, obj.hauteur, obj.jante)
        return f"{d['p_metrique']} · {d['flottaison']}" if d else ""

    def validate(self, data):
        texte = (data.pop("dimension_us", "") or "").strip()
        if texte:
            from voiture.voiture_pneus.imperial import lire_dimension
            d = lire_dimension(texte)
            if d is None:
                raise serializers.ValidationError(
                    {"dimension_us": _("Dimension non reconnue (ex. P225/45R17, LT245/75R16, 31x10.50R15).")})
            data["largeur"], data["hauteur"], data["jante"] = d["largeur"], d["hauteur"], d["jante"]
        if self.instance is not None and data.get("position") == "les_deux":
            raise serializers.ValidationError({"position": _("Choisissez l'essieu : avant ou arrière.")})
        return data


class CompteBancaireMixin:
    """Comptes bancaires (champ compte → champ BIC) : IBAN, ou compte hors IBAN (États-Unis, Canada, Mexique,
    Argentine, Chine…) précédé du code pays ou rattaché au pays du BIC ; enregistrés sous forme normalisée."""
    comptes_bancaires = {}

    def valider_comptes(self, attrs):
        from core.paiement import analyser_compte, erreur_bic, normaliser_bic
        erreurs = {}
        for champ_compte, champ_bic in self.comptes_bancaires.items():
            if champ_bic in attrs:
                bic = normaliser_bic(attrs[champ_bic])
                message = erreur_bic(bic)
                if message:
                    erreurs[champ_bic] = [str(message)]
                attrs[champ_bic] = bic
            if attrs.get(champ_compte):
                bic = attrs.get(champ_bic, getattr(self.instance, champ_bic, "") if self.instance else "")
                r = analyser_compte(attrs[champ_compte], bic=bic)
                if r["erreur"]:
                    erreurs[champ_compte] = [str(r["erreur"])]
                else:
                    attrs[champ_compte] = r["normalise"]
        if erreurs:
            raise serializers.ValidationError(erreurs)
        return attrs


class VenteSerializer(CompteBancaireMixin, serializers.ModelSerializer):
    """Vente du véhicule ; prix HTVA / TVA / TVAC calculés par le serveur."""
    comptes_bancaires = {"vendeur_compte": "vendeur_bic"}

    class Meta:
        model = VenteParticulier
        exclude = ["vehicule", "valeur_estimee_avant"]
        read_only_fields = ["id", "statut", "prix_htva", "montant_tva", "prix_tvac", "created_at", "updated_at"]

    def validate_acheteur_pays(self, v):
        return valider_pays(v) if v else ""

    def validate(self, attrs):
        return self.valider_comptes(super().validate(attrs))


class DommageLocationSerializer(FichierMixin, serializers.ModelSerializer):
    """Dommage constaté au retour d'une location (montant des réparations, photo)."""
    fichiers = {"photo": "api_particulier:dommage_location-photo"}
    categorie_libelle = serializers.CharField(source="get_categorie_display", read_only=True)
    total = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = DommageLocationParticulier
        fields = "__all__"
        read_only_fields = ["id", "created_at"]

    def get_fields(self):
        fields = super().get_fields()
        request = self.context.get("request")
        if "location" in fields and request is not None:
            fields["location"].queryset = LocationParticulier.objects.filter(vehicule__proprietaire=request.user)
        return fields

    def validate(self, data):
        loc = data.get("location") or getattr(self.instance, "location", None)
        if loc is not None and loc.statut not in ("en_cours", "terminee"):
            raise serializers.ValidationError(
                _("Les dommages se notent au retour du véhicule (location en cours ou terminée)."))
        if self.instance is not None and "location" in data and data["location"] != self.instance.location:
            raise serializers.ValidationError({"location": _("La location d'un dommage ne peut pas être changée.")})
        pieces = data.get("montant_pieces", getattr(self.instance, "montant_pieces", 0)) or 0
        mo = data.get("montant_main_oeuvre", getattr(self.instance, "montant_main_oeuvre", 0)) or 0
        if not pieces and not mo:
            raise serializers.ValidationError(_("Indiquez le montant des pièces et/ou de la main-d'œuvre."))
        return data


class LocationSerializer(CompteBancaireMixin, VehiculeChampMixin, serializers.ModelSerializer):
    """Location entre particuliers ; calculs (jours, montant, km supplémentaires, caution à rendre), alertes
    et étapes possibles fournis par le serveur (location.py)."""
    statut_libelle = serializers.CharField(source="get_statut_display", read_only=True)
    etat = serializers.SerializerMethodField()
    vehicule_libelle = serializers.SerializerMethodField()
    dommages = serializers.SerializerMethodField()
    comptes_bancaires = {"loueur_compte": "loueur_bic"}

    class Meta:
        model = LocationParticulier
        fields = "__all__"
        read_only_fields = ["id", "statut", "created_at", "updated_at"]

    def get_etat(self, obj):
        from .. import location
        return location.etat(obj)

    def get_dommages(self, obj):
        return DommageLocationSerializer(obj.dommages.all(), many=True, context=self.context).data

    def get_vehicule_libelle(self, obj):
        v = obj.vehicule
        return " ".join(x for x in (v.marque, v.modele, v.immatriculation) if x)

    def validate_locataire_permis_pays(self, v):
        return valider_pays(v) if v else ""

    def validate(self, data):
        inst = self.instance
        if inst is not None and inst.statut in ("terminee", "annulee"):
            raise serializers.ValidationError(
                _("Cette location est terminée ou annulée : rouvrez-la pour la modifier."))
        val = lambda c: data[c] if c in data else getattr(inst, c, None)  # noqa: E731
        debut, fin = val("date_debut"), val("date_fin")
        if debut and fin and fin <= debut:
            raise serializers.ValidationError({"date_fin": _("La fin de la location doit être après le début.")})
        km_d, km_r = val("km_depart"), val("km_retour")
        if km_d is not None and km_r is not None and km_r < km_d:
            raise serializers.ValidationError(
                {"km_retour": _("Le kilométrage au retour est inférieur au kilométrage au départ.")})
        if inst is not None and "vehicule" in data and data["vehicule"] != inst.vehicule:
            raise serializers.ValidationError({"vehicule": _("Le véhicule d'une location ne peut pas être changé.")})
        # Caution : retenue ≤ caution, restitution après réception, motif de la retenue
        from types import SimpleNamespace
        from .. import location
        champs = ("caution", "caution_mode") + location.CHAMPS_CAUTION
        erreurs = location.erreurs_caution(SimpleNamespace(**{c: val(c) for c in champs}))
        if erreurs:
            raise serializers.ValidationError(erreurs)
        return self.valider_comptes(data)



class RevenuVTCSerializer(VehiculeChampMixin, serializers.ModelSerializer):
    """Revenus VTC d'une période et d'une plateforme ; net calculé si absent."""
    plateforme_libelle = serializers.CharField(source="get_plateforme_display", read_only=True)
    net_effectif = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = RevenuVTC
        fields = "__all__"
        read_only_fields = ["id", "created_at", "source", "reference"]

    def validate(self, data):
        debut = data.get("date_debut", getattr(self.instance, "date_debut", None))
        fin = data.get("date_fin", getattr(self.instance, "date_fin", None))
        if debut and fin and fin < debut:
            raise serializers.ValidationError({"date_fin": _("La fin de la période doit être après le début.")})
        return data
