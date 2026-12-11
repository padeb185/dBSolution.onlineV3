from django import forms
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from voiture.voiture_freins_av.models import VoitureFreinsAV

class SelectModelesParMarque(forms.SelectMultiple):
    """Modèles équipés : chaque option porte data-marque (filtre « Constructeur » du formulaire)."""

    def create_option(self, name, value, label, selected, index, subindex=None, attrs=None):
        option = super().create_option(name, value, label, selected, index, subindex, attrs)
        instance = getattr(value, "instance", None)
        if instance is not None:
            option["attrs"]["data-marque"] = str(instance.voiture_marque_id)
        return option


class ModelesEquipesMixin:
    """
    Champ « Constructeur » (filtre, non enregistré) et liste des modèles équipés
    (marque, modèle, génération, phase, variante) : un système équipe plusieurs modèles.
    """
    ORDRE_DEBUT = ["designation", "type_frein", "fabricants", "constructeur", "voitures_modeles"]

    def configurer_modeles(self):
        from voiture.voiture_marque.models import VoitureMarque
        from voiture.voiture_modele.models import VoitureModele
        self.fields["constructeur"] = forms.ModelChoiceField(
            label=_("Constructeur"), queryset=VoitureMarque.objects.all().order_by("nom_marque")
            if hasattr(VoitureMarque, "nom_marque") else VoitureMarque.objects.all(),
            required=False, help_text=_("Filtre la liste des modèles ci-dessous."),
        )
        champ = self.fields["voitures_modeles"]
        champ.queryset = VoitureModele.objects.select_related("voiture_marque").order_by(
            "voiture_marque__nom_marque" if hasattr(VoitureMarque, "nom_marque") else "voiture_marque",
            "nom_modele", "generation", "phase", "nom_variante")
        champ.label_from_instance = lambda m: f"{m.voiture_marque} {m}"
        champ.widget = SelectModelesParMarque(attrs={"size": 10, "class": "input", "data-modeles-equipes": "1"})
        champ.widget.choices = champ.choices
        champ.help_text = _("Ctrl / Cmd + clic pour en choisir plusieurs. Un même système peut équiper plusieurs modèles.")
        if "fabricants" in self.fields:
            fab = self.fields["fabricants"]
            fab.queryset = VoitureMarque.objects.all().order_by("nom_marque")
            fab.widget = forms.SelectMultiple(attrs={"size": 6, "class": "input"})
            fab.widget.choices = fab.choices
            fab.help_text = _("Un ou plusieurs constructeurs automobiles (Ctrl / Cmd + clic). "
                              "Les marques des modèles équipés sont ajoutées automatiquement.")
        ordre = self.ORDRE_DEBUT + [n for n in self.fields if n not in self.ORDRE_DEBUT]
        self.order_fields(ordre)
        if self.instance.pk:
            premier = self.instance.voitures_modeles.select_related("voiture_marque").first()
            if premier:
                self.fields["constructeur"].initial = premier.voiture_marque_id

    def _save_m2m(self):
        super()._save_m2m()
        # Fabricants complétés par les marques des modèles équipés
        from voiture.voiture_freins_av.fabricants import completer_fabricants
        completer_fabricants(self.instance)


