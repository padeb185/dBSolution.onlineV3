import json

from django import forms
from django.utils.translation import gettext_lazy as _

from .models import FinancementRemorque, Remorque

DATE = {"type": "date"}


class RemorqueForm(forms.ModelForm):
    class Meta:
        model = Remorque
        exclude = ["societe", "created_at", "updated_at"]
        widgets = {
            "date_premiere_immatriculation": forms.DateInput(attrs=DATE, format="%Y-%m-%d"),
            "controle_technique": forms.DateInput(attrs=DATE, format="%Y-%m-%d"),
            "date_achat": forms.DateInput(attrs=DATE, format="%Y-%m-%d"),
            "echeance_assurance": forms.DateInput(attrs=DATE, format="%Y-%m-%d"),
            "remarques": forms.Textarea(attrs={"rows": 3}),
            "immatriculation": forms.TextInput(attrs={"style": "text-transform: uppercase", "autocomplete": "off"}),
        }

    SECTIONS = [
        (_("Identification"), ["immatriculation", "pays", "etat_us", "comte_us", "region_plaque", "nom", "marque", "modele", "numero_chassis", "annee",
                               "date_premiere_immatriculation"]),
        (_("Caractéristiques"), ["type_remorque", "essieux", "freinee", "mma_kg", "poids_vide_kg",
                                 "longueur_plateau_cm", "largeur_plateau_cm", "dimension_pneus",
                                 "treuil", "rampes", "roue_jockey"]),
        (_("Administratif"), ["controle_technique", "assurance", "prime_assurance", "echeance_assurance",
                              "actif", "remarques"]),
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
            "Au-delà de 750 kg : plaque propre à la remorque (Belgique Q-ABC-123, Pays-Bas W…, Espagne R 1234 BCD, "
            "Italie XA 123 AB…) ; jusqu'à 750 kg : reproduction de la plaque du véhicule tracteur.")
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
        # Format de la plaque selon le pays (séries propres aux remorques, puis formats des véhicules) ;
        # au-delà de 750 kg : préfixe obligatoire (Belgique Q, Pays-Bas W/O, Espagne R)
        immat = c.get("immatriculation")
        if immat and "immatriculation" not in self.errors:
            from voiture.voiture_exemplaire.immatriculation import valider_immatriculation_remorque
            try:
                c["immatriculation"] = valider_immatriculation_remorque(immat, c.get("pays"), c.get("mma_kg"))
            except forms.ValidationError as e:
                self.add_error("immatriculation", e)
        mma, vide = c.get("mma_kg"), c.get("poids_vide_kg")
        if mma and vide and vide > mma:
            self.add_error("poids_vide_kg", _("Le poids à vide ne peut pas dépasser la masse maximale autorisée."))
        return c


class FinancementRemorqueForm(forms.ModelForm):
    """Acquisition (nouvelle ou remorque déjà en possession), financement et amortissement."""

    class Meta:
        model = FinancementRemorque
        fields = ["origine", "mode", "fournisseur", "organisme", "contrat", "date_debut", "valeur_htva", "taux_tva",
                  "tva_deductible", "apport", "duree_mois", "taux_interet", "mensualite_htva", "valeur_residuelle",
                  "duree_amortissement_annees", "valeur_residuelle_amortissement", "compte_paiement", "remarques"]
        widgets = {
            "date_debut": forms.DateInput(attrs=DATE, format="%Y-%m-%d"),
            "remarques": forms.Textarea(attrs={"rows": 3}),
            "origine": forms.RadioSelect,
        }

    # Sections ; data-pour : origines / modes pour lesquels le champ est affiché (lu par le JS du gabarit)
    SECTIONS = [
        (_("Acquisition"), ["origine", "mode", "fournisseur", "contrat", "date_debut", "valeur_htva", "taux_tva",
                            "tva_deductible", "compte_paiement"]),
        (_("Financement (banque, leasing)"), ["organisme", "apport", "duree_mois", "taux_interet", "mensualite_htva",
                                              "valeur_residuelle"]),
        (_("Amortissement"), ["duree_amortissement_annees", "valeur_residuelle_amortissement", "remarques"]),
    ]
    VISIBLE = {
        "mode": "neuve", "fournisseur": "neuve", "compte_paiement": "neuve achat credit",
        "organisme": "credit leasing renting", "apport": "credit leasing renting",
        "duree_mois": "credit leasing renting", "taux_interet": "credit leasing",
        "mensualite_htva": "credit leasing renting", "valeur_residuelle": "leasing",
    }

    def __init__(self, *args, societe=None, **kwargs):
        super().__init__(*args, **kwargs)
        from compta.models import CompteTresorerie
        from fournisseur.models import Fournisseur
        self.fields["fournisseur"].queryset = Fournisseur.objects.filter(societe=societe).order_by("nom")
        self.fields["compte_paiement"].queryset = CompteTresorerie.objects.filter(societe=societe, actif=True)
        self.fields["compte_paiement"].empty_label = _("— Banque par défaut —")
        self.fields["date_debut"].label = _("Date d'achat / de début du contrat")
        self.fields["date_debut"].help_text = _("Remorque déjà en possession : date d'achat d'origine.")
        for nom in ("valeur_htva", "apport", "mensualite_htva", "valeur_residuelle", "valeur_residuelle_amortissement"):
            self.fields[nom].widget.attrs.update({"step": "0.01", "min": "0", "inputmode": "decimal"})
        for nom, f in self.fields.items():
            if not isinstance(f.widget, (forms.CheckboxInput, forms.RadioSelect)):
                f.widget.attrs.setdefault("class", "input w-full border rounded px-3 py-2")
            if nom in self.VISIBLE:
                f.widget.attrs["data-pour"] = self.VISIBLE[nom]

    def sections(self):
        return [(titre, [self[n] for n in noms]) for titre, noms in self.SECTIONS]

    def clean(self):
        c = super().clean()
        M = FinancementRemorque.Mode
        if c.get("origine") == FinancementRemorque.Origine.EXISTANTE:
            c["mode"] = M.ACHAT
            if not c.get("valeur_htva"):
                self.add_error("valeur_htva", _("Indiquez la valeur d'achat d'origine (ou la valeur actuelle)."))
            return c
        mode = c.get("mode")
        if mode in (M.ACHAT, M.CREDIT, M.LEASING) and not c.get("valeur_htva"):
            self.add_error("valeur_htva", _("Indiquez la valeur d'achat HTVA."))
        if mode in (M.CREDIT, M.LEASING, M.RENTING) and not c.get("duree_mois"):
            self.add_error("duree_mois", _("Indiquez la durée du contrat."))
        if mode == M.RENTING and not c.get("mensualite_htva"):
            self.add_error("mensualite_htva", _("Indiquez le loyer mensuel HTVA."))
        if c.get("valeur_htva") and c.get("valeur_residuelle_amortissement") and \
                c["valeur_residuelle_amortissement"] > c["valeur_htva"]:
            self.add_error("valeur_residuelle_amortissement", _("La valeur résiduelle dépasse la valeur d'achat."))
        return c
