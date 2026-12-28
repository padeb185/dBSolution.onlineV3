"""
Prix d'une licence : prix de base + prix par utilisateur + prix des modules activés, par mois (HT).

    mensuel = base + utilisateurs × prix utilisateur + Σ prix des modules activés
    annuel  = mensuel × 12 × (1 − remise annuelle)

Utilisateurs : nombre maximum d'utilisateurs de la société (licences achetées), pas les comptes créés.
Modules : Societe.modules (None = tous les modules) ; le socle (véhicules, maintenances…) est compris
dans le prix de base.

TVA (vendeur établi dans LICENCE_PAYS_VENDEUR, Belgique par défaut ; à valider avec le comptable) :
  - client dans le pays du vendeur      → taux normal du vendeur (21 % en Belgique) ;
  - client professionnel d'un autre pays de l'UE (numéro de TVA) → 0 %, autoliquidation (article 196) ;
  - client non assujetti d'un autre pays de l'UE (sans numéro de TVA) → TVA du pays du client
    (services électroniques taxés dans le pays du client, déclaration par le guichet unique OSS).
    Réglage LICENCE_TVA_PAYS_CLIENT = False : taux du vendeur (seuil européen de 10 000 € HT non dépassé) ;
  - client hors UE                       → 0 %, hors champ de la TVA belge.
"""
from decimal import ROUND_HALF_UP, Decimal

from django.conf import settings
from django.utils.translation import gettext as _

CENT = Decimal("0.01")
PAYS_UE = {"AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GR", "EL", "HR", "HU", "IE",
           "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"}


def _dec(v):
    try:
        return Decimal(str(v if v not in (None, "") else 0))
    except Exception:
        return Decimal("0")


def arrondi(v):
    return _dec(v).quantize(CENT, rounding=ROUND_HALF_UP)


def modules_factures(societe):
    from societe.modules import TOUS
    modules = getattr(societe, "modules", None)
    return list(TOUS) if modules is None else [m for m in TOUS if m in modules]


def tarif_pour(societe, general=None):
    """Tarif effectif d'une société : tarif général complété par son tarif particulier (s'il est en vigueur)."""
    from types import SimpleNamespace
    from .models import TarifLicence
    general = general or TarifLicence.courant()
    particulier = None
    licence = getattr(societe, "licence", None) if getattr(societe, "pk", None) else None
    if licence is not None and getattr(licence, "pk", None):
        try:
            particulier = licence.tarif_societe
        except Exception:
            particulier = None
    if particulier is None or not particulier.en_vigueur():
        return general
    return fusionner(general, particulier)


def fusionner(general, p):
    """Tarif général + tarif particulier (objet aux mêmes attributs que TarifLicence)."""
    from types import SimpleNamespace
    if p.prix_module_mensuel is not None:
        par_module = {str(k): v for k, v in (p.prix_par_module or {}).items()}
    else:
        par_module = {str(k): v for k, v in (general.prix_par_module or {}).items()}
        par_module.update({str(k): v for k, v in (p.prix_par_module or {}).items()})
    choisir = lambda a, b: a if a is not None else b
    return SimpleNamespace(
        devise=general.devise,
        prix_base_mensuel=choisir(p.prix_base_mensuel, general.prix_base_mensuel),
        prix_utilisateur_mensuel=choisir(p.prix_utilisateur_mensuel, general.prix_utilisateur_mensuel),
        prix_module_mensuel=choisir(p.prix_module_mensuel, general.prix_module_mensuel),
        prix_par_module=par_module,
        remise_annuelle=choisir(p.remise_annuelle, general.remise_annuelle),
        remise_pourcentage=_dec(p.remise_pourcentage),
        jours_grace=general.jours_grace,
        libre_service=getattr(general, "libre_service", True),
        utilisateurs_max_libre_service=getattr(general, "utilisateurs_max_libre_service", 50),
        particulier=True,
    )


