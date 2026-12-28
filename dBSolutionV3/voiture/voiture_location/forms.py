from django import forms
from django.core.exceptions import ValidationError as DjangoValidationError
from django.utils.translation import gettext_lazy as _

from utilisateurs.models import Utilisateur
from voiture.voiture_exemplaire.models import VoitureExemplaire
from .models import DommageLocation, Location, Trackday
from client_particulier.models import ClientParticulier
from client_pilotage.models import ClientPilotage
from societe_cliente.models import SocieteCliente

# Rôles des vendeurs (statistiques et objectifs de ventes)
ROLES_VENDEUR = ("vendeur", "direction", "chef_atelier")

# Utilisateurs pouvant être choisis comme instructeur (rôles instructeur + option de la direction / des vendeurs)
from utilisateurs.models import ROLES_INSTRUCTEUR, q_instructeurs  # noqa: E402


NUMEROS_COURSE = [("", "—")] + [(n, n) for n in range(1, 201)]


def trackdays_societe(societe, courant=None):
    """Trackdays proposés : ceux de la société (les plus récents d'abord)."""
    qs = Trackday.objects.all()
    if societe is not None:
        qs = qs.filter(societe=societe)
    return qs.order_by("-date_debut")


def _config_trackday(form, societe, inclure_trackday=True):
    """Ajoute / configure les champs Trackday d'un formulaire de location."""
    if inclure_trackday and "trackday" in form.fields:
        form.fields["trackday"].queryset = trackdays_societe(societe)
        form.fields["trackday"].required = False
        form.fields["trackday"].help_text = _("Facultatif : rattache la location à un Trackday (ventes et rentabilité).")
    if "numero_course" in form.fields:
        form.fields["numero_course"] = forms.TypedChoiceField(
            choices=NUMEROS_COURSE, coerce=int, empty_value=None, required=False,
            label=_("Numéro de course"), help_text=_("Numéro affiché sur le véhicule (1 à 200)."),
        )


def appliquer_trackday(location, trackday):
    """Une location de Trackday se déroule sur le circuit et aux dates du Trackday."""
    if trackday is None:
        return
    location.type_location = "circuit"
    location.circuit = trackday.circuit
    location.route = None


# préfixe -> (modèle, champ de Location)
TYPES_CLIENT = {
    "client": (ClientParticulier, "client"),
    "societe": (SocieteCliente, "societe_cliente"),
    "pilotage": (ClientPilotage, "client_pilotage"),
}



def verifier_regles_location(form, societe, exclure_pk=None):
    """Règles de location : pas de double location du véhicule, respect des interdictions."""
    from .regles import conflits
    d = form.cleaned_data
    voiture, debut = d.get("voiture_exemplaire"), d.get("date_debut")
    if not voiture or not debut or form.has_error("date_fin") or form.has_error("heure_fin"):
        return
    for c in conflits(societe, voiture, debut, d.get("date_fin"), d.get("heure_debut"), d.get("heure_fin"),
                      exclure_pk=exclure_pk):
        form.add_error(None, c["message"])


class CautionPayeeMixin:
    """
    Caution en deux temps : le montant est encodé à la réservation (« caution demandée »), le paiement est
    enregistré quand le client paie (souvent le jour de la location) en cochant « Caution payée ».
    Non cochée : caution attendue (date vide).
    """
    def configurer_caution(self):
        if "caution_montant" not in self.fields:
            return
        self.fields["caution_montant"].label = _("Caution demandée (€)")
        self.fields["caution_montant"].help_text = _("Montant demandé au client. Vide ou 0 : pas de caution.")
        self.fields["caution_mode"].label = _("Mode de paiement de la caution")
        self.fields["caution_date"].label = _("Payée le")
        self.fields["caution_date"].help_text = _("Par défaut : le premier jour de la location.")
        payee = bool(self.instance.caution_date) if self.instance.pk else False
        self.fields["caution_payee"] = forms.BooleanField(
            label=_("Caution payée"), required=False, initial=payee,
            help_text=_("À cocher quand le client a payé la caution (par exemple le jour de la location)."))
        self.fields["caution_payee"].disabled = self.fields["caution_date"].disabled

    def nettoyer_caution(self, cleaned):
        if "caution_payee" not in self.fields or self.fields["caution_payee"].disabled:
            return
        if not cleaned.get("caution_montant"):
            cleaned["caution_date"] = None
            return
        if cleaned.get("caution_payee"):
            if not cleaned.get("caution_date"):
                from django.utils import timezone
                debut = cleaned.get("date_debut") or getattr(self.instance, "date_debut", None)
                cleaned["caution_date"] = min(debut, timezone.localdate()) if debut else timezone.localdate()
        else:
            cleaned["caution_date"] = None


