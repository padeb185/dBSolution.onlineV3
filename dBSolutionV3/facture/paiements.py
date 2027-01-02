"""
Paiements des factures : plafond des paiements en espèces par pays
et écritures comptables de caisse / banque (PCMN belge).
"""
from datetime import date
from decimal import Decimal

from django.utils.translation import gettext_lazy as _

# ------------------------------------------------------------------
# Plafond des paiements en espèces reçus ou versés par un professionnel, par pays du tenant.
# Montants dans la devise du pays. Chaque plafond est un couple (montant, strict) :
#   strict=True  : le montant doit rester INFÉRIEUR au plafond (« X ou plus interdit »)
#   strict=False : le montant peut ATTEINDRE le plafond (« plus de X interdit »)
# Clés : general (client particulier ou professionnel), entreprise (client professionnel, si différent),
#        non_resident (particulier établi à l'étranger), vehicule (vente d'un véhicule, si différent),
#        prive (vente entre particuliers), note (précision affichée).
# Sources : Centres européens des consommateurs, SPF Économie, administrations nationales (vérifié le 02/01/2027).
# À vérifier régulièrement : ces règles changent.
# ------------------------------------------------------------------
D = Decimal

PLAFONDS_ESPECES = {
    "BE": {"general": (D("3000"), False),
           "note": _("Quel que soit le montant de la facture, 3 000 € au maximum en espèces. Vente entre particuliers : "
                     "pas de plafond.")},
    "FR": {"general": (D("1000"), False), "non_resident": (D("10000"), False),
           "note": _("Non-résident : 10 000 €, ou 15 000 € si le vendeur est soumis aux obligations antiblanchiment.")},
    "ES": {"general": (D("1000"), True), "non_resident": (D("10000"), True)},
    "PT": {"general": (D("3000"), True), "non_resident": (D("10000"), True),
           "note": _("Certaines entreprises doivent régler leurs factures à partir de 1 000 € par un moyen traçable.")},
    "IT": {"general": (D("5000"), True), "non_resident": (D("15000"), False), "prive": (D("5000"), True),
           "note": _("L'exception de 15 000 € ne vaut que pour les touristes établis hors de l'UE et de l'EEE.")},
    "GR": {"general": (D("500"), True)},
    "NL": {"general": (D("3000"), True),
           "note": _("L'interdiction néerlandaise vise les ventes de biens ; ici, le contrôle porte sur toute la facture.")},
    "SK": {"general": (D("5000"), False), "prive": (D("15000"), False)},
    "SI": {"general": (D("5000"), False)},
    "LT": {"general": (D("5000"), False)},
    "LV": {"general": (D("7200"), False)},
    "HR": {"general": (D("15000"), False),
           "note": _("Certaines sources citent 10 000 € : à confirmer avec votre comptable.")},
    "BG": {"general": (D("5112.92"), True), "note": _("10 000 leva convertis au taux officiel.")},
    "CZ": {"general": (D("270000"), False), "note": _("Plafond par jour et par client.")},
    "DK": {"general": (D("15000"), True)},
    "RO": {"general": (D("10000"), False), "entreprise": (D("5000"), False),
           "note": _("Plafonds par jour et par personne.")},
    "PL": {"entreprise": (D("15000"), False), "note": _("Le plafond ne vaut qu'entre entreprises.")},
    "HU": {"entreprise": (D("1500000"), False),
           "note": _("Entre entreprises, plafond cumulé par mois et par partenaire : à suivre en plus du contrôle par facture.")},
    "CY": {"general": (D("10000"), True), "note": _("Les sources divergent : à confirmer avec votre comptable.")},
    "MT": {"vehicule": (D("10000"), True),
           "note": _("Le plafond vise certains biens, dont les véhicules.")},
    "US": {"note": _("Pas de plafond fédéral. Plus de 10 000 $ reçus en espèces : déclaration Form 8300 à l'IRS.")},
    "CH": {"note": _("Pas de plafond. À partir de 100 000 CHF en espèces, obligations de diligence du négociant.")},
    "GB": {"note": _("Pas de plafond. Paiements élevés en espèces : inscription préalable comme High Value Dealer (HMRC).")},
}

# Règlement (UE) 2024/1624, article 80 : 10 000 € au maximum à partir du 10 juillet 2027, paiements liés compris.
# Les plafonds nationaux plus bas restent en vigueur.
PLAFOND_UE = D("10000")
DATE_PLAFOND_UE = date(2027, 7, 10)
SEUIL_IDENTIFICATION_UE = D("3000")
PAYS_UE = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GR", "HR", "HU", "IE", "IT", "LT", "LU", "LV",
           "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK")
