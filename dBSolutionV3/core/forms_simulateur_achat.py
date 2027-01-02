"""Formulaire du simulateur d'achat d'un véhicule (espace Direction) : hypothèses saisies par l'utilisateur."""
from decimal import Decimal

from django import forms
from django.utils.translation import gettext_lazy as _

CLASSE = "border rounded px-3 py-2 w-full"

ENERGIES = [("essence", _("Essence")), ("diesel", _("Diesel")), ("hybride", _("Hybride")),
            ("phev", _("Hybride rechargeable")), ("electrique", _("Électrique")), ("gpl", _("GPL")),
            ("gnc", _("Gaz naturel (CNG)"))]
NORMES_EURO = [("", _("Selon l'âge du véhicule"))] + [(str(n), f"Euro {n}") for n in range(6, -1, -1)]
ETIQUETTES = [("", _("Inconnue"))] + [(c, c) for c in "ABCDEFG"]
AUTRE_PAYS = "XX"
PAYS_PLAQUES = [("MC", _("Monaco")), ("NO", _("Norvège")), ("CA", _("Canada")), ("MX", _("Mexique"))]


def choix_pays():
    """Tous les pays gérés par le logiciel (ceux d'une société), ceux dont seules les plaques ou les taxes automobiles sont gérées, puis « Autre pays »."""
    from maintenance.choices import TVAConfig
    return list(TVAConfig.PAYS_SOCIETE_CHOICES) + PAYS_PLAQUES + [(AUTRE_PAYS, _("Autre pays (sans calcul des taxes)"))]


AUTRE_MARQUE = "Autre"


