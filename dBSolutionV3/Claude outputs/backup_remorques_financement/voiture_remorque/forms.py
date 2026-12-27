import json

from django import forms
from django.utils.translation import gettext_lazy as _

from .models import Remorque

DATE = {"type": "date"}


class RemorqueForm(forms.ModelForm):
    class Meta:
        model = Remorque
        exclude = ["societe", "created_at", "updated_at"]
        widgets = {
            "date_premiere_immatriculation": forms.DateInput(attrs=DATE, format="%Y-%m-%d"),
            "controle_technique": forms.DateInput(attrs=DATE, format="%Y-%m-%d"),
            "date_achat": forms.DateInput(attrs=DATE, format="%Y-%m-%d"),
            "remarques": forms.Textarea(attrs={"rows": 3}),
            "immatriculation": forms.TextInput(attrs={"style": "text-transform: uppercase", "autocomplete": "off"}),
        }

    SECTIONS = [
        (_("Identification"), ["immatriculation", "pays", "etat_us", "comte_us", "region_plaque", "nom", "marque", "modele", "numero_chassis", "annee",
                               "date_premiere_immatriculation"]),
        (_("Caractéristiques"), ["type_remorque", "essieux", "freinee", "mma_kg", "poids_vide_kg",
                                 "longueur_plateau_cm", "largeur_plateau_cm", "dimension_pneus",
                                 "treuil", "rampes", "roue_jockey"]),
        (_("Administratif"), ["controle_technique", "assurance", "prix_achat", "date_achat", "actif", "remarques"]),
    ]

    def __init__(self, *args, societe=None, **kwargs):
        self.societe = societe
        super().__init__(*args, **kwargs)
        # Subdivision de la plaque : listes rechargées selon le pays (comme pour les véhicules)
        from voiture.voiture_exemplaire.plaques_usa import comtes, comtes_par_etat
        from voiture.voiture_exemplaire.plaques_regions import regions, regions_par_pays
        etat = (self.data.get(self.add_prefix("etat_us")) if self.is_bound else self.instance.etat_us) or ""
        choix = [("", "—")] + [(c, c) for c in comtes(etat)]
        if self.instance.comte_us and (self.instance.comte_us, self.instance.comte_us) not in choix:
            choix.append((self.instance.comte_us, self.instance.comte_us))
        self.fields["comte_us"].widget = forms.Select(
            choices=choix, attrs={"data-comtes": json.dumps(comtes_par_etat(), ensure_ascii=False)})
        pays = (self.data.get(self.add_prefix("pays")) if self.is_bound else self.instance.pays) or ""
        self.fields["region_plaque"].widget = forms.Select(
            choices=[("", "—")] + regions(pays),
            attrs={"data-regions": json.dumps(regions_par_pays(), ensure_ascii=False)})
        self.fields["immatriculation"].help_text = _(
            "Belgique : plaque de remorque Q-AAA-001 au-delà de 750 kg de MMA ; jusqu'à 750 kg, "
            "reproduction de la plaque du véhicule tracteur.")
        for nom, f in self.fields.items():
            if not isinstance(f.widget, forms.CheckboxInput):
                f.widget.attrs.setdefault("class", "input w-full border rounded px-3 py-2")

    def sections(self):
        return [(titre, [self[n] for n in noms if n in self.fields]) for titre, noms in self.SECTIONS]

    def _valider_subdivision(self, c):
        """États-Unis : État obligatoire, comté de cet État ; Canada / Mexique : province ou État ;
        France : département facultatif. Autres pays : effacés."""
        from voiture.voiture_exemplaire.departements import DEPARTEMENTS
        from voiture.voiture_exemplaire.plaques_regions import PAYS_FRANCE, REGIONS
        from voiture.voiture_exemplaire.plaques_usa import PAYS_USA, comtes
        pays = c.get("pays")
        if pays == PAYS_USA:
            etat, comte = c.get("etat_us"), c.get("comte_us")
            if not etat:
                self.add_error("etat_us", _("Choisissez l'État de la plaque."))
            elif comte and comte not in comtes(etat) and comte != self.instance.comte_us:
                self.add_error("comte_us", _("Ce comté n'appartient pas à l'État choisi."))
        else:
            c["etat_us"], c["comte_us"] = "", ""
        region = (c.get("region_plaque") or "").upper()
        if pays == PAYS_FRANCE:
            if region and region not in DEPARTEMENTS:
                self.add_error("region_plaque", _("Département inconnu."))
            c["region_plaque"] = region
        elif pays in REGIONS:
            if not region:
                self.add_error("region_plaque", _("Choisissez la province ou l'État de la plaque."))
            elif region not in REGIONS[pays]:
                self.add_error("region_plaque", _("Cette subdivision n'appartient pas au pays choisi."))
        else:
            c["region_plaque"] = ""

    def clean_immatriculation(self):
        immat = (self.cleaned_data.get("immatriculation") or "").upper().strip()
        qs = Remorque.objects.filter(societe=self.societe, immatriculation__iexact=immat)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if immat and qs.exists():
            raise forms.ValidationError(_("Une remorque avec cette immatriculation existe déjà."))
        return immat

    def clean(self):
        c = super().clean()
        self._valider_subdivision(c)
        # Belgique : une remorque de plus de 750 kg a sa propre plaque, qui commence par Q
        immat = (c.get("immatriculation") or "").replace("-", "").replace(" ", "")
        if (c.get("pays") == "Belgique" and c.get("mma_kg") and c["mma_kg"] > 750 and immat
                and not immat.startswith("Q") and not immat.startswith("1Q")):
            self.add_error("immatriculation", _(
                "En Belgique, une remorque de plus de 750 kg est immatriculée avec une plaque qui commence par Q "
                "(ex. Q-AAA-001)."))
        mma, vide = c.get("mma_kg"), c.get("poids_vide_kg")
        if mma and vide and vide > mma:
            self.add_error("poids_vide_kg", _("Le poids à vide ne peut pas dépasser la masse maximale autorisée."))
        return c