class VoitureFreinsAVForm(ModelesEquipesMixin, forms.ModelForm):
    # Saisie libre (virgule acceptée : 24,4) convertie en nombre dans clean_epaisseur_min_disque_av
    epaisseur_min_disque_av = forms.CharField(
        label=_("Épaisseur minimum des disques avant (mm)"), required=False,
        widget=forms.TextInput(attrs={"class": "border rounded px-3 py-2 w-full text-sm", "placeholder": _("Ex : 24,4")}),
    )

    class Meta:
        model = VoitureFreinsAV

        # Freins à disques uniquement : les tambours ont leur propre fiche (voiture_freins_tambours)
        exclude = [
            "voitures_exemplaires",
            "societe",
            "type_frein",
            "diametre_tambour",
            "diametre_max_tambour",
            "epaisseur_garnitures",
            "epaisseur_min_garnitures",
        ]

        labels = {
            "marque_disques_av": _("Marque des disques avant"),
            "numero_oem_disques_av": _("Numéro OEM des disques avant"),
            "marque_plaquettes_av": _("Marque des plaquettes avant"),
            "numero_oem_plaquettes_av": _("Numéro OEM des plaquettes avant"),
            "frein_av_matiere": _("Matière des disques avant"),
            "type_disques_av": _("Type de disque avant"),
            "taille_disque_av": _("Diamètre des disques avant (mm)"),
            "epaisseur_disque_av": _("Épaisseur des disques avant (mm)"),
            "epaisseur_min_disque_av": _("Épaisseur minimum des disques avant (mm)"),
            "plaquette_av_matiere": _("Matière des plaquettes avant"),
            "plaquettes_av": _("Épaisseur des plaquettes avant (mm)"),
            "remarques": _("Remarques"),
        }

        widgets = {
            "marque_disques_av": forms.TextInput(attrs={
                "class": "border rounded px-3 py-2 w-full text-sm",
                "placeholder": _("Ex : Brembo")
            }),

            "numero_oem_disques_av": forms.TextInput(attrs={
                "class": "border rounded px-3 py-2 w-full text-sm",
                "placeholder": _("Référence OEM disque")
            }),

            "marque_plaquettes_av": forms.TextInput(attrs={
                "class": "border rounded px-3 py-2 w-full text-sm",
                "placeholder": _("Ex : Bosch")
            }),

            "numero_oem_plaquettes_av": forms.TextInput(attrs={
                "class": "border rounded px-3 py-2 w-full text-sm",
                "placeholder": _("Référence OEM plaquette")
            }),

            "frein_av_matiere": forms.Select(attrs={
                "class": "border rounded px-3 py-2 w-full text-sm"
            }),

            "type_disques_av": forms.Select(attrs={
                "class": "border rounded px-3 py-2 w-full text-sm"
            }),

            "taille_disque_av": forms.NumberInput(attrs={
                "class": "border rounded px-3 py-2 w-full text-sm",
                "placeholder": _("Ex : 288"),
                "step": "0.1",
                "min": "0"
            }),

            "epaisseur_disque_av": forms.NumberInput(attrs={
                "class": "border rounded px-3 py-2 w-full text-sm",
                "placeholder": _("Ex : 25"),
                "step": "0.1",
                "min": "0"
            }),

            "epaisseur_min_disque_av": forms.TextInput(attrs={
                "class": "border rounded px-3 py-2 w-full text-sm",
                "placeholder": _("Ex : 24,4")
            }),

            "plaquette_av_matiere": forms.Select(attrs={
                "class": "border rounded px-3 py-2 w-full text-sm"
            }),

            "plaquettes_av": forms.NumberInput(attrs={
                "class": "border rounded px-3 py-2 w-full text-sm",
                "placeholder": _("Ex : 10"),
                "step": "0.1",
                "min": "0"
            }),

            "remarques": forms.Textarea(attrs={
                "class": "border rounded px-3 py-2 w-full text-sm",
                "rows": 4,
                "placeholder": _("Ajoutez des remarques...")
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.configurer_modeles()
        for nom, exemple in (("nombre_trous", "5"), ("entraxe", "120"), ("alesage", "72,6")):
            if nom in self.fields:
                self.fields[nom].widget.attrs.update({
                    "class": "border rounded px-3 py-2 w-full text-sm", "placeholder": _("Ex : ") + exemple,
                })

    def clean_epaisseur_min_disque_av(self):
        valeur = self.cleaned_data.get("epaisseur_min_disque_av")
        if valeur in (None, ""):
            return None
        if valeur:
            try:
                # transforme 24,4 → 24.4
                valeur = float(str(valeur).replace(",", "."))
            except ValueError:
                raise ValidationError(
                    _("Veuillez entrer un nombre valide.")
                )

        return valeur
