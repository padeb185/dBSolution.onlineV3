from django import forms
from django.db.models.functions import Lower
from django.utils.translation import gettext_lazy as _

from voiture.voiture_modele.models import VoitureModele

from voiture.voiture_marque.models import VoitureMarque

from .models import FabricantJante, NombreFixations, TypeFixation, VoitureJante

CLASSE = "border rounded px-3 py-2 w-full"

# Champs arrière recopiés de l'avant quand « Mêmes dimensions » est coché
PAIRES_AV_AR = [
    ("diametre_av", "diametre_ar"),
    ("largeur_av", "largeur_ar"),
    ("profil", "profil_ar"),
    ("deport_av", "deport_ar"),
    ("reference", "reference_ar"),
    ("poids_kg", "poids_ar_kg"),
    ("pneu_av", "pneu_ar"),
]

# Sections du formulaire (ordre d'affichage)
SECTIONS = [
    (_("Identification"), "jante-identification", ["fabricant", "nom_modele", "origine", "competition"]),
    (_("Marque du véhicule"), "jante-marque", ["marque_constructeur"]),
    (_("Construction"), "jante-construction", ["matiere", "construction", "finition"]),
    (_("Fixation"), "jante-fixation", ["nombre_fixations", "entraxe_mm", "alesage_mm", "type_fixation", "filetage",
                                       "couple_serrage_nm"]),
    (_("Jante avant"), "jante-avant", ["diametre_av", "largeur_av", "profil", "deport_av", "pneu_av", "reference", "poids_kg"]),
    (_("Jante arrière"), "jante-arriere", ["diametre_ar", "largeur_ar", "profil_ar", "deport_ar", "pneu_ar", "reference_ar",
                                           "poids_ar_kg"]),
    (_("Modèles correspondants"), "jante-modeles", ["voitures_modeles"]),
    (_("Caractéristiques"), "jante-caracteristiques", ["charge_max_kg", "quantite"]),
    (_("Achat"), "jante-achat", ["prix_achat", "date_achat", "remarques"]),
]


class VoitureJanteForm(forms.ModelForm):
    meme_dimension = forms.BooleanField(
        required=False,
        initial=True,
        label=_("Mêmes dimensions à l'avant et à l'arrière"),
    )

    class Meta:
        model = VoitureJante
        exclude = ["societe", "voitures_exemplaires", "source"]
        widgets = {
            "date_achat": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "remarques": forms.Textarea(attrs={"rows": 3}),
            "nom_modele": forms.TextInput(attrs={"placeholder": "LM, Ultraleggera, TE37…"}),
            "entraxe_mm": forms.NumberInput(attrs={"step": "0.1", "placeholder": "105"}),
            "alesage_mm": forms.NumberInput(attrs={"step": "0.1", "placeholder": "56.6"}),
            "largeur_av": forms.NumberInput(attrs={"step": "0.5"}),
            "largeur_ar": forms.NumberInput(attrs={"step": "0.5"}),
            "poids_kg": forms.NumberInput(attrs={"step": "0.01"}),
            "poids_ar_kg": forms.NumberInput(attrs={"step": "0.01"}),
            "prix_achat": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "filetage": forms.TextInput(attrs={"placeholder": "M14 x 1,5"}),
            "pneu_av": forms.TextInput(attrs={"placeholder": "205/55 R16 91V"}),
            "pneu_ar": forms.TextInput(attrs={"placeholder": "225/45 R17 91W"}),
        }

    voitures_modeles = forms.ModelMultipleChoiceField(
        queryset=VoitureModele.objects.all(), required=False, widget=forms.MultipleHiddenInput,
        label=_("Modèles correspondants"),
    )

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)
        # Marques de voiture du tenant, par ordre alphabétique (volet affiché si fabricant = constructeur)
        marques = VoitureMarque.objects.all()
        societe = getattr(user, "societe", None)
        if societe is not None:
            marques = marques.filter(societe=societe)
        self.fields["marque_constructeur"].queryset = marques.order_by(Lower("nom_marque"))
        self.fields["marque_constructeur"].empty_label = _("— Choisir la marque —")
        self.fields["type_fixation"].choices = [("", _("— Non précisé —"))] + list(TypeFixation.choices)
        self.fields["deport_av"].required = True
        for name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.setdefault("class", "h-5 w-5")
            else:
                field.widget.attrs["class"] = CLASSE
        if self.instance.pk:
            inst = self.instance
            self.fields["meme_dimension"].initial = all(
                getattr(inst, av) == getattr(inst, ar) for av, ar in PAIRES_AV_AR
            )

    @property
    def modeles_selectionnes(self):
        """Modèles déjà choisis (formulaire renvoyé ou jante existante), pour l'affichage."""
        if self.is_bound:
            ids = [v for v in self.data.getlist("voitures_modeles") if v]
            try:
                qs = VoitureModele.objects.filter(id__in=ids)
            except (ValueError, TypeError):
                return []
        elif not self.instance._state.adding:
            qs = self.instance.voitures_modeles.all()
        else:
            return []
        return list(qs.select_related("voiture_marque").order_by("voiture_marque__nom_marque", "nom_modele",
                                                                 "generation", "annee_debut", "nom_variante"))

    @property
    def sections(self):
        return [
            {"titre": titre, "id": ident, "champs": [self[n] for n in noms if n in self.fields]}
            for titre, ident, noms in SECTIONS
        ]

    def clean(self):
        data = super().clean()
        if data.get("meme_dimension"):
            for av, ar in PAIRES_AV_AR:
                data[ar] = data.get(av)
                self.errors.pop(ar, None)

        if data.get("fabricant") != FabricantJante.CONSTRUCTEUR_OEM:
            data["marque_constructeur"] = None

        fixations = data.get("nombre_fixations")
        if fixations and fixations != NombreFixations.ECROU_CENTRAL and not data.get("entraxe_mm"):
            self.add_error("entraxe_mm", _("Indiquez l'entraxe (ex. 105 pour 5x105)."))
        if fixations == NombreFixations.ECROU_CENTRAL:
            data["entraxe_mm"] = None
        if data.get("prix_achat") is not None and data["prix_achat"] < 0:
            self.add_error("prix_achat", _("Le montant ne peut pas être négatif."))
        return data