# Taux de référence BCE du 31/12/2026 (1 € = …) : équivalent du plafond européen, à actualiser avant juillet 2027
TAUX_BCE = {"CZK": D("24.504"), "DKK": D("7.4757"), "HUF": D("364.45"), "PLN": D("4.4463"), "RON": D("5.3490"),
            "SEK": D("11.2275")}


def _code_pays(code_pays):
    if not code_pays:
        from core.pays import pays_societe
        code_pays = pays_societe()
    return str(code_pays).upper()[:2]


def _devise(code):
    from utilisateurs.paie_pays import devise
    return devise(code)


def format_montant(montant, symbole="€"):
    """3000 → « 3 000 € » ; 5112.92 → « 5 112,92 € »."""
    m = D(montant)
    texte = f"{m:,.0f}" if m == m.to_integral_value() else f"{m:,.2f}"
    return f"{texte.replace(',', ' ').replace('.', ',')} {symbole}"


def plafond_especes(code_pays, jour=None, non_resident=False, entreprise=False, vehicule=False, prive=False):
    """
    Plafond des espèces pour une facture ou une vente :
    {"montant", "strict", "symbole", "texte", "europeen"} ou None s'il n'y a pas de plafond.
      entreprise : le client est un professionnel ; vehicule : vente d'un véhicule ;
      prive : vente entre deux particuliers (le plafond européen ne s'applique pas).
    """
    jour = jour or date.today()
    code = _code_pays(code_pays)
    regle = PLAFONDS_ESPECES.get(code, {})
    iso, symbole = _devise(code)
    if prive:
        choisi = regle.get("prive")
    else:
        choisi = regle.get("general")
        if vehicule and regle.get("vehicule"):
            choisi = regle["vehicule"]
        if entreprise and regle.get("entreprise"):
            choisi = regle["entreprise"]
        elif non_resident and not entreprise and regle.get("non_resident"):
            choisi = regle["non_resident"]
    montant, strict = choisi or (None, False)
    europeen = False
    if not prive and code in PAYS_UE and jour >= DATE_PLAFOND_UE:
        plafond_ue = (PLAFOND_UE * TAUX_BCE.get(iso, D("1"))).quantize(D("1"))
        if montant is None or plafond_ue < montant:
            montant, strict, europeen = plafond_ue, False, True
    if montant is None:
        return None
    return {"montant": montant, "strict": strict, "symbole": symbole, "texte": format_montant(montant, symbole),
            "europeen": europeen}


def depasse_plafond(total_especes, plafond):
    if not plafond:
        return False
    if plafond["strict"]:
        return total_especes >= plafond["montant"]
    return total_especes > plafond["montant"]


def regles_especes(code_pays, jour=None):
    """Résumé des règles du pays, pour l'affichage dans la caisse."""
    jour = jour or date.today()
    code = _code_pays(code_pays)
    regle = PLAFONDS_ESPECES.get(code, {})
    general = plafond_especes(code, jour)
    autres = []
    for cle, libelle in (("entreprise", _("Client professionnel")), ("non_resident", _("Particulier non-résident")),
                         ("vehicule", _("Vente d'un véhicule"))):
        if regle.get(cle):
            p = plafond_especes(code, jour, **{cle: True})
            if p and (general is None or p["montant"] != general["montant"]):
                autres.append({"libelle": libelle, **p})
    a_venir = None
    if code in PAYS_UE and jour < DATE_PLAFOND_UE:
        futur = plafond_especes(code, DATE_PLAFOND_UE)
        if general is None or futur["montant"] != general["montant"]:
            a_venir = futur
    from core.pays import nom_pays
    return {"pays": code, "nom_pays": nom_pays(code), "general": general, "autres": autres,
            "note": regle.get("note", ""), "a_venir": a_venir, "date_ue": DATE_PLAFOND_UE,
            "ue": code in PAYS_UE, "seuil_identification": format_montant(SEUIL_IDENTIFICATION_UE)}


def depassements_especes(paiements, code_pays):
    """
    Factures dont le total en espèces (paiements fractionnés compris) dépasse le plafond en vigueur au dernier
    paiement : [{"facture", "total", "plafond"}]. Un client non-résident peut avoir droit à un plafond plus élevé.
    """
    factures = {}
    for p in paiements:
        if p.est_especes and p.facture is not None:
            factures[p.facture.pk] = p.facture
    resultat = []
    for facture in factures.values():
        dates = [p.date for p in facture.paiements.all() if p.est_especes]
        plafond = plafond_especes(code_pays, max(dates) if dates else None, entreprise=facture.est_pro)
        total = abs(facture.total_especes)
        if depasse_plafond(total, plafond):
            resultat.append({"facture": facture, "total": format_montant(total, plafond["symbole"]), "plafond": plafond})
    return resultat


