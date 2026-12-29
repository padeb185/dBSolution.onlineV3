from django import forms
from django.utils.translation import gettext_lazy as _

from .models import ContratRemplacement, Tarification

DT = {"type": "datetime-local"}


class ContratForm(forms.ModelForm):
    """Départ du véhicule : client existant (particulier ou société) ou nouveau client, état, prix et caution."""

    CHOIX_CLIENT = [("particulier", _("Client particulier existant")), ("societe", _("Société cliente existante")),
                    ("nouveau", _("Nouveau client"))]
    type_client = forms.ChoiceField(label=_("Client"), choices=CHOIX_CLIENT, initial="particulier",
                                    widget=forms.RadioSelect)
    nouveau_prenom = forms.CharField(label=_("Prénom"), max_length=50, required=False)
    nouveau_nom = forms.CharField(label=_("Nom"), max_length=50, required=False)
    nouveau_telephone = forms.CharField(label=_("Téléphone"), max_length=30, required=False)
    nouveau_email = forms.EmailField(label=_("E-mail"), required=False)

    class Meta:
        model = ContratRemplacement
        fields = ["vehicule", "client_particulier", "societe_cliente", "conducteur", "numero_permis",
                  "vehicule_client", "motif", "date_depart", "date_retour_prevue", "km_depart", "carburant_depart",
                  "etat_depart", "tarification", "prix_forfait_tvac", "prix_km_tvac", "km_inclus",
                  "caution_montant", "caution_mode", "caution_date", "conditions", "remarques"]
        widgets = {
            "date_depart": forms.DateTimeInput(attrs=DT, format="%Y-%m-%dT%H:%M"),
            "date_retour_prevue": forms.DateTimeInput(attrs=DT, format="%Y-%m-%dT%H:%M"),
            "caution_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "etat_depart": forms.Textarea(attrs={"rows": 3}),
            "conditions": forms.Textarea(attrs={"rows": 6}),
            "remarques": forms.Textarea(attrs={"rows": 2}),
            "prix_forfait_tvac": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "prix_km_tvac": forms.NumberInput(attrs={"step": "0.001", "min": "0"}),
            "caution_montant": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }

    def __init__(self, *args, societe=None, **kwargs):
        super().__init__(*args, **kwargs)
        from client_particulier.models import ClientParticulier
        from societe_cliente.models import SocieteCliente
        from voiture.voiture_exemplaire.models import VoitureExemplaire
        self.societe = societe
        if societe is not None:
            self.instance.societe = societe
        self.fields["vehicule"].queryset = (VoitureExemplaire.objects.filter(societe=societe)
                                            .select_related("voiture_marque", "voiture_modele")
                                            .order_by("voiture_marque__nom_marque", "immatriculation"))
        self.fields["client_particulier"].queryset = ClientParticulier.objects.filter(societe=societe).order_by("nom", "prenom")
        self.fields["societe_cliente"].queryset = SocieteCliente.objects.filter(societe=societe)
        self.fields["date_depart"].input_formats = ["%Y-%m-%dT%H:%M"]
        self.fields["date_retour_prevue"].input_formats = ["%Y-%m-%dT%H:%M"]
        if self.instance.pk:
            self.initial["type_client"] = "societe" if self.instance.societe_cliente_id else "particulier"
        if not self.instance.pk and not self.initial.get("conditions"):
            from .models import CONDITIONS_DEFAUT
            self.initial["conditions"] = str(CONDITIONS_DEFAUT)

    def clean(self):
        cd = super().clean()
        t = cd.get("type_client")
        if t == "nouveau":
            if not cd.get("nouveau_nom"):
                self.add_error("nouveau_nom", _("Indiquez le nom du nouveau client."))
            cd["client_particulier"] = None
            cd["societe_cliente"] = None
        elif t == "societe":
            cd["client_particulier"] = None
            if not cd.get("societe_cliente"):
                self.add_error("societe_cliente", _("Choisissez la société cliente."))
        else:
            cd["societe_cliente"] = None
            if not cd.get("client_particulier"):
                self.add_error("client_particulier", _("Choisissez le client."))
        if cd.get("tarification") != Tarification.FORFAIT:
            cd["prix_forfait_tvac"] = None
        if cd.get("tarification") != Tarification.KILOMETRE:
            cd["prix_km_tvac"] = None
            cd["km_inclus"] = 0
        return cd

    def _post_clean(self):
        # Nouveau client : créé avant la validation du modèle (qui exige un client)
        if self.cleaned_data.get("type_client") == "nouveau" and not self.errors and not self.instance.client_particulier_id:
            from client_particulier.models import ClientParticulier
            cd = self.cleaned_data
            self._nouveau_client = ClientParticulier(
                societe=self.societe, prenom=cd.get("nouveau_prenom") or "", nom=cd["nouveau_nom"],
                numero_telephone=cd.get("nouveau_telephone") or None, email=cd.get("nouveau_email") or None,
                numero_permis=cd.get("numero_permis") or None)
            self.instance._client_nouveau = True       # le client sera créé à l'enregistrement
        super()._post_clean()

    def save(self, commit=True):
        nouveau = getattr(self, "_nouveau_client", None)
        if nouveau is not None and nouveau.pk is None:
            nouveau.save()
            self.instance.client_particulier = nouveau
        return super().save(commit)


class RetourForm(forms.ModelForm):
    """Retour du véhicule : kilométrage, carburant, état, dommages et caution."""

    class Meta:
        model = ContratRemplacement
        fields = ["date_retour", "km_retour", "carburant_retour", "etat_retour", "dommages", "frais_dommages_tvac",
                  "caution_retenue", "caution_restituee_le", "remarques"]
        widgets = {
            "date_retour": forms.DateTimeInput(attrs=DT, format="%Y-%m-%dT%H:%M"),
            "caution_restituee_le": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "etat_retour": forms.Textarea(attrs={"rows": 3}),
            "dommages": forms.Textarea(attrs={"rows": 3}),
            "remarques": forms.Textarea(attrs={"rows": 2}),
            "frais_dommages_tvac": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "caution_retenue": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from django.utils import timezone
        self.fields["date_retour"].input_formats = ["%Y-%m-%dT%H:%M"]
        for f in ("date_retour", "km_retour", "carburant_retour"):
            self.fields[f].required = True
        self.initial.setdefault("date_retour", timezone.localtime().strftime("%Y-%m-%dT%H:%M"))
        self.initial.setdefault("caution_restituee_le", timezone.localdate())
        if not self.instance.a_caution:
            del self.fields["caution_retenue"]
            del self.fields["caution_restituee_le"]
