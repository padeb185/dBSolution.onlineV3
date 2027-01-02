"""
Pays du tenant (société) : source unique utilisée par la TVA, les factures, Peppol,
les paiements, les ventes / locations, l'énergie et la comptabilité.

    from core.pays import pays_societe, profil_pays
    pays_societe()            -> "BE" (pays du tenant courant)
    pays_societe(societe)     -> pays d'une société donnée
    profil_pays()             -> dict : plan comptable, compta/paie natives, etc.
    etat_societe()            -> "CA" (État du tenant si la société est aux États-Unis, sinon "")

Ordre de résolution : Societe.pays → adresse de la société (code_pays) → BE.
États-Unis : pas de TVA ; le « taux normal » est la sales tax de l'État (Societe.etat, core/etats_us.py).
"""
from django.db import connection
from django.utils.translation import gettext_lazy as _

PAYS_DEFAUT = "BE"

# Taux normal de TVA des pays hors UE gérés comme pays de société (hors États-Unis : sales tax par État)
# Royaume-Uni : VAT 20 % (gov.uk, taux standard ; seuil d'immatriculation 90 000 £)
# Suisse : TVA 8,1 % (taux normal depuis le 1er janvier 2024 ; réduit 2,6 %, hébergement 3,8 %)
TVA_HORS_UE = {"GB": 20, "CH": 8.1}

# Profils nationaux : ce que l'application sait faire nativement pour chaque pays.
# Le pays est celui de la société (nationalité : Societe.pays, sinon adresse). Pays gérés nativement :
# Belgique, Allemagne (ajoutée en premier), France, Royaume-Uni et États-Unis (comptabilité et paie).
# Les autres pays utilisent le profil générique (TVA, factures et Peppol suivent le pays, compta et paie
# restent sur le modèle belge). Moteurs de paie : utilisateurs/paie_pays.py.
PROFILS = {
    # Allemagne (premier pays ajouté) : paie allemande, journal et balance en SKR03.
    # Le bilan reste établi selon le schéma BNB (schéma HGB § 266 / § 275 pas encore disponible).
    "DE": {
        "taxe_nom": _("TVA"),
        "plan_comptable": "SKR03",
        "plan_comptable_nom": _("SKR03 (DATEV Standardkontenrahmen 03)"),
        "comptes_annuels": _("Bilanz § 266 HGB et GuV § 275 HGB (Gesamtkostenverfahren), comptes SKR03, KSt, Soli et Gewerbesteuer estimés"),
        "compta_native": True,
        "paie_native": True,
        "bilan_natif": True,
    },
    # France : journal, balance, comptes de trésorerie et immobilisations en PCG (comptes à 6 chiffres),
    # export FEC (art. A47 A-1 du LPF). Paie française (URSSAF, AGIRC-ARRCO, CSG / CRDS, RGDU, prélèvement
    # à la source). Liasse fiscale pas encore disponible.
    "FR": {
        "taxe_nom": _("TVA"),
        "plan_comptable": "PCG",
        "plan_comptable_nom": _("PCG (Plan comptable général – ANC 2014-03)"),
        "comptes_annuels": _("Schéma BNB (belge) – liasse fiscale française (2050 à 2059) non disponible"),
        "compta_native": True,
        "paie_native": True,
        "bilan_natif": False,
    },
    "BE": {
        "taxe_nom": _("TVA"),
        "plan_comptable": "PCMN",
        "plan_comptable_nom": _("Plan comptable minimum normalisé (PCMN)"),
        "comptes_annuels": _("Schéma BNB (Banque nationale de Belgique)"),
        "compta_native": True,
        "paie_native": True,
        "bilan_natif": True,
    },
    # Royaume-Uni : VAT 20 %, nominal codes à 4 chiffres (numérotation Sage 50 usuelle),
    # comptes annuels Companies Act 2006 (balance sheet format 1, P&L format 2), Corporation Tax estimée.
    # Paie PAYE / National Insurance / auto-enrolment / student loans (année fiscale 2026-27).
    "GB": {
        "taxe_nom": _("VAT"),
        "plan_comptable": "UKGAAP",
        "plan_comptable_nom": _("Nominal codes UK (4 chiffres, numérotation Sage 50)"),
        "comptes_annuels": _("Balance sheet et profit and loss account (Companies Act 2006, FRS 102), Corporation Tax estimée"),
        "compta_native": True,
        "paie_native": True,
        "bilan_natif": True,
    },
    # États-Unis : pas de TVA, sales tax fixée par l'État (Societe.etat) + taxes locales.
    # Journal et balance en plan de comptes US GAAP (4 chiffres), sales tax payable au nom de l'État,
    # Balance Sheet / Income Statement US GAAP avec estimation de l'impôt fédéral (21 %) et de l'État.
    # Paie US : retenue fédérale (Pub. 15-T, Form W-4), FICA, FUTA / SUTA, retenue d'État (taux saisi), 401(k).
    "US": {
        "taxe_nom": _("Sales tax"),
        "plan_comptable": "USGAAP",
        "plan_comptable_nom": _("US GAAP (plan de comptes à 4 chiffres)"),
        "comptes_annuels": _("Balance Sheet et Income Statement US GAAP, impôt fédéral et de l'État estimés"),
        "compta_native": True,
        "paie_native": True,
        "bilan_natif": True,
    },
}