class LocationForm(CautionPayeeMixin, forms.ModelForm):
    locataire = forms.ChoiceField(
        label=_("Client"),
        required=False,
    )
    deuxieme_pilote = forms.ChoiceField(
        label=_("Deuxième pilote"),
        required=False,
        help_text=_("Facultatif : client ou client pilotage qui partage le véhicule."),
    )

    class Meta:
        model = Location
        fields = (
            "voiture_exemplaire",
            "type_location",
            "circuit",
            "route",
            "date_debut",
            "date_fin",
            "heure_debut",
            "heure_fin",
            "nombre_tours",
            "kilometrage",
            "prix",
            "acompte",
            "montant_acompte",
            "date_acompte",
            "mode_acompte",
            "payee",
            "mode_solde",
            "caution_montant",
            "caution_mode",
            "caution_date",
            "remarques",
            "instructeur",
            "instructeur_heures",
            "instructeur_prix_heure",
            "prix_deuxieme_pilote",
            "prix_km_supplementaire",
            "carburant_inclus",
            "prix_carburant",
            "trackday",
            "numero_course",
        )
        widgets = {
            "date_debut": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "date_fin": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "heure_debut": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
            "heure_fin": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
            "nombre_tours": forms.NumberInput(attrs={"min": "1"}),
            "kilometrage": forms.NumberInput(attrs={"min": "0"}),
            "prix": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "montant_acompte": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "date_acompte": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "caution_montant": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "caution_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "remarques": forms.Textarea(attrs={"rows": 3}),
            "instructeur_heures": forms.NumberInput(attrs={"step": "0.25", "min": "0"}),
            "instructeur_prix_heure": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "prix_deuxieme_pilote": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "prix_km_supplementaire": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "prix_carburant": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)
        societe = getattr(self.user, "societe", None)

        # Véhicules triés par marque, puis modèle, puis immatriculation
        vehicules = (
            VoitureExemplaire.objects
            .select_related("voiture_marque", "voiture_modele")
            .order_by(
                "voiture_marque__nom_marque",
                "voiture_modele__nom_modele",
                "voiture_modele__nom_variante",
                "immatriculation",
            )
        )
        if societe is not None:
            vehicules = vehicules.filter(societe=societe)

        self.fields["voiture_exemplaire"].queryset = vehicules

        # Liste des clients : particuliers, sociétés clientes, clients pilotage
        def _filtre(qs):
            return qs.filter(societe=societe) if societe is not None else qs

        clients = _filtre(ClientParticulier.objects.all()).order_by("nom", "prenom")
        societes = _filtre(SocieteCliente.objects.all()).order_by("nom_societe_cliente")
        pilotes = (
            _filtre(ClientPilotage.objects.select_related("client_particulier"))
            .order_by("client_particulier__nom", "client_particulier__prenom")
        )
        self.fields["locataire"].choices = [
            ("", "---------"),
            (_("Clients"), [(f"client:{c.pk}", str(c)) for c in clients]),
            (_("Sociétés clientes"), [(f"societe:{c.pk}", str(c)) for c in societes]),
            (_("Clients pilotage"), [(f"pilotage:{c.pk}", str(c)) for c in pilotes]),
        ]

        # Deuxième pilote : clients particuliers et clients pilotage
        self.fields["deuxieme_pilote"].choices = [
            ("", "---------"),
            (_("Clients pilotage"), [(f"pilotage:{c.pk}", str(c)) for c in pilotes]),
            (_("Clients"), [(f"client:{c.pk}", str(c)) for c in clients]),
        ]
        if self.instance.deuxieme_client_pilotage_id:
            self.initial["deuxieme_pilote"] = f"pilotage:{self.instance.deuxieme_client_pilotage_id}"
        elif self.instance.deuxieme_client_id:
            self.initial["deuxieme_pilote"] = f"client:{self.instance.deuxieme_client_id}"

        # Valeur initiale en modification
        inst = self.instance
        if inst.client_pilotage_id:
            self.initial["locataire"] = f"pilotage:{inst.client_pilotage_id}"
        elif inst.societe_cliente_id:
            self.initial["locataire"] = f"societe:{inst.societe_cliente_id}"
        elif inst.client_id:
            self.initial["locataire"] = f"client:{inst.client_id}"

        # Vendeur : pas de choix dans le formulaire, c'est l'utilisateur connecté
        # (vendeur, direction…) qui est passé en paramètre (voir save)

        # Paiement : « Payée » seulement si la facture de la location est émise
        self.facture_emise = None if self.instance._state.adding else self.instance.facture_emise
        if self.facture_emise is None:
            self.fields["payee"].disabled = True
            self.fields["payee"].help_text = _("Disponible une fois la facture de la location émise.")
        else:
            self.fields["payee"].help_text = _("Facture %(numero)s") % {"numero": self.facture_emise.numero}

        # Instructeur : rôle instructeur (interne ou externe), ou direction / vendeur avec l'option instructeur
        instructeurs = Utilisateur.objects.filter(q_instructeurs(), is_active=True)
        if societe is not None:
            instructeurs = instructeurs.filter(societe=societe)
        if self.instance.instructeur_id:
            instructeurs = instructeurs | Utilisateur.objects.filter(pk=self.instance.instructeur_id)
        self.fields["instructeur"].queryset = instructeurs.distinct().order_by("nom", "prenom")
        self.fields["instructeur"].required = False
        self.fields["instructeur"].help_text = _("Facultatif : facturé en plus de la location, sans remise.")

        # Dernier prix à l'heure utilisé pour chaque instructeur (pré-remplissage)
        self.prix_instructeurs = {}
        derniers = (
            Location.objects.filter(instructeur__in=instructeurs, instructeur_prix_heure__isnull=False)
            .order_by("instructeur_id", "-date_debut", "-created_at")
            .values_list("instructeur_id", "instructeur_prix_heure")
        )
        for instructeur_id, prix_heure in derniers:
            self.prix_instructeurs.setdefault(str(instructeur_id), str(prix_heure))

        # Le prix de location est saisi TVAC
        self.fields["prix"].label = _("Prix TVAC (€)")
        self.fields["prix"].help_text = _("Prix de la location TVA comprise : la TVA est calculée au taux du pays de la société.")

        # Trackday et numéro de course
        _config_trackday(self, societe)

        # Caution clôturée (restituée / retenue) : montant, mode et date figés (page « Caution et dommages »)
        if not self.instance._state.adding and self.instance.caution_date_cloture:
            for champ in ("caution_montant", "caution_mode", "caution_date"):
                self.fields[champ].disabled = True
            self.fields["caution_montant"].help_text = _("Caution clôturée : rouvrez-la depuis la page Caution et dommages pour la modifier.")

        self.configurer_caution()

        # Ordre d'affichage : le client juste après le véhicule
        self.order_fields(["voiture_exemplaire", "locataire"])

    def clean(self):
        cleaned = super().clean()
        self.nettoyer_caution(cleaned)
        trackday = cleaned.get("trackday")
        if trackday is not None:
            cleaned["type_location"] = "circuit"
            cleaned["circuit"] = trackday.circuit
            cleaned["route"] = None
            for champ in ("circuit", "type_location", "route"):
                self.errors.pop(champ, None)
        societe = self.instance.societe if self.instance.societe_id else getattr(self.user, "societe", None)
        verifier_regles_location(self, societe, exclure_pk=self.instance.pk if not self.instance._state.adding else None)
        return cleaned

    def clean_locataire(self):
        valeur = self.cleaned_data.get("locataire")
        if not valeur:
            return None
        prefixe, _sep, pk = valeur.partition(":")
        if prefixe not in TYPES_CLIENT:
            raise forms.ValidationError(_("Client invalide."))
        modele, champ = TYPES_CLIENT[prefixe]
        try:
            return champ, modele.objects.get(pk=pk)
        except (modele.DoesNotExist, ValueError, DjangoValidationError):
            raise forms.ValidationError(_("Client introuvable."))

    def clean_deuxieme_pilote(self):
        valeur = self.cleaned_data.get("deuxieme_pilote")
        if not valeur:
            return None
        prefixe, _sep, pk = valeur.partition(":")
        if prefixe not in ("client", "pilotage"):
            raise forms.ValidationError(_("Client invalide."))
        modele, champ = TYPES_CLIENT[prefixe]
        try:
            return prefixe, modele.objects.get(pk=pk)
        except (modele.DoesNotExist, ValueError, DjangoValidationError):
            raise forms.ValidationError(_("Client introuvable."))

    def _post_clean(self):
        # Deuxième pilote
        deuxieme = self.cleaned_data.get("deuxieme_pilote") if hasattr(self, "cleaned_data") else None
        self.instance.deuxieme_client = None
        self.instance.deuxieme_client_pilotage = None
        if deuxieme:
            prefixe, obj = deuxieme
            if prefixe == "pilotage":
                self.instance.deuxieme_client_pilotage = obj
            else:
                self.instance.deuxieme_client = obj
        # Affecte le bon champ client avant la validation du modèle
        choix = self.cleaned_data.get("locataire") if hasattr(self, "cleaned_data") else None
        self.instance.client = None
        self.instance.societe_cliente = None
        self.instance.client_pilotage = None
        if choix:
            champ, obj = choix
            setattr(self.instance, champ, obj)
        super()._post_clean()

    def save(self, commit=True):
        instance = super().save(commit=False)
        if self.user is not None and not instance.societe_id:
            instance.societe = self.user.societe
        if self.user is not None and not instance.vendeur_id:
            # Le vendeur est l'utilisateur connecté (une location existante garde son vendeur)
            instance.vendeur = self.user
        if commit:
            instance.save()
        return instance



