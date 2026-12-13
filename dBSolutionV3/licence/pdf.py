"""
PDF des licences : récapitulatif de commande (licence actuelle, commande en attente ou configuration simulée)
et facture (copie des factures Stripe, facture ou reçu des paiements enregistrés à la main).
Vendeur : coordonnées du contrat de fourniture en vigueur (ContratFourniture).
"""
from datetime import date
from decimal import Decimal

from django.http import HttpResponse
from django.template.loader import render_to_string
from django.utils.translation import gettext as _

from .prix import arrondi, regime_tva


def vendeur():
    from .models import ContratFourniture
    c = ContratFourniture.en_vigueur()
    if not c:
        return {"nom": "CarsCosts", "forme": "", "bce": "", "tva": "", "adresse": "", "email": "", "site": "carscosts.com"}
    return {"nom": c.fournisseur_nom or "CarsCosts", "forme": c.fournisseur_forme, "bce": c.fournisseur_bce,
            "tva": c.fournisseur_tva, "adresse": c.fournisseur_adresse, "email": c.fournisseur_email,
            "site": c.fournisseur_site or "carscosts.com"}


def client(societe):
    from core.pays import pays_de_societe
    adresse = getattr(societe, "adresse", None)
    return {"nom": societe.nom, "adresse": str(adresse) if adresse else "", "tva": getattr(societe, "numero_tva", "") or "",
            "pays": pays_de_societe(societe) or "", "schema": getattr(societe, "schema_name", "")}


def _tva(societe):
    from core.pays import pays_de_societe
    return regime_tva(pays_de_societe(societe), getattr(societe, "numero_tva", ""))


def contexte_recapitulatif(societe, licence, config, source):
    """source : "actuelle", "attente" ou "choix" (simulation)."""
    from societe.modules import MODULES
    from .configuration import prix
    from .models import PeriodeLicence
    detail = prix(config, societe=societe)
    taux, mention = _tva(societe)
    montant = detail["montant"]
    tva = arrondi(montant * taux / 100)
    jour = date.today()
    titres = {"actuelle": _("Récapitulatif de la licence"), "attente": _("Récapitulatif de commande"),
              "choix": _("Devis de licence")}
    return {
        "titre": titres.get(source, titres["choix"]), "source": source, "jour": jour,
        "reference": f"{getattr(societe, 'schema_name', 'cc')[:12].upper()}-{jour:%Y%m%d}",
        "vendeur": vendeur(), "client": client(societe), "detail": detail, "config": config,
        "periode_libelle": dict(PeriodeLicence.choices).get(config["periode"], config["periode"]),
        "modules": [MODULES[c][0] for c in config["modules"] if c in MODULES],
        "taux_tva": taux, "mention_tva": mention, "montant": montant, "tva": tva, "ttc": arrondi(montant + tva),
        "licence": licence,
    }


def contexte_facture(facture):
    societe = facture.licence.societe
    taux, mention = _tva(societe)
    manuel = facture.stripe_facture.startswith("manuel-")
    if manuel and facture.numero:
        titre = _("Facture")
    elif manuel:
        titre = _("Reçu de paiement")
    else:
        titre = _("Facture (copie)")
    ht = facture.montant_ht
    taux_reel = (arrondi(facture.montant_tva * 100 / ht) if ht else Decimal("0"))
    return {"titre": titre, "facture": facture, "manuel": manuel, "vendeur": vendeur(), "client": client(societe),
            "mention_tva": mention if not facture.montant_tva else "", "taux_tva": taux_reel,
            "payee": facture.statut == "paid"}


def reponse_pdf(gabarit, contexte, nom_fichier):
    from weasyprint import HTML
    html = render_to_string(gabarit, contexte)
    r = HttpResponse(HTML(string=html).write_pdf(), content_type="application/pdf")
    r["Content-Disposition"] = f'inline; filename="{nom_fichier}"'
    return r