# Italie, Grèce, Suisse, Pays-Bas, Luxembourg, Espagne : journal, balance, comptes de trésorerie et contreparties dans le plan
# national (compta/plans_comptables.py) ; comptes annuels nationaux pour NL, LU, ES, IT, GR et CH (les autres : schéma BNB) ; paie
# nationale non disponible.
PROFILS.update({
    "IT": {
        "taxe_nom": _("IVA"),
        "plan_comptable": "PDC_IT",
        "plan_comptable_nom": _("Piano dei conti (6 chiffres, bilancio CEE art. 2424-2425 c.c.)"),
        "comptes_annuels": _("Bilancio d'esercizio (stato patrimoniale art. 2424, conto economico art. 2425 c.c., forma abbreviata art. 2435-bis), IRES et IRAP estimées"),
        "compta_native": True,
        "paie_native": True,
        "bilan_natif": True,
    },
    "GR": {
        "taxe_nom": _("ΦΠΑ"),
        "plan_comptable": "EGLS",
        "plan_comptable_nom": _("ΕΓΛΣ – Ελληνικό Γενικό Λογιστικό Σχέδιο (ΠΔ 1123/1980)"),
        "comptes_annuels": _("Ισολογισμός et κατάσταση αποτελεσμάτων κατά είδος (ν. 4308/2014, modèles Β.1.1 / Β.2.2), impôt sur les sociétés estimé"),
        "compta_native": True,
        "paie_native": True,
        "bilan_natif": True,
    },
    "CH": {
        "taxe_nom": _("TVA"),
        "plan_comptable": "KMU",
        "plan_comptable_nom": _("Plan comptable suisse PME (Kontenrahmen KMU)"),
        "comptes_annuels": _("Bilan et compte de résultat CO (art. 959a / 959b), IFD et impôts cantonaux estimés"),
        "compta_native": True,
        "paie_native": True,
        "bilan_natif": True,
    },
    "NL": {
        "taxe_nom": _("Btw"),
        "plan_comptable": "GBS_NL",
        "plan_comptable_nom": _("Grootboekschema (4 chiffres, schéma décimal usuel)"),
        "comptes_annuels": _("Jaarrekening (titel 9 boek 2 BW, W&V categoriaal), vennootschapsbelasting estimée, export XAF"),
        "compta_native": True,
        "paie_native": True,
        "bilan_natif": True,
    },
    # Luxembourg : PCN (RGD du 12 septembre 2019), déclaration TVA eCDF, bilan et compte de profits et pertes
    # (loi modifiée du 19 décembre 2002), IRC + fonds pour l'emploi + ICC estimés, export FAIA 2.01.
    "LU": {
        "taxe_nom": _("TVA"),
        "plan_comptable": "PCN",
        "plan_comptable_nom": _("PCN – plan comptable normalisé luxembourgeois (RGD du 12 septembre 2019)"),
        "comptes_annuels": _("Bilan et compte de profits et pertes (loi du 19 décembre 2002), IRC et ICC estimés, export FAIA"),
        "compta_native": True,
        "paie_native": True,
        "bilan_natif": True,
    },
    # Espagne : PGC (RD 1514/2007, PGC PYMES RD 1515/2007), balance et cuenta de pérdidas y ganancias modèle PYMES,
    # Impuesto sobre Sociedades estimé (art. 29 et DT 44ª LIS). Paie espagnole non disponible.
    "ES": {
        "taxe_nom": _("IVA"),
        "plan_comptable": "PGC_ES",
        "plan_comptable_nom": _("PGC – Plan General de Contabilidad (RD 1514/2007, PGC PYMES RD 1515/2007)"),
        "comptes_annuels": _("Balance et cuenta de pérdidas y ganancias (modèle PGC PYMES), Impuesto sobre Sociedades estimé"),
        "compta_native": True,
        "paie_native": True,
        "bilan_natif": True,
    },
    # Autriche et Portugal (janvier 2027) : plans dans compta/plans_ue.py, comptes annuels et impôt dans compta/bilan_ue.py.
    # Indépendant et paie nationaux non disponibles.
    "AT": {
        "taxe_nom": _("USt"),
        "plan_comptable": "EKR_AT",
        "plan_comptable_nom": _("Einheitskontenrahmen (EKR) autrichien, 4 chiffres"),
        "comptes_annuels": _("Bilanz § 224 UGB et Gewinn- und Verlustrechnung § 231 UGB, Körperschaftsteuer estimée"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    # Danemark, Suède, Finlande, Irlande : plans dans compta/plans_nord.py, comptes annuels et impôt dans compta/bilan_ue.py.
    "DK": {
        "taxe_nom": _("Moms"),
        "plan_comptable": "STANDARD_DK",
        "plan_comptable_nom": _("Standardkontoplan danois (Erhvervsstyrelsen), 4 chiffres"),
        "comptes_annuels": _("Balance et resultatopgørelse (årsregnskabsloven, klasse B), selskabsskat estimée"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "SE": {
        "taxe_nom": _("Moms"),
        "plan_comptable": "BAS_SE",
        "plan_comptable_nom": _("BAS-kontoplan 2026 (4 chiffres)"),
        "comptes_annuels": _("Balansräkning et resultaträkning (årsredovisningslagen), bolagsskatt estimée"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "FI": {
        "taxe_nom": _("ALV"),
        "plan_comptable": "LIIKEKIRJURI_FI",
        "plan_comptable_nom": _("Liikekirjuri-tilikartta 2026 (4 chiffres)"),
        "comptes_annuels": _("Tase et tuloslaskelma (kirjanpitoasetus), yhteisövero estimée"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "IE": {
        "taxe_nom": _("VAT"),
        "plan_comptable": "SAGE_IE",
        "plan_comptable_nom": _("Nominal codes irlandais (Sage 50, 4 chiffres)"),
        "comptes_annuels": _("Balance sheet et profit and loss account (Companies Act 2014), Corporation Tax estimée"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    # Pologne, Tchéquie, Slovaquie, Hongrie : plans dans compta/plans_centre.py, comptes annuels et impôt dans compta/bilan_ue.py.
    "PL": {
        "taxe_nom": _("VAT"),
        "plan_comptable": "PLAN_PL",
        "plan_comptable_nom": _("Zakładowy plan kont polonais (modèle sp. z o.o., 3 chiffres)"),
        "comptes_annuels": _("Bilans et rachunek zysków i strat porównawczy (ustawa o rachunkowości), CIT estimé"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "CZ": {
        "taxe_nom": _("DPH"),
        "plan_comptable": "OSNOVA_CZ",
        "plan_comptable_nom": _("Účtová osnova pro podnikatele (3 chiffres)"),
        "comptes_annuels": _("Rozvaha et výkaz zisku a ztráty par nature (vyhláška 500/2002 Sb.), DPPO estimée"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "SK": {
        "taxe_nom": _("DPH"),
        "plan_comptable": "OSNOVA_SK",
        "plan_comptable_nom": _("Rámcová účtová osnova pre podnikateľov (3 chiffres)"),
        "comptes_annuels": _("Súvaha et výkaz ziskov a strát par nature, daň z príjmov et minimálna daň estimées"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "HU": {
        "taxe_nom": _("ÁFA"),
        "plan_comptable": "SZAMLAKERET_HU",
        "plan_comptable_nom": _("Egységes számlakeret hongrois (3 chiffres)"),
        "comptes_annuels": _("Mérleg et eredménykimutatás par nature (számviteli törvény), társasági adó estimée"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    # Slovénie, Croatie, Roumanie, Bulgarie : plans dans compta/plans_balkans.py, comptes annuels et impôt dans compta/bilan_ue.py.
    "SI": {
        "taxe_nom": _("DDV"),
        "plan_comptable": "KONTNI_NACRT_SI",
        "plan_comptable_nom": _("Enotni kontni načrt slovène (3 chiffres)"),
        "comptes_annuels": _("Bilanca stanja et izkaz poslovnega izida par nature (ZGD-1), DDPO estimé"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "HR": {
        "taxe_nom": _("PDV"),
        "plan_comptable": "RACUNSKI_PLAN_HR",
        "plan_comptable_nom": _("Računski plan za poduzetnike, modèle RRiF (3 chiffres)"),
        "comptes_annuels": _("Bilanca et račun dobiti i gubitka par nature, porez na dobit estimé"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "RO": {
        "taxe_nom": _("TVA"),
        "plan_comptable": "PLAN_CONTURI_RO",
        "plan_comptable_nom": _("Planul de conturi general roumain (OMFP 1802/2014)"),
        "comptes_annuels": _("Bilanț et cont de profit și pierdere par nature (OMFP 1802/2014), impozit estimé"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "BG": {
        "taxe_nom": _("ДДС"),
        "plan_comptable": "SMETKOPLAN_BG",
        "plan_comptable_nom": _("Individualen smetkoplan bulgare (modèle usuel)"),
        "comptes_annuels": _("Счетоводен баланс et отчет за приходите и разходите par nature, корпоративен данък estimé"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    # Estonie, Lettonie, Lituanie, Chypre, Malte : plans dans compta/plans_baltes.py, comptes annuels et impôt dans compta/bilan_ue.py.
    "EE": {
        "taxe_nom": _("Käibemaks"),
        "plan_comptable": "KONTOPLAAN_EE",
        "plan_comptable_nom": _("Kontoplaan estonien (modèle SmartAccounts, 4 chiffres)"),
        "comptes_annuels": _("Bilanss et kasumiaruanne par nature (skeem 1), impôt sur le bénéfice distribué"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "LV": {
        "taxe_nom": _("PVN"),
        "plan_comptable": "KONTU_PLANS_LV",
        "plan_comptable_nom": _("Kontu plāns letton (4 chiffres)"),
        "comptes_annuels": _("Bilance et peļņas vai zaudējumu aprēķins par nature, UIN sur le bénéfice distribué"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "LT": {
        "taxe_nom": _("PVM"),
        "plan_comptable": "SASKAITU_PLANAS_LT",
        "plan_comptable_nom": _("Pavyzdinis sąskaitų planas lituanien"),
        "comptes_annuels": _("Balansas et pelno (nuostolių) ataskaita, pelno mokestis estimé"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "CY": {
        "taxe_nom": _("VAT"),
        "plan_comptable": "SAGE_CY",
        "plan_comptable_nom": _("Nominal codes (Sage 50, 4 chiffres) – pas de plan national"),
        "comptes_annuels": _("Balance sheet et profit and loss account par nature, corporate income tax estimée"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "MT": {
        "taxe_nom": _("VAT"),
        "plan_comptable": "SAGE_MT",
        "plan_comptable_nom": _("Nominal codes (Sage 50, 4 chiffres) – pas de plan national"),
        "comptes_annuels": _("Balance sheet et profit and loss account par nature, income tax estimée"),
        "compta_native": True,
        "paie_native": False,
        "bilan_natif": True,
    },
    "PT": {
        "taxe_nom": _("IVA"),
        "plan_comptable": "SNC_PT",
        "plan_comptable_nom": _("SNC – Código de Contas (Portaria n.º 218/2015)"),
        "comptes_annuels": _("Balanço et demonstração dos resultados por naturezas (SNC), IRC et derramas estimés"),
        "compta_native": True,
        "paie_native": True,
        "bilan_natif": True,
    },
})

PROFIL_GENERIQUE = {
    "taxe_nom": _("TVA"),
    "plan_comptable": "PCMN",
    "plan_comptable_nom": _("Plan comptable minimum normalisé belge (PCMN) – plan national non disponible"),
    "comptes_annuels": _("Schéma BNB (belge) – modèle national non disponible"),
    "compta_native": False,
    "paie_native": False,
    "bilan_natif": False,
}


def _tva_config():
    from maintenance.choices import TVAConfig
    return TVAConfig


def normaliser_pays(valeur):
    """'be' / 'BE ' / 'Belgique' (non reconnu) → 'BE' ou '' si le code n'est pas géré."""
    code = str(valeur or "").strip()[:2].upper()
    if code == "EL":  # code TVA de la Grèce
        code = "GR"
    TVAConfig = _tva_config()
    return code if code in TVAConfig.TVA_PIECES or code in dict(TVAConfig.PAYS_HORS_UE) else ""


def pays_de_societe(societe):
    """Code pays d'une société, ou '' si indéterminé."""
    if societe is None:
        return ""
    code = normaliser_pays(getattr(societe, "pays", ""))
    if code:
        return code
    try:
        adresse = getattr(societe, "adresse", None)
    except Exception:
        adresse = None
    return normaliser_pays(getattr(adresse, "code_pays", ""))


def societe_courante():
    """Société (tenant) active sur la connexion, ou None (schéma public / hors requête)."""
    tenant = getattr(connection, "tenant", None)
    if tenant is None or not hasattr(tenant, "pk") or not getattr(tenant, "pk", None):
        return None
    return tenant


def etat_societe(societe=None):
    """État (États-Unis) de la société donnée, sinon du tenant courant ; '' hors États-Unis."""
    from core.etats_us import normaliser_etat
    for s in (societe, societe_courante()):
        if s is not None and pays_de_societe(s) == "US":
            return normaliser_etat(getattr(s, "etat", ""))
    return ""


def pays_societe(societe=None, defaut=PAYS_DEFAUT):
    """Pays de la société donnée, sinon du tenant courant, sinon `defaut` (BE)."""
    return pays_de_societe(societe) or pays_de_societe(societe_courante()) or defaut


def pays_tenant_defaut():
    """Valeur par défaut des champs « pays » des modèles : pays du tenant courant."""
    return pays_societe()


def profil_pays(code=None, etat=None):
    code = normaliser_pays(code) or pays_societe()
    profil = dict(PROFILS.get(code, PROFIL_GENERIQUE))
    profil["code"] = code
    profil["nom"] = nom_pays(code)
    profil["etat"] = ""
    profil["etat_nom"] = ""
    if code == "US":
        from core.etats_us import nom_etat, normaliser_etat
        profil["etat"] = normaliser_etat(etat) or etat_societe()
        profil["etat_nom"] = nom_etat(profil["etat"])
    profil["taux_tva_normal"] = taux_tva_normal(code, profil["etat"])
    profil["devise"], profil["devise_symbole"] = devise_pays(code)
    from utilisateurs.paie_pays import regles_paie
    profil["paie_note"] = regles_paie(code).get("note", "")      # paies européennes (utilisateurs/paie_ue)
    return profil


def devise_pays(code=None):
    """(code ISO, symbole) de la devise du pays : EUR / € par défaut, GBP / £, USD / $, CHF."""
    from utilisateurs.paie_pays import devise
    return devise(normaliser_pays(code) or pays_societe())


def nom_pays(code=None):
    code = normaliser_pays(code) or pays_societe()
    return str(dict(_tva_config().PAYS_SOCIETE_CHOICES).get(code, code))


def taux_tva_normal(code=None, etat=None):
    """Taux normal du pays (TVA). États-Unis : sales tax de l'État (`etat`, sinon État du tenant)."""
    TVAConfig = _tva_config()
    code = normaliser_pays(code) or pays_societe()
    if code == "US":
        from core.etats_us import taux_sales_tax, normaliser_etat
        return taux_sales_tax(normaliser_etat(etat) or etat_societe())
    if code in TVA_HORS_UE:
        return TVA_HORS_UE[code]
    return TVAConfig.TVA_PIECES.get(code, TVAConfig.TVA_PIECES[PAYS_DEFAUT])


def taux_tva_defaut():
    """Taux de TVA normal du pays du tenant courant (défaut des champs « taux de TVA »).
    Belgique 21 %, Allemagne 19 %, France 20 %, Pays-Bas 21 %, Luxembourg 17 %…"""
    from decimal import Decimal
    return Decimal(str(taux_tva_normal(pays_societe()))).quantize(Decimal("0.01"))


def compta_native(code=None):
    return profil_pays(code)["compta_native"]


def paie_native(code=None):
    return profil_pays(code)["paie_native"]


def nom_pays_tenant():
    """Nom du pays du tenant courant (valeur initiale des champs « pays » des adresses)."""
    return nom_pays(pays_societe())


# ======================================================================
# TRI ALPHABÉTIQUE DES LISTES DE PAYS (listes déroulantes)
# ======================================================================
def _cle_tri(libelle, langue=None):
    """
    Clé de tri propre à chaque langue de l'application (fr, en, nl, de, it, el, es) :
      - accents ignorés (é = e, à = a, ï = i…), casse ignorée ;
      - allemand : ä, ö, ü classés comme a, o, u et ß comme ss (DIN 5007-1) ;
      - espagnol : ñ est une lettre à part, classée après n (Navarra < Nicaragua < Ñandú < Omán) ;
      - grec : lettres grecques conservées (ordre α … ω), accents (tonos) ignorés, ς = σ ;
      - ligatures æ, œ = ae, oe.
    """
    import unicodedata
    from django.utils.translation import get_language
    langue = (langue or get_language() or "fr")[:2]
    texte = str(libelle).casefold()
    if langue == "es":
        texte = texte.replace("ñ", "n\uffff")          # après toutes les autres lettres « n… »
    texte = texte.replace("ß", "ss").replace("æ", "ae").replace("œ", "oe").replace("ς", "σ")
    texte = "".join(c for c in unicodedata.normalize("NFD", texte) if not unicodedata.combining(c))
    return unicodedata.normalize("NFC", texte)


def trier_choix_pays(choix):
    """
    Choix (valeur, libellé) triés par libellé, sans tenir compte des accents ni de la casse, dans la langue active
    (les libellés traduits sont triés au moment de l'affichage). L'option vide reste en tête, « Autre » en fin.
    """
    choix = list(choix)
    vides = [c for c in choix if c[0] in ("", None)]
    # « Autre » (valeur AUTRE / OTHER…) en dernier, quelle que soit la langue
    autres = [c for c in choix if c[0] not in ("", None) and str(c[0]).casefold() in ("autre", "autres", "other", "xx")]
    reste = [c for c in choix if c not in vides and c not in autres]
    return vides + sorted(reste, key=lambda c: _cle_tri(c[1])) + autres


def _est_champ_pays(champ):
    nom = getattr(champ, "name", "") or ""
    return bool(getattr(champ, "choices", None)) and (nom == "pays" or nom.endswith("_pays") or nom.startswith("pays_"))


def brancher_tri_pays():
    """
    Tous les champs « pays » des modèles (plaque, pays de TVA, acheteur, carburant…) : liste déroulante triée par
    ordre alphabétique. Seul le formulaire est trié (la définition du champ, et donc les migrations, ne change pas).
    """
    from django.apps import apps
    for modele in apps.get_models():
        for champ in modele._meta.fields:
            if not _est_champ_pays(champ) or getattr(champ, "_tri_pays", False):
                continue
            origine = champ.formfield

            def formfield(*args, _origine=origine, **kwargs):
                f = _origine(*args, **kwargs)
                if f is not None and hasattr(f, "choices"):
                    # Les formulaires sont construits une seule fois (au démarrage) : le tri est refait à chaque
                    # affichage, dans la langue de l'utilisateur (choix « appelables »).
                    brut = list(f.choices)
                    f.choices = lambda _brut=brut: trier_choix_pays(_brut)
                return f

            champ.formfield = formfield
            champ._tri_pays = True