def detail_prix(tarif, nb_utilisateurs, modules, periode="mensuelle", prix_personnalise=None):
    """
    Lignes et totaux HT : {"lignes": [(code, libellé, quantité, prix unitaire mensuel, total mensuel)],
    "mensuel": Decimal, "annuel": Decimal, "periode": …, "montant": prix de la période choisie}.
    prix_personnalise : prix mensuel HT convenu avec la société (remplace le calcul du tarif).
    """
    from societe.modules import MODULES
    if prix_personnalise not in (None, ""):
        mensuel = arrondi(prix_personnalise)
        remise = _dec(tarif.remise_annuelle) / 100
        annuel = arrondi(mensuel * 12 * (1 - remise))
        return {"lignes": [("base", _("Licence (prix convenu)"), 1, mensuel, mensuel)], "mensuel": mensuel,
                "annuel": annuel, "periode": periode, "montant": annuel if periode == "annuelle" else mensuel,
                "devise": tarif.devise, "remise_annuelle": _dec(tarif.remise_annuelle), "personnalise": True}
    lignes = []
    base = arrondi(tarif.prix_base_mensuel)
    lignes.append(("base", _("Licence de base"), 1, base, base))
    n = max(int(nb_utilisateurs or 0), 0)
    pu = arrondi(tarif.prix_utilisateur_mensuel)
    if n:
        lignes.append(("utilisateurs", _("Utilisateurs"), n, pu, arrondi(pu * n)))
    particuliers = {str(k): v for k, v in (tarif.prix_par_module or {}).items()}
    for code in modules:
        prix = arrondi(particuliers.get(code, tarif.prix_module_mensuel))
        if prix:
            libelle = MODULES[code][0] if code in MODULES else code
            lignes.append((f"module:{code}", _("Module « %(module)s »") % {"module": libelle}, 1, prix, prix))
    remise_commerciale = _dec(getattr(tarif, "remise_pourcentage", 0))
    if remise_commerciale:
        sous_total = arrondi(sum(l[4] for l in lignes))
        montant = -arrondi(sous_total * remise_commerciale / 100)
        lignes.append(("remise", _("Remise commerciale (%(p)s %%)") % {"p": f"{remise_commerciale.normalize():f}"},
                       1, montant, montant))
    mensuel = arrondi(sum(l[4] for l in lignes))
    remise = _dec(tarif.remise_annuelle) / 100
    annuel = arrondi(mensuel * 12 * (1 - remise))
    return {"lignes": lignes, "mensuel": mensuel, "annuel": annuel, "periode": periode,
            "montant": annuel if periode == "annuelle" else mensuel, "devise": tarif.devise,
            "remise_annuelle": _dec(tarif.remise_annuelle), "remise_commerciale": remise_commerciale,
            "particulier": bool(getattr(tarif, "particulier", False))}


def prix_societe(societe, tarif=None, periode=None):
    """Prix de la société : tarif général (ou `tarif`) complété par son tarif particulier."""
    tarif = tarif_pour(societe, tarif)
    licence = getattr(societe, "licence", None) if getattr(societe, "pk", None) else None
    periode = periode or getattr(licence, "periode", None) or "mensuelle"
    return detail_prix(tarif, getattr(societe, "max_utilisateurs", 0), modules_factures(societe), periode,
                       getattr(licence, "prix_mensuel_personnalise", None))


def regime_tva(pays_client, numero_tva="", pays_vendeur=None):
    """(taux en %, mention) selon le pays du client (voir l'en-tête du module)."""
    from core.pays import taux_tva_normal
    if not pays_vendeur:
        from .reglages import pays_vendeur as _pays
        try:
            pays_vendeur = _pays()
        except Exception:
            pays_vendeur = getattr(settings, "LICENCE_PAYS_VENDEUR", "BE")
    vendeur = (pays_vendeur or "BE").upper()
    client = (pays_client or "").upper()
    if client == "EL":
        client = "GR"
    if not client or client == vendeur:
        return _dec(taux_tva_normal(vendeur)), ""
    if client in PAYS_UE:
        if (numero_tva or "").strip():
            return Decimal("0"), _("Autoliquidation – article 196 de la directive 2006/112/CE")
        # Particulier / non assujetti d'un autre pays de l'UE : TVA du pays du client (guichet unique OSS)
        if getattr(settings, "LICENCE_TVA_PAYS_CLIENT", True):
            return _dec(taux_tva_normal(client)), _("TVA du pays du client (guichet unique OSS)")
        return _dec(taux_tva_normal(vendeur)), ""
    return Decimal("0"), _("Prestation hors champ de la TVA belge (client établi hors de l'Union européenne)")


def centimes(montant):
    return int((arrondi(montant) * 100).to_integral_value(rounding=ROUND_HALF_UP))
