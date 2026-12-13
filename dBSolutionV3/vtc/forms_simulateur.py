"""Formulaire du simulateur de financement VTC (hypothèses saisies par l'utilisateur)."""
from decimal import Decimal

from django import forms
from django.utils.translation import gettext_lazy as _

CLASSE = "border rounded px-3 py-2 w-full"


def _dec(label, initial=None, required=False, aide="", maxi=None):
    validators = []
    f = forms.DecimalField(label=label, initial=initial, required=required, min_value=0, max_value=maxi,
                           decimal_places=2, max_digits=12, help_text=aide, validators=validators)
    f.widget.attrs.update({"class": CLASSE, "step": "0.01"})
    return f


class SimulateurForm(forms.Form):
    GROUPES = [
        (_("Véhicule et utilisation"), ["prix_htva", "taux_tva", "tva_deductible", "duree_mois", "km_an",
                                         "jours_travailles_an", "valeur_revente", "frais_annuels", "taux_impot"]),
        (_("Crédit"), ["apport_credit", "taux_credit"]),
        (_("Leasing financier"), ["apport_leasing", "taux_leasing", "valeur_residuelle"]),
        (_("Renting / leasing opérationnel"), ["loyer_renting", "apport_renting", "renting_services"]),
    ]

    prix_htva = _dec(_("Prix du véhicule HTVA"), required=True)
    taux_tva = _dec(_("Taux de TVA (%)"), required=True, maxi=Decimal("30"))
    tva_deductible = _dec(_("TVA déductible (%)"), required=True, maxi=Decimal("100"),
                          aide=_("Belgique : 100 % pour un véhicule affecté exclusivement au transport rémunéré "
                                 "de personnes (art. 45, § 2 du Code TVA)."))
    duree_mois = forms.IntegerField(label=_("Durée (mois)"), initial=48, min_value=1, max_value=120)
    km_an = forms.IntegerField(label=_("Kilomètres par an"), min_value=1)
    jours_travailles_an = forms.IntegerField(label=_("Jours travaillés par an"), min_value=1, max_value=366)
    valeur_revente = _dec(_("Valeur de revente en fin de période (HTVA)"),
                          aide=_("Achat, crédit et leasing (après levée de l'option)."))
    frais_annuels = _dec(_("Entretien, pneus, assurance… par an (HTVA)"),
                         aide=_("Hors énergie. Compris dans le loyer de renting si la case est cochée."))
    taux_impot = _dec(_("Taux d'imposition (%)"), maxi=Decimal("60"),
                      aide=_("Facultatif : coût après impôt (charges déductibles)."))
    apport_credit = _dec(_("Apport (TVAC)"), initial=0)
    taux_credit = _dec(_("Taux d'intérêt annuel (%)"), maxi=Decimal("30"))
    apport_leasing = _dec(_("Premier loyer majoré / apport (HTVA)"), initial=0)
    taux_leasing = _dec(_("Taux d'intérêt annuel (%)"), maxi=Decimal("30"))
    valeur_residuelle = _dec(_("Option d'achat / valeur résiduelle (HTVA)"), initial=0)
    loyer_renting = _dec(_("Loyer mensuel HTVA"))
    apport_renting = _dec(_("Premier loyer majoré (HTVA)"), initial=0)
    renting_services = forms.BooleanField(label=_("Entretien, pneus et assurance compris dans le loyer"),
                                          required=False, initial=True)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for nom in ("duree_mois", "km_an", "jours_travailles_an"):
            self.fields[nom].widget.attrs.update({"class": CLASSE})

    def groupes(self):
        return [(titre, [self[n] for n in noms]) for titre, noms in self.GROUPES]
