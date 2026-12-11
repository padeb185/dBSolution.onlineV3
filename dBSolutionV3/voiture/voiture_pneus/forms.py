from django import forms
from django.utils.translation import gettext_lazy as _
from ..voiture_pneus.models import VoiturePneus



class VoiturePneusForm(forms.ModelForm):

    class Meta:
        model = VoiturePneus
        exclude = ["societe",
                   "voitures_exemplaires",
                   "voitures_modeles",
                   "kilometre_pneus_av",
                   "kilometre_pneus_ar",
                   "date_remplacement",
                   "kilometre_remplacement",
                   "nombre_trains_av",
                   "nombre_trains_ar",
                   "remarques",

                   ]

        widgets = {

            # -------------------------
            # TEXTE
            # -------------------------
            "manufacturier": forms.Select(attrs={
                "class": "border rounded px-3 py-2 w-full"
            }),

            "nom_type": forms.TextInput(attrs={
                "class": "border rounded px-4 py-2 w-full",
                "placeholder": "Nom du pneu"
            }),

            "numero_oem": forms.TextInput(attrs={
                "class": "border rounded px-4 py-2 w-full",
                "placeholder": "Numéro OEM"
            }),

            # -------------------------
            # DIMENSIONS
            # -------------------------
            # texte : tailles anciennes « 5.60 » (diagonal en pouces), hauteur vide pour « 125 R 15 »
            "pneus_largeur": forms.TextInput(attrs={
                "class": "border rounded px-4 py-2 w-full",
                "placeholder": "Ex: 205 / 5.60"
            }),

            "pneus_hauteur": forms.TextInput(attrs={
                "class": "border rounded px-4 py-2 w-full",
                "placeholder": "Ex: 55 (vide : 125 R 15)"
            }),

            "pneus_jante": forms.NumberInput(attrs={
                "class": "border rounded px-4 py-2 w-full",
                "placeholder": "Ex: 16"
            }),

            "homologation": forms.TextInput(attrs={
                "class": "border rounded px-4 py-2 w-full",
                "placeholder": "* (BMW, Mini)"
            }),
            "prix_indicatif": forms.NumberInput(attrs={
                "class": "border rounded px-4 py-2 w-full", "step": "0.01", "min": "0",
            }),
            "prix_mode": forms.HiddenInput(),

            # -------------------------
            # SELECTS
            # -------------------------
            "emplacement": forms.Select(attrs={
                "class": "border rounded px-3 py-2 w-full"
            }),

            "type_pneus": forms.Select(attrs={
                "class": "border rounded px-3 py-2 w-full"
            }),

            "indice_vitesse": forms.Select(attrs={
                "class": "border rounded px-3 py-2 w-full"
            }),

            "indice_charge": forms.Select(attrs={
                "class": "border rounded px-3 py-2 w-full"
            }),
        }

    # Saisie d'une dimension US (sociétés en système impérial) : remplit largeur / hauteur / jante
    dimension_us = forms.CharField(
        required=False, max_length=30, label=_("Dimension US"),
        help_text=_("P225/45R17, LT245/75R16 ou flottaison 31x10.50R15 (équivalence métrique approchée)."),
        widget=forms.TextInput(attrs={"class": "border rounded px-4 py-2 w-full", "placeholder": "P225/45R17, 31x10.50R15"}),
    )

    def __init__(self, *args, imperial=None, mph=None, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        from core.pays import pays_societe
        from .imperial import libelle_charge, libelle_vitesse, preferences_affichage, preferences_utilisateur
        # Unités : préférence de l'utilisateur (Mon compte), sinon pays de la société (États-Unis : impérial)
        unites = preferences_utilisateur(user, pays_societe()) if user is not None \
            else preferences_affichage(pays_societe())
        self.imperial = unites["imperial"] if imperial is None else imperial
        self.mph = (unites["mph"] or self.imperial) if mph is None else mph
        if self.imperial:
            # Dimension US en tête des dimensions ; largeur / hauteur / jante déduites si elle est remplie
            champs = dict(self.fields)
            us = champs.pop("dimension_us")
            self.fields = {}
            for nom, champ in champs.items():
                if nom == "pneus_largeur":
                    self.fields["dimension_us"] = us
                self.fields[nom] = champ
            self.fields.setdefault("dimension_us", us)
            for nom in ("pneus_largeur", "pneus_hauteur", "pneus_jante"):
                self.fields[nom].required = False
        else:
            del self.fields["dimension_us"]

        # si tu utilises TextChoices
        self.fields["emplacement"].choices = VoiturePneus.EmplacementPneus.choices
        self.fields["type_pneus"].choices = VoiturePneus.TypePneus.choices
        self.fields["indice_vitesse"].choices = VoiturePneus.IndiceVitesse.choices
        self.fields["indice_charge"].choices = VoiturePneus.IndiceCharge.choices
        if self.imperial:
            # « 91 (1356 lb / 615 kg) »
            self.fields["indice_charge"].choices = [(c, libelle_charge(c, imperial=True))
                                                    for c, _l in VoiturePneus.IndiceCharge.choices]
        if self.mph:
            # « V (149 mph / 240 km/h) »
            self.fields["indice_vitesse"].choices = [(c, libelle_vitesse(c, mph=True))
                                                     for c, _l in VoiturePneus.IndiceVitesse.choices]
        # pneus anciens : hauteur vide (sans série) et indices vides (diagonal) admis
        self.fields["pneus_hauteur"].required = False
        for nom in ("indice_vitesse", "indice_charge"):
            self.fields[nom].required = False
            self.fields[nom].choices = [("", "—")] + list(self.fields[nom].choices)

    def clean(self):
        cleaned = super().clean()
        if self.imperial:
            from .imperial import lire_dimension
            texte = (cleaned.get("dimension_us") or "").strip()
            if texte:
                d = lire_dimension(texte)
                if d is None:
                    self.add_error("dimension_us", _("Dimension non reconnue (ex. P225/45R17, LT245/75R16, 31x10.50R15)."))
                else:
                    cleaned["pneus_largeur"], cleaned["pneus_hauteur"], cleaned["pneus_jante"] = \
                        d["largeur"], d["hauteur"], d["jante"]
            for nom in ("pneus_largeur", "pneus_jante"):
                if not cleaned.get(nom):
                    self.add_error(nom, _("Ce champ est obligatoire (ou remplissez la dimension US)."))
        # Prix modifié à la main : origine « saisi »
        if "prix_indicatif" in self.changed_data and cleaned.get("prix_mode") != "releve" \
                and cleaned.get("prix_mode") != "estimation":
            cleaned["prix_mode"] = "saisie" if cleaned.get("prix_indicatif") is not None else ""
        return cleaned

    def clean_manufacturier(self):
        manufacturier = self.cleaned_data.get("manufacturier")

        if manufacturier == "CHOISIR":
            raise forms.ValidationError(
                _("Veuillez choisir un manufacturier.")
            )

        return manufacturier