class LocationVehiculeSupForm(forms.ModelForm):
    """
    Véhicule supplémentaire loué au même client (création multiple) :
    chaque véhicule a son propre lieu, ses dates, ses tours, son kilométrage et son prix.
    Le client, le vendeur et les remarques sont repris de la location principale.
    """

    class Meta:
        model = Location
        fields = (
            "voiture_exemplaire",
            "type_location",
            "circuit",
            "route",
            "date_debut",
            "date_fin",
            "heure_debut",
            "heure_fin",
            "nombre_tours",
            "kilometrage",
            "prix",
            "numero_course",
        )
        widgets = {
            "date_debut": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "date_fin": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "heure_debut": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
            "heure_fin": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
            "nombre_tours": forms.NumberInput(attrs={"min": "1"}),
            "kilometrage": forms.NumberInput(attrs={"min": "0"}),
            "prix": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }

    def __init__(self, *args, vehicules=None, societe=None, trackday=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.societe = societe
        # Trackday de la location principale : appliqué avant la validation du modèle
        self.trackday = trackday
        if trackday is not None:
            self.instance.trackday = trackday
        if vehicules is not None:
            self.fields["voiture_exemplaire"].queryset = vehicules
        self.fields["prix"].label = _("Prix TVAC (€)")
        _config_trackday(self, societe, inclure_trackday=False)

    def clean(self):
        cleaned = super().clean()
        if self.trackday is not None:
            cleaned["type_location"] = "circuit"
            cleaned["circuit"] = self.trackday.circuit
            cleaned["route"] = None
            for champ in ("circuit", "type_location", "route"):
                self.errors.pop(champ, None)
        if self.societe is not None:
            verifier_regles_location(self, self.societe)
        return cleaned


# =====================================================================
# BOX EN PIT LANE (un ou plusieurs par location)
# =====================================================================
from .models import LocationBox  # noqa: E402

_C_BOX = "input block w-full border rounded px-3 py-2 bg-white"


class LocationBoxForm(forms.ModelForm):
    class Meta:
        model = LocationBox
        fields = ["numero", "pit_lane", "quantite", "prix_unitaire"]
        widgets = {
            "numero": forms.NumberInput(attrs={"class": _C_BOX, "min": "1", "max": "200", "placeholder": "1 – 200"}),
            "pit_lane": forms.Select(attrs={"class": _C_BOX}),
            "quantite": forms.NumberInput(attrs={"class": _C_BOX, "min": "1"}),
            "prix_unitaire": forms.NumberInput(attrs={"class": _C_BOX, "min": "0", "step": "0.01"}),
        }


class BaseLocationBoxFormSet(forms.BaseInlineFormSet):
    # Nombre de box disponibles (Trackday) ; None = 1 à 100
    limite_box = None

    def clean(self):
        super().clean()
        vus = set()
        limite = self.limite_box
        for f in self.forms:
            if not hasattr(f, "cleaned_data") or not f.cleaned_data or f.cleaned_data.get("DELETE"):
                continue
            cle = (f.cleaned_data.get("pit_lane"), f.cleaned_data.get("numero"))
            if None in cle:
                continue
            if cle in vus:
                f.add_error("numero", _("Ce box est déjà dans la liste."))
            vus.add(cle)
            if limite is not None and cle[1] > limite:
                f.add_error("numero", _("Le Trackday ne compte que %(n)s box (1 à %(n)s).") % {"n": limite})


LocationBoxFormSet = forms.inlineformset_factory(
    Location, LocationBox, form=LocationBoxForm, formset=BaseLocationBoxFormSet,
    extra=0, can_delete=True,
)


# =====================================================================
# OPTIONS MATÉRIEL (caméra, Video VBOX, boîtier chrono, casque radio…)
# =====================================================================
from .models import LocationOption  # noqa: E402


class LocationOptionForm(forms.ModelForm):
    class Meta:
        model = LocationOption
        fields = ["type_option", "modele", "numero_appareil", "quantite", "prix_unitaire", "valeur_remplacement",
                  "rendu", "remarque"]
        widgets = {
            "type_option": forms.Select(attrs={"class": _C_BOX}),
            "modele": forms.TextInput(attrs={"class": _C_BOX, "autocomplete": "off"}),
            "numero_appareil": forms.TextInput(attrs={"class": _C_BOX}),
            "quantite": forms.NumberInput(attrs={"class": _C_BOX, "min": "1"}),
            "prix_unitaire": forms.NumberInput(attrs={"class": _C_BOX, "min": "0", "step": "0.01"}),
            "valeur_remplacement": forms.NumberInput(attrs={"class": _C_BOX, "min": "0", "step": "0.01"}),
            "rendu": forms.CheckboxInput(attrs={"class": "form-checkbox h-5 w-5 text-green-600"}),
            "remarque": forms.TextInput(attrs={"class": _C_BOX}),
        }

    def has_changed(self):
        # Une ligne ajoutée (même laissée aux valeurs par défaut, ex. caméra offerte) est enregistrée
        if not self.instance.pk and self.is_bound and self.add_prefix("type_option") in self.data:
            return True
        return super().has_changed()


LocationOptionFormSet = forms.inlineformset_factory(
    Location, LocationOption, form=LocationOptionForm, extra=0, can_delete=True,
)


# =====================================================================
# INTERDICTIONS DE LOCATION
# =====================================================================
from .models import InterdictionLocation  # noqa: E402


class InterdictionLocationForm(forms.ModelForm):
    jours = forms.MultipleChoiceField(
        label=_("Jours de la semaine"), required=False, choices=InterdictionLocation.JOURS,
        widget=forms.CheckboxSelectMultiple, help_text=_("Aucun jour coché : tous les jours de la période."),
    )

    class Meta:
        model = InterdictionLocation
        fields = ["voiture_exemplaire", "date_debut", "date_fin", "heure_debut", "heure_fin", "motif", "description", "actif"]
        widgets = {
            "date_debut": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "date_fin": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "heure_debut": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
            "heure_fin": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
        }

    def __init__(self, *args, societe=None, **kwargs):
        super().__init__(*args, **kwargs)
        vehicules = VoitureExemplaire.objects.select_related("voiture_marque", "voiture_modele").order_by(
            "voiture_marque__nom_marque", "voiture_modele__nom_modele", "immatriculation")
        if societe is not None:
            vehicules = vehicules.filter(societe=societe)
        self.fields["voiture_exemplaire"].queryset = vehicules
        self.fields["voiture_exemplaire"].required = False
        self.fields["voiture_exemplaire"].empty_label = _("Tous les véhicules")
        self.initial.setdefault("jours", self.instance.jours_liste and [str(j) for j in self.instance.jours_liste])
        self.order_fields(["voiture_exemplaire", "date_debut", "date_fin", "heure_debut", "heure_fin", "jours",
                           "motif", "description", "actif"])

    def save(self, commit=True):
        obj = super().save(commit=False)
        obj.jours_semaine = ",".join(sorted(self.cleaned_data.get("jours") or []))
        if commit:
            obj.save()
        return obj


# =====================================================================
# TRACKDAY
# =====================================================================
from .models import TrackdayCout  # noqa: E402

_C_TD = "input block w-full border rounded px-3 py-2 bg-white"


class TrackdayForm(forms.ModelForm):
    class Meta:
        model = Trackday
        fields = ["nom", "circuit", "date_debut", "date_fin", "organisateur", "nombre_box", "places_vehicules",
                  "pit_orientation", "pit_numerotation", "sens_circuit", "remarques"]
        widgets = {
            "nom": forms.TextInput(attrs={"class": _C_TD}),
            "circuit": forms.Select(attrs={"class": _C_TD}),
            "date_debut": forms.DateInput(attrs={"type": "date", "class": _C_TD}, format="%Y-%m-%d"),
            "date_fin": forms.DateInput(attrs={"type": "date", "class": _C_TD}, format="%Y-%m-%d"),
            "organisateur": forms.TextInput(attrs={"class": _C_TD}),
            "nombre_box": forms.NumberInput(attrs={"class": _C_TD, "min": "0", "max": "200"}),
            "places_vehicules": forms.NumberInput(attrs={"class": _C_TD, "min": "1", "max": "200"}),
            "pit_orientation": forms.Select(attrs={"class": _C_TD}),
            "pit_numerotation": forms.Select(attrs={"class": _C_TD}),
            "sens_circuit": forms.Select(attrs={"class": _C_TD}),
            "remarques": forms.Textarea(attrs={"class": _C_TD, "rows": 3}),
        }

    def clean_nombre_box(self):
        n = self.cleaned_data.get("nombre_box") or 0
        if self.instance.pk:
            from .models import LocationBox
            plus_haut = (LocationBox.objects.filter(location__trackday=self.instance)
                         .order_by("-numero").values_list("numero", flat=True).first())
            if plus_haut and plus_haut > n:
                raise forms.ValidationError(
                    _("Le box n° %(b)s est déjà attribué : indiquez au moins %(b)s box.") % {"b": plus_haut})
            from .models import BoxPitLane
            occupe = (BoxPitLane.objects.filter(trackday=self.instance, numero__gt=n)
                      .order_by("-numero").values_list("numero", flat=True).first())
            if occupe:
                raise forms.ValidationError(
                    _("Le box n° %(b)s de la pit lane est occupé : libérez-le ou indiquez au moins %(b)s box.")
                    % {"b": occupe})
        return n


class TrackdayCoutForm(forms.ModelForm):
    class Meta:
        model = TrackdayCout
        fields = ["categorie", "libelle", "fournisseur", "montant_htva"]
        widgets = {
            "categorie": forms.Select(attrs={"class": _C_TD}),
            "libelle": forms.TextInput(attrs={"class": _C_TD}),
            "fournisseur": forms.TextInput(attrs={"class": _C_TD}),
            "montant_htva": forms.NumberInput(attrs={"class": _C_TD + " montant-cout", "min": "0", "step": "0.01"}),
        }


TrackdayCoutFormSet = forms.inlineformset_factory(
    Trackday, TrackdayCout, form=TrackdayCoutForm, extra=0, can_delete=True,
)


# -----------------------------
# Caution et dommages
# -----------------------------
class CautionReceptionForm(CautionPayeeMixin, forms.ModelForm):
    """Caution : montant demandé, puis paiement (case « Caution payée », mode et date)."""

    class Meta:
        model = Location
        fields = ("caution_montant", "caution_mode", "caution_date")
        widgets = {
            "caution_montant": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "caution_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.configurer_caution()

    def clean(self):
        cleaned = super().clean()
        self.nettoyer_caution(cleaned)
        return cleaned


class CautionClotureForm(forms.ModelForm):
    """Clôture de la caution : restitution totale, ou retenue (encaissement) pour couvrir les réparations."""

    class Meta:
        model = Location
        fields = ("caution_retenue", "caution_motif", "caution_date_cloture", "caution_mode_restitution",
                  "dommages_soumis_tva")
        widgets = {
            "caution_retenue": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "caution_date_cloture": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "caution_motif": forms.Textarea(attrs={"rows": 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["caution_date_cloture"].required = True
        self.fields["caution_retenue"].required = False

    def clean_caution_retenue(self):
        return self.cleaned_data.get("caution_retenue") or 0

    def clean(self):
        cleaned = super().clean()
        retenue = cleaned.get("caution_retenue") or 0
        if retenue and not (cleaned.get("caution_motif") or "").strip():
            self.add_error("caution_motif", _("Indiquez le motif de la retenue (km supplémentaires, dommages…)."))
        # La caution n'est rendue qu'une fois tout payé (location, km supplémentaires, dommages) et
        # avec la carrosserie et le bruit moteur au vert au retour
        raisons = self.instance.blocages_restitution(retenue)
        if raisons:
            raise forms.ValidationError([_("Caution pas encore restituable :")] + raisons)
        return cleaned


class DommageLocationForm(forms.ModelForm):
    class Meta:
        model = DommageLocation
        fields = ("date_constat", "categorie", "description", "montant_pieces", "montant_main_oeuvre",
                  "reference_devis", "photo")
        widgets = {
            "date_constat": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "montant_pieces": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "montant_main_oeuvre": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }

    def clean(self):
        cleaned = super().clean()
        if not (cleaned.get("montant_pieces") or 0) and not (cleaned.get("montant_main_oeuvre") or 0):
            raise forms.ValidationError(_("Indiquez le montant des pièces et/ou de la main-d'œuvre."))
        return cleaned


from .models import PlanTarifaire  # noqa: E402


class PlanTarifaireForm(forms.ModelForm):
    class Meta:
        model = PlanTarifaire
        fields = ["voiture_exemplaire", "voiture_modele", "circuit", "nombre_tours", "kilometrage", "prix", "caution",
                  "actif"]
        widgets = {
            "nombre_tours": forms.NumberInput(attrs={"min": "1"}),
            "kilometrage": forms.NumberInput(attrs={"min": "1"}),
            "prix": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "caution": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }

    def __init__(self, *args, societe=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.societe = societe
        if societe is not None:
            self.instance.societe = societe
        vehicules = VoitureExemplaire.objects.select_related("voiture_marque", "voiture_modele").order_by(
            "voiture_marque__nom_marque", "voiture_modele__nom_modele", "immatriculation")
        if societe is not None:
            vehicules = vehicules.filter(societe=societe)
        self.fields["voiture_exemplaire"].queryset = vehicules
        self.fields["voiture_exemplaire"].empty_label = _("— Tous les véhicules du modèle choisi ci-dessous —")
        # Modèles (génération, phase, variante) des véhicules de la société
        from voiture.voiture_modele.models import VoitureModele
        self.fields["voiture_modele"].queryset = (
            VoitureModele.objects.filter(pk__in=vehicules.values("voiture_modele_id"))
            .select_related("voiture_marque").order_by("voiture_marque__nom_marque", "nom_modele", "generation",
                                                       "phase", "nom_variante"))
        self.fields["voiture_modele"].label_from_instance = lambda m: f"{m.voiture_marque.nom_marque} {m}"