def _regions():
    from particulier.taxes_pays import REGIONS
    groupes = [(_("Belgique"), [("wallonie", _("Wallonie")), ("bruxelles", _("Bruxelles")), ("flandre", _("Flandre"))])]
    for pays, nom in (("FR", _("France")), ("NL", _("Pays-Bas")), ("ES", _("Espagne")), ("IT", _("Italie")), ("CH", _("Suisse")),
                      ("US", _("États-Unis")), ("CA", _("Canada")), ("MX", _("Mexique"))):
        groupes.append((nom, [(code, ligne[0]) for code, ligne in REGIONS[pays].items()]))
    return [("", "—")] + groupes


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
        (_("Véhicule"), ["marque", "modele", "generation", "variante", "moteur", "energie", "prix", "prix_neuf", "age", "km_actuel",
                         "puissance_ch", "kw", "cylindree", "masse"]),
        (_("Utilisation"), ["annees_detention", "km_an", "conso", "prix_energie", "assurance_an",
                            "intervalle_entretien_km", "freins_avant_km", "freins_arriere_km", "courroie"]),
        (_("Financement et amortissement"), ["apport", "duree_mois", "taux", "duree_amortissement",
                                             "valeur_revente", "entretien_an"]),
        (_("Taxes et immatriculation"), ["pays", "region", "co2", "co2_norme", "co2_simple", "kw_thermique", "places",
                                         "mma", "euro", "etiquette", "importe", "vendeur_particulier", "cv_fiscaux", "plaque_personnalisee",
                                         "force_taxes_achat", "force_annuel"]),
    ]

    marque = forms.ChoiceField(label=_("Marque"),
                               help_text=_("Fixe le coefficient de décote et le coefficient de prix d'entretien."))
    # Modèle, génération et variante du référentiel : listes remplies en JavaScript d'après la marque
    modele = forms.CharField(label=_("Modèle"), required=False, max_length=100, widget=forms.Select)
    generation = forms.CharField(label=_("Génération"), required=False, max_length=100, widget=forms.Select)
    variante = forms.CharField(label=_("Variante"), required=False, max_length=40, widget=forms.Select,
                               help_text=_("Reprend le CO2, la puissance, le poids et l'énergie de la variante."))
    moteur = forms.CharField(label=_("Moteur"), required=False, max_length=40, widget=forms.Select,
                             help_text=_("Variante à plusieurs moteurs : choisissez celui du véhicule."))
    energie = forms.ChoiceField(label=_("Énergie"), choices=ENERGIES, initial="essence")
    prix = _dec(_("Prix d'achat"), required=True,
                aide=_("Montant réellement à la charge de la société (HTVA si la TVA est récupérée)."))
    prix_neuf = _dec(_("Prix catalogue neuf"), aide=_("États-Unis et Mexique : sert à la taxe annuelle d'une occasion. Vide : prix d'achat."))
    age = _dec(_("Âge du véhicule à l'achat (années)"), initial=0, maxi=Decimal("60"), pas="0.1",
               aide=_("0 pour un véhicule neuf."))
    km_actuel = _ent(_("Kilométrage à l'achat"), initial=0)
    co2 = _ent(_("CO2 (g/km)"), maxi=1000,
               aide=_("Taux de CO2 de la variante choisie ; sert au calcul des taxes."))
    co2_norme = forms.ChoiceField(label=_("Norme du CO2"), required=False, initial="WLTP",
                                  choices=[("WLTP", "WLTP"), ("NEDC", "NEDC")],
                                  help_text=_("NEDC pour la plupart des voitures d'avant 2018."))
    co2_simple = _ent(_("CO2 combiné simple (g/km)"), maxi=1000,
                      aide=_("Hybride rechargeable, Wallonie : valeur non pondérée du certificat de conformité."))
    puissance_ch = _ent(_("Puissance (ch)"), maxi=3000)
    kw = _ent(_("Puissance (kW)"), maxi=2200)
    kw_thermique = _ent(_("Puissance du moteur thermique seul (kW)"), maxi=2200,
                        aide=_("Hybrides : case P.2 du certificat d'immatriculation."))
    cylindree = _ent(_("Cylindrée (cm³)"), maxi=20000)
    masse = _ent(_("Masse en ordre de marche (kg)"), maxi=10000,
                 aide=_("Poids de la variante choisie ; sert au calcul des taxes."))
    places = _ent(_("Nombre de places"), mini=1, maxi=9)
    mma = _ent(_("Masse maximale autorisée (kg)"), maxi=10000,
               aide=_("Case F.2 du certificat (Suisse : poids total). Vide : estimée d'après le poids et le nombre de places."))
    euro = forms.ChoiceField(label=_("Norme euro"), required=False, choices=NORMES_EURO,
                             help_text=_("Flandre et Italie : augmente les taxes des anciennes voitures."))
    etiquette = forms.ChoiceField(label=_("Étiquette-énergie (Suisse)"), required=False, choices=ETIQUETTES,
                                  help_text=_("Donne un bonus ou un malus dans certains cantons."))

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
                             help_text=_("Taxes calculées pour la Belgique, la France, le Luxembourg, les Pays-Bas, "
                                         "l'Allemagne, l'Autriche, l'Espagne, l'Italie, le Royaume-Uni, la Suisse, le "
                                         "Portugal, l'Irlande, le Danemark, la Suède, la Finlande, la Norvège, Monaco, la "
                                         "Grèce, Chypre, l'Europe centrale et de l'Est (sauf la Croatie), les États-Unis, le Canada et le Mexique ; pour les autres pays, saisissez les montants ci-dessous."))
    region = forms.ChoiceField(label=_("Région"), required=False)
    importe = forms.BooleanField(label=_("Véhicule importé (première immatriculation dans le pays)"), required=False)
    vendeur_particulier = forms.BooleanField(label=_("Acheté à un particulier"), required=False)
    cv_fiscaux = _ent(_("Chevaux fiscaux (France)"), maxi=200, aide=_("Vide : calculés d'après la puissance."))
    plaque_personnalisee = forms.BooleanField(label=_("Plaque personnalisée"), required=False)
    force_taxes_achat = _dec(_("Taxes et immatriculation à l'achat imposées"),
                             aide=_("Vide : montant calculé quand le pays a un barème."))
    force_annuel = _dec(_("Taxe annuelle imposée"), aide=_("Vide : montant calculé quand le pays a un barème."))

    def __init__(self, *args, marques=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["region"].choices = _regions()
        self.fields["pays"].choices = choix_pays()
        for nom in ("marque", "modele", "generation", "variante", "moteur", "energie", "co2_norme", "euro", "etiquette", "pays", "region"):
            self.fields[nom].widget.attrs.update({"class": CLASSE})
        for nom in ("modele", "generation", "variante", "moteur"):
            # la valeur choisie est conservée ; les autres options sont rechargées en JavaScript
            valeur = (self.data.get(nom) if self.is_bound else self.initial.get(nom)) or ""
            self.fields[nom].widget.choices = [("", "—")] + ([(valeur, valeur)] if valeur else [])
            self.fields[nom].widget.attrs["data-valeur"] = valeur
        # Liste déroulante des marques du référentiel ; « Autre » : coefficients moyens (1)
        self.fields["marque"].choices = ([("", "—")] + [(m, m) for m in marques]
                                         + [(AUTRE_MARQUE, _("Autre marque (coefficients moyens)"))])

    def clean(self):
        donnees = super().clean()
        # Chevaux et kilowatts : l'un complète l'autre (1 ch = 0,7355 kW)
        if donnees.get("puissance_ch") and not donnees.get("kw"):
            donnees["kw"] = int(round(donnees["puissance_ch"] * 0.7355))
        pays, region = donnees.get("pays"), donnees.get("region") or ""
        from particulier.taxes_pays import region_valide
        donnees["region"] = region_valide(pays, region)
        return donnees

    def groupes(self):
        return [(titre, [self[n] for n in noms]) for titre, noms in self.GROUPES]
