"""
Véhicule d'occasion destiné à la revente : coût de revient, prix de vente, profit et garantie.

    from voiture.voiture_occasion.calculs import synthese
    s = synthese(fiche, rent, vente=vente_emise, frais=fiche.frais.all())

Coût de revient = acquisition (prix d'achat, frais, taxe de mise en circulation, financement)
                  + remise en état (réparations, entretiens et carrosserie jusqu'à la vente)
                  + frais de préparation (transport, contrôle technique, nettoyage, annonce…)
                  + coûts de détention (énergie et coûts annuels pendant le stock)
Profit prévu = prix de vente affiché hors TVA − coût de revient − provision de garantie
Profit réel  = prix de vente facturé hors TVA − coût de revient − frais de vente − interventions après la vente

Fonctions pures (aucun accès à la base) : `rent` est le résultat de voiture_exemplaire.rentabilite.rentabilite().
"""
import calendar
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

ZERO = Decimal("0.00")
CENT = Decimal("100")


def D(x):
    return Decimal(str(x)) if x not in (None, "") else ZERO


def r2(x):
    return D(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def ajouter_mois(jour, mois):
    """Date + n mois (fin de mois respectée : 31/01 + 1 mois = 28 ou 29/02)."""
    if not jour or not mois:
        return None
    total = jour.month - 1 + int(mois)
    annee, m = jour.year + total // 12, total % 12 + 1
    return date(annee, m, min(jour.day, calendar.monthrange(annee, m)[1]))


def garantie(mois, debut, aujourdhui=None, vendu=False):
    """État de la garantie commerciale : aucune, prevue (pas encore vendu), en_cours ou expiree."""
    aujourdhui = aujourdhui or date.today()
    if not mois:
        return {"etat": "aucune", "mois": None, "debut": None, "fin": None, "jours_restants": None}
    if not vendu or not debut:
        return {"etat": "prevue", "mois": int(mois), "debut": None, "fin": None, "jours_restants": None}
    fin = ajouter_mois(debut, mois)
    restants = (fin - aujourdhui).days
    return {"etat": "en_cours" if restants >= 0 else "expiree", "mois": int(mois), "debut": debut, "fin": fin,
            "jours_restants": max(restants, 0)}


def _prix_par_defaut(regime, montant, taux, prix_achat):
    from voiture.voiture_vente.calculs import calculer_prix
    return calculer_prix(regime, montant, True, taux, CENT, prix_achat)


def synthese(fiche, rent, vente=None, frais=(), taux_tva=ZERO, aujourdhui=None, prix=None):
    """
    fiche : VehiculeOccasion ; rent : rentabilite(exemplaire) ; vente : facture de vente ÉMISE ou None ;
    frais : frais de préparation (objets avec .montant_htva) ; prix : fonction de calcul du prix (tests).
    """
    aujourdhui = aujourdhui or date.today()
    prix = prix or _prix_par_defaut
    date_vente = getattr(vente, "date_vente", None) if vente else None

    achat = r2(rent["acquisition"]["total"])
    remise_en_etat, apres_vente = ZERO, ZERO
    for ligne in rent["maintenances"]["lignes"]:
        jour = ligne.get("date")
        if hasattr(jour, "date"):
            jour = jour.date()
        if date_vente and jour and jour > date_vente:
            apres_vente += D(ligne.get("total"))
        else:
            remise_en_etat += D(ligne.get("total"))
    remise_en_etat, apres_vente = r2(remise_en_etat), r2(apres_vente)
    preparation = r2(sum((D(f.montant_htva) for f in frais), ZERO))
    detention = r2(D(rent.get("total_energie")) + D(rent["couts_annuels"]["total"]))
    cout_revient = r2(achat + remise_en_etat + preparation + detention)

    prix_affiche = r2(fiche.prix_affiche) if fiche.prix_affiche else None
    prevu = None
    if prix_affiche:
        p = prix(fiche.regime_tva_prevu, prix_affiche, taux_tva, getattr(fiche.exemplaire, "prix_achat", None))
        provision = r2(fiche.garantie_provision)
        profit = r2(p["htva"] - cout_revient - provision)
        prevu = {"prix_tvac": r2(p["tvac"]), "prix_htva": r2(p["htva"]), "tva": r2(p["tva"]), "provision": provision,
                 "profit": profit,
                 "marge_pct": (profit * CENT / p["htva"]).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP) if p["htva"] else None}

    reel = None
    if vente:
        produit = r2(vente.prix_htva)
        frais_vente = r2(vente.frais_vente_htva)
        profit = r2(produit - cout_revient - frais_vente - apres_vente)
        reel = {"prix_tvac": r2(vente.prix_tvac), "prix_htva": produit, "tva": r2(vente.montant_tva),
                "frais_vente": frais_vente, "garantie": apres_vente, "profit": profit,
                "marge_pct": (profit * CENT / produit).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP) if produit else None,
                "ecart_prix": r2(r2(vente.prix_tvac) - prix_affiche) if prix_affiche else None}

    fin = date_vente or aujourdhui
    jours = max((fin - fiche.date_entree).days, 0) if fiche.date_entree else None
    mois_garantie = getattr(vente, "garantie_mois", None) if vente else fiche.garantie_mois
    debut_garantie = (getattr(vente, "date_livraison", None) or date_vente) if vente else None
    courant = reel or prevu
    return {
        "achat": achat, "remise_en_etat": remise_en_etat, "preparation": preparation, "detention": detention,
        "cout_revient": cout_revient, "apres_vente": apres_vente,
        "prix_affiche": prix_affiche, "prevu": prevu, "reel": reel,
        "vendu": bool(vente), "date_vente": date_vente,
        "profit": courant["profit"] if courant else None,
        "marge_pct": courant["marge_pct"] if courant else None,
        "jours_stock": jours,
        "garantie": garantie(mois_garantie, debut_garantie, aujourdhui, vendu=bool(vente)),
    }
