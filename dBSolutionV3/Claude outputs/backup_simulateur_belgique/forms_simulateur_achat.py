"""Formulaire du simulateur d'achat d'un véhicule (espace Direction) : hypothèses saisies par l'utilisateur."""
from decimal import Decimal

from django import forms
from django.utils.translation import gettext_lazy as _

CLASSE = "border rounded px-3 py-2 w-full"

ENERGIES = [("essence", _("Essence")), ("diesel", _("Diesel")), ("hybride", _("Hybride")),
            ("phev", _("Hybride rechargeable")), ("electrique", _("Électrique")), ("gpl", _("GPL"))]
AUTRE_PAYS = "XX"


def choix_pays():
    """Tous les pays gérés par le logiciel (ceux d'une société), puis « Autre pays »."""
    from maintenance.choices import TVAConfig
    return list(TVAConfig.PAYS_SOCIETE_CHOICES) + [(AUTRE_PAYS, _("Autre pays (sans calcul des taxes)"))]


AUTRE_MARQUE = "Autre"


def _regions():
    from particulier.simulateur import REGIONS_FR
    return [("", "—"),
            (_("Belgique"), [("wallonie", _("Wallonie")), ("bruxelles", _("Bruxelles")), ("flandre", _("Flandre"))]),
            (_("France"), [(code, nom) for code, (nom, _taux) in REGIONS_FR.items()])]


def _dec(label, initial=None, required=False, aide="", maxi=None, pas="0.01"):
    f = forms.DecimalField(label=label, initial=initial, required=required, min_value=0, max_value=maxi,
                           decimal_places=len(pas.split(".")[1]) if "." in pas else 0, max_digits=12,
                           help_text=aide)
    f.widget.attrs.update({"class": CLASSE, "step": pas})
    return f


def _ent(label, initial=None, required=False, aide="", mini=0, maxi=None):
    f = forms.IntegerField(label=label, initial=initial, required=required, min_value=mini, max_value=maxi,
                           help_text=aide)
    f.widget.attrs.update({"class": CLASSE})
    return f


