"""Calculs d'une commande de véhicule neuf (indépendant de Django) : options saisies en texte et prix total."""
from decimal import Decimal, InvalidOperation

ZERO = Decimal("0")


def _montant(texte):
    """« 1 250,50 € » → Decimal("1250.50") ; None si ce n'est pas un montant."""
    t = (texte or "").replace("€", "").replace("\u00a0", "").replace("\u202f", "").replace(" ", "").replace(",", ".")
    if not t:
        return None
    try:
        v = Decimal(t)
    except InvalidOperation:
        return None
    return v if v.is_finite() and v >= 0 else None


def lire_options(texte):
    """Texte « une option par ligne : libellé ; prix » → [{"libelle", "prix"}] (prix en chaîne, « 0 » si absent)."""
    options = []
    for ligne in (texte or "").splitlines():
        ligne = ligne.strip()
        if not ligne:
            continue
        libelle, prix = ligne, ZERO
        if ";" in ligne:
            gauche, droite = ligne.rsplit(";", 1)
            m = _montant(droite)
            if m is not None:
                libelle, prix = gauche.strip(), m
        if libelle:
            options.append({"libelle": libelle[:200], "prix": str(prix.quantize(Decimal("0.01")))})
    return options


def ecrire_options(options):
    """Inverse de lire_options, pour réafficher les options dans le formulaire."""
    lignes = []
    for o in options or []:
        prix = Decimal(str(o.get("prix") or 0))
        lignes.append(f'{o.get("libelle", "")} ; {prix:.2f}'.replace(".", ",") if prix else str(o.get("libelle", "")))
    return "\n".join(lignes)


def total_options(options):
    return sum((Decimal(str(o.get("prix") or 0)) for o in options or []), ZERO)


def prix_total(prix_base, options, remise=ZERO, frais=ZERO):
    """Prix de base + options − remise + frais (livraison, immatriculation…), jamais négatif."""
    total = Decimal(str(prix_base or 0)) + total_options(options) - Decimal(str(remise or 0)) + Decimal(str(frais or 0))
    return max(total, ZERO).quantize(Decimal("0.01"))