# ------------------------------------------------------------------
# Comptabilité (PCMN)
# ------------------------------------------------------------------
COMPTE_CAISSE = "570000"
COMPTE_BANQUE = "550000"
COMPTE_CLIENTS = "400000"

COMPTE_ACOMPTES = "460000"
COMPTE_CAUTIONS = "488000"

COMPTES = {
    COMPTE_CAISSE: _("Caisse – espèces"),
    COMPTE_BANQUE: _("Banque – compte courant"),
    COMPTE_CLIENTS: _("Clients"),
    COMPTE_ACOMPTES: _("Acomptes reçus sur commandes"),
    COMPTE_CAUTIONS: _("Cautionnements reçus en numéraire"),
}


def compte_tresorerie(mode):
    from .models import PaiementFacture
    if mode == PaiementFacture.Mode.CAUTION:
        return COMPTE_CAUTIONS
    return COMPTE_CAISSE if mode == PaiementFacture.Mode.ESPECES else COMPTE_BANQUE


def ecritures_paiement(paiement):
    """
    Écritures d'un encaissement (PaiementFacture ou acompte de location non encore facturé).
    Encaissement : débit caisse ou banque / crédit clients.
    Remboursement au client (note de crédit, montant négatif) : débit clients / crédit caisse ou banque.
    """
    if isinstance(paiement, (EncaissementAcompte, MouvementCaution)):
        return paiement.ecritures()
    tresorerie = compte_tresorerie(paiement.mode)
    libelle = f"{paiement.facture.numero or ''} – {paiement.facture.nom_client_courant()}".strip(" –")
    if paiement.location_id:
        libelle = f"{libelle} – {_('Solde location') if paiement.role_location == 'SOLDE' else _('Acompte location')}"
    if paiement.montant < 0:
        montant = -paiement.montant
        return [
            {"compte": COMPTE_CLIENTS, "intitule": COMPTES[COMPTE_CLIENTS], "libelle": libelle, "debit": montant, "credit": Decimal("0")},
            {"compte": tresorerie, "intitule": COMPTES[tresorerie], "libelle": libelle, "debit": Decimal("0"), "credit": montant},
        ]
    return [
        {"compte": tresorerie, "intitule": COMPTES[tresorerie], "libelle": libelle, "debit": paiement.montant, "credit": Decimal("0")},
        {"compte": COMPTE_CLIENTS, "intitule": COMPTES[COMPTE_CLIENTS], "libelle": libelle, "debit": Decimal("0"), "credit": paiement.montant},
    ]



# ------------------------------------------------------------------
# Acomptes de location encaissés, pas encore repris comme paiement d'une facture
# ------------------------------------------------------------------
class EncaissementAcompte:
    """
    Acompte de location reçu (caisse si espèces, sinon banque).
      - location pas encore facturée : débit caisse/banque / crédit 460000 Acomptes reçus ;
      - facture émise avant la reprise des acomptes (montant payé sans mode) : contrepartie 400000 Clients.
    Même interface que PaiementFacture pour la page Caisse et banque et le journal comptable.
    """

    def __init__(self, location, montant, facture=None):
        self.location = location
        self.facture = facture
        self.montant = montant
        self.date = location.date_acompte
        self.mode = location.mode_acompte
        self.reference = str(_("Acompte location"))
        self.cree_par = None
        self.pk = None

    @property
    def est_especes(self):
        return self.mode == "ESPECES"

    def get_mode_display(self):
        return self.location.get_mode_acompte_display()

    @property
    def compte(self):
        return compte_tresorerie(self.mode)

    @property
    def piece(self):
        return (self.facture.numero if self.facture else "") or str(_("Acompte location"))

    def ecritures(self):
        tresorerie = compte_tresorerie(self.mode)
        contrepartie = COMPTE_CLIENTS if self.facture else COMPTE_ACOMPTES
        locataire = self.location.locataire
        libelle = " – ".join(filter(None, [
            self.facture.numero if self.facture else "",
            str(_("Acompte location")),
            str(locataire) if locataire else "",
            str(self.location.voiture_exemplaire or ""),
        ]))
        return [
            {"compte": tresorerie, "intitule": COMPTES[tresorerie], "libelle": libelle, "debit": self.montant, "credit": Decimal("0")},
            {"compte": contrepartie, "intitule": COMPTES[contrepartie], "libelle": libelle, "debit": Decimal("0"), "credit": self.montant},
        ]