class SimulateurAchatForm(forms.Form):
    GROUPES = [
        (_("Véhicule"), ["marque", "modele", "generation", "variante", "energie", "prix", "age", "km_actuel",
                         "co2", "kw", "cylindree", "masse"]),
        (_("Utilisation"), ["annees_detention", "km_an", "conso", "prix_energie", "assurance_an",
                            "intervalle_entretien_km", "freins_avant_km", "freins_arriere_km", "courroie"]),
        (_("Financement et amortissement"), ["apport", "duree_mois", "taux", "duree_amortissement",
                                             "valeur_revente", "entretien_an"]),
        (_("Taxes et immatriculation"), ["pays", "region", "cv_fiscaux", "plaque_personnalisee",
                                         "force_taxes_achat", "force_annuel"]),
    ]

    marque = forms.ChoiceField(label=_("Marque"),
                               help_text=_("Fixe le coefficient de décote et le coefficient de prix d'entretien."))
    # Modèle, génération et variante du référentiel : listes remplies en JavaScript d'après la marque
    modele = forms.CharField(label=_("Modèle"), required=False, max_length=100, widget=forms.Select)
    generation = forms.CharField(label=_("Génération"), required=False, max_length=100, widget=forms.Select)
    variante = forms.CharField(label=_("Variante"), required=False, max_length=40, widget=forms.Select,
                               help_text=_("Reprend le poids et le taux de CO2 de la variante, et le moteur s'il est unique."))
    energie = forms.ChoiceField(label=_("Énergie"), choices=ENERGIES, initial="essence")
    prix = _dec(_("Prix d'achat"), required=True,
                aide=_("Montant réellement à la charge de la société (HTVA si la TVA est récupérée)."))
    age = _dec(_("Âge du véhicule à l'achat (années)"), initial=0, maxi=Decimal("60"), pas="0.1",
               aide=_("0 pour un véhicule neuf."))
    km_actuel = _ent(_("Kilométrage à l'achat"), initial=0)
    co2 = _ent(_("CO2 (g/km, WLTP)"), maxi=1000,
               aide=_("Taux de CO2 de la variante choisie ; sert au calcul des taxes."))
    kw = _ent(_("Puissance (kW)"), maxi=2000)
    cylindree = _ent(_("Cylindrée (cm³)"), maxi=20000)
    masse = _ent(_("Masse en ordre de marche (kg)"), maxi=10000,
                 aide=_("Poids de la variante choisie ; sert au calcul des taxes."))

    annees_detention = _ent(_("Durée de détention (années)"), initial=5, required=True, mini=1, maxi=20)
    km_an = _ent(_("Kilomètres par an"), initial=15000, required=True, mini=1, maxi=500000)
    conso = _dec(_("Consommation (L ou kWh / 100 km)"), initial=Decimal("6"), maxi=Decimal("100"), pas="0.1")
    prix_energie = _dec(_("Prix de l'énergie (par L ou kWh)"), initial=Decimal("1.75"), maxi=Decimal("20"),
                        pas="0.001")
    assurance_an = _dec(_("Assurance par an"))
    intervalle_entretien_km = _ent(_("Intervalle d'entretien (km)"), initial=15000, mini=1000, maxi=100000,
                                   aide=_("Petit entretien ; le gros entretien revient un intervalle sur deux."))
    freins_avant_km = _ent(_("Freins avant : disques et plaquettes tous les (km)"), initial=60000, mini=5000,
                           maxi=300000)
    freins_arriere_km = _ent(_("Freins arrière : disques et plaquettes tous les (km)"), initial=80000, mini=5000,
                             maxi=300000)
    courroie = forms.BooleanField(label=_("Moteur à courroie de distribution"), required=False, initial=True)

    apport = _dec(_("Apport"), initial=0)
    duree_mois = _ent(_("Durée du prêt (mois)"), initial=60, maxi=120, aide=_("0 : achat comptant."))
    taux = _dec(_("Taux d'intérêt annuel (%)"), initial=Decimal("4.9"), maxi=Decimal("30"))
    duree_amortissement = _ent(_("Durée d'amortissement comptable (années)"), initial=5, required=True, mini=1,
                               maxi=20, aide=_("Amortissement linéaire."))
    valeur_revente = _dec(_("Valeur de revente imposée"),
                          aide=_("Vide : valeur estimée (âge, kilométrage, coefficient de la marque)."))
    entretien_an = _dec(_("Entretien par an imposé"),
                        aide=_("Vide : entretien et freins estimés (coefficient de la marque)."))

    pays = forms.ChoiceField(label=_("Pays d'immatriculation"), required=False,
                             help_text=_("Taxes calculées pour la Belgique, la France, le Luxembourg, les Pays-Bas et "
                                         "l'Allemagne ; pour les autres pays, saisissez les montants ci-dessous."))
    region = forms.ChoiceField(label=_("Région (Belgique, France)"), required=False)
    cv_fiscaux = _ent(_("Chevaux fiscaux (France)"), maxi=200, aide=_("Vide : calculés d'après le CO2 et les kW."))
    plaque_personnalisee = forms.BooleanField(label=_("Plaque personnalisée"), required=False)
    force_taxes_achat = _dec(_("Taxes et immatriculation à l'achat imposées"),
                             aide=_("Vide : montant calculé quand le pays a un barème."))
    force_annuel = _dec(_("Taxe annuelle imposée"), aide=_("Vide : montant calculé quand le pays a un barème."))

    def __init__(self, *args, marques=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["region"].choices = _regions()
        self.fields["pays"].choices = choix_pays()
        for nom in ("marque", "modele", "generation", "variante", "energie", "pays", "region"):
            self.fields[nom].widget.attrs.update({"class": CLASSE})
        for nom in ("modele", "generation", "variante"):
            # la valeur choisie est conservée ; les autres options sont rechargées en JavaScript
            valeur = (self.data.get(nom) if self.is_bound else self.initial.get(nom)) or ""
            self.fields[nom].widget.choices = [("", "—")] + ([(valeur, valeur)] if valeur else [])
            self.fields[nom].widget.attrs["data-valeur"] = valeur
        # Liste déroulante des marques du référentiel ; « Autre » : coefficients moyens (1)
        self.fields["marque"].choices = ([("", "—")] + [(m, m) for m in marques]
                                         + [(AUTRE_MARQUE, _("Autre marque (coefficients moyens)"))])

    def clean(self):
        donnees = super().clean()
        pays, region = donnees.get("pays"), donnees.get("region") or ""
        belges = ("wallonie", "bruxelles", "flandre")
        if pays == "BE" and region not in belges:
            donnees["region"] = "wallonie"
        elif pays == "FR" and (not region or region in belges):
            donnees["region"] = "IDF"
        return donnees

    def groupes(self):
        return [(titre, [self[n] for n in noms]) for titre, noms in self.GROUPES]