def acomptes_locations_encaisses(societe, debut=None, fin=None, annee=None, mois=None):
    """Acomptes de location reçus qui ne sont pas (encore) un paiement détaillé d'une facture."""
    from django.apps import apps
    Location = apps.get_model("voiture_location", "Location")

    qs = (Location.objects.filter(societe=societe, acompte=True, montant_acompte__gt=0, date_acompte__isnull=False)
          .exclude(paiements_acompte__role_location="ACOMPTE")
          .select_related("voiture_exemplaire", "client", "societe_cliente", "client_pilotage")
          .prefetch_related("factures", "factures__paiements")
          .order_by("date_acompte"))
    if debut:
        qs = qs.filter(date_acompte__gte=debut)
    if fin:
        qs = qs.filter(date_acompte__lte=fin)
    if annee:
        qs = qs.filter(date_acompte__year=annee)
    if mois:
        qs = qs.filter(date_acompte__month=mois)

    resultat = []
    non_ventile = {}
    for location in qs:
        montant = Decimal(location.montant_acompte).quantize(Decimal("0.01"))
        facture = location.facture_emise
        if facture is not None:
            if facture.client_est_societe:
                continue
            # Facture émise sans reprise de l'acompte : seul le montant payé « sans mode » vient de l'acompte
            reste = non_ventile.setdefault(facture.pk, facture.montant_non_ventile)
            montant = min(montant, reste)
            if montant <= 0:
                continue
            non_ventile[facture.pk] = reste - montant
        resultat.append(EncaissementAcompte(location, montant, facture))
    return resultat



# ------------------------------------------------------------------
# Cautions de location : réception (caisse / banque → 488000) et restitution (488000 → caisse / banque).
# La retenue est un paiement de la facture de dommages (PaiementFacture mode CAUTION : 488000 → 400000).
# ------------------------------------------------------------------
class MouvementCaution:
    """Même interface que PaiementFacture / EncaissementAcompte (page Caisse et banque, journal, trésorerie)."""

    def __init__(self, location, sens):
        self.location = location
        self.sens = sens                                   # "RECEPTION" ou "RESTITUTION"
        self.facture = None
        self.cree_par = None
        self.pk = None
        if sens == "RECEPTION":
            self.date = location.caution_date
            self.mode = location.caution_mode
            self.montant = Decimal(location.caution_montant).quantize(Decimal("0.01"))
            self.reference = str(_("Caution location"))
        else:
            self.date = location.caution_date_cloture
            self.mode = location.caution_mode_restitution
            self.montant = -location.caution_restituee      # sortie de caisse / banque
            self.reference = str(_("Restitution caution"))

    @property
    def est_especes(self):
        return self.mode == "ESPECES"

    def get_mode_display(self):
        return dict(self.location._meta.get_field("caution_mode").choices).get(self.mode, self.mode)

    @property
    def compte(self):
        return compte_tresorerie(self.mode)

    @property
    def piece(self):
        return self.reference

    @property
    def libelle(self):
        return " – ".join(filter(None, [self.reference, self.location.nom_locataire,
                                        str(self.location.voiture_exemplaire or "")]))

    def ecritures(self):
        tresorerie = compte_tresorerie(self.mode)
        m = abs(self.montant)
        z = Decimal("0")
        if self.sens == "RECEPTION":
            return [
                {"compte": tresorerie, "intitule": COMPTES[tresorerie], "libelle": self.libelle, "debit": m, "credit": z},
                {"compte": COMPTE_CAUTIONS, "intitule": COMPTES[COMPTE_CAUTIONS], "libelle": self.libelle, "debit": z, "credit": m},
            ]
        return [
            {"compte": COMPTE_CAUTIONS, "intitule": COMPTES[COMPTE_CAUTIONS], "libelle": self.libelle, "debit": m, "credit": z},
            {"compte": tresorerie, "intitule": COMPTES[tresorerie], "libelle": self.libelle, "debit": z, "credit": m},
        ]


def mouvements_cautions(societe, debut=None, fin=None, annee=None, mois=None):
    """Réceptions et restitutions de cautions de location sur la période (montant de la restitution négatif)."""
    from django.apps import apps
    Location = apps.get_model("voiture_location", "Location")
    qs = (Location.objects.filter(societe=societe, caution_montant__gt=0, caution_date__isnull=False)
          .select_related("voiture_exemplaire", "client", "societe_cliente", "client_pilotage__client_particulier"))
    resultat = []
    for location in qs:
        for sens, jour in (("RECEPTION", location.caution_date), ("RESTITUTION", location.caution_date_cloture)):
            if jour is None or (debut and jour < debut) or (fin and jour > fin) or (annee and jour.year != annee) \
                    or (mois and jour.month != mois):
                continue
            m = MouvementCaution(location, sens)
            if m.montant:
                resultat.append(m)
    return sorted(resultat, key=lambda m: m.date)
