"""
Immobilisation comptable d'une remorque (achat, crédit, leasing financier ; remorque reprise).

Catégorie : matériel roulant 241000 (leasing financier : 252000), nature « Camion, dépanneuse, remorque »,
amortissement linéaire sur la durée choisie (5 ans par défaut) jusqu'à la valeur résiduelle.
Remorque déjà en possession : immobilisation « reprise » (date et valeur d'origine) sans écriture d'achat
ni de paiement ; le plan d'amortissement continue là où il en est (ou est terminé : valeur résiduelle).
⚠ Estimation à faire valider par le comptable.
"""
from decimal import Decimal

from django.utils.translation import gettext as _

D = Decimal
ZERO = D("0.00")


def synchroniser_immobilisation(f):
    """Crée / met à jour / supprime l'immobilisation liée au financement de la remorque."""
    from compta.models import CategorieImmobilisation, Immobilisation, NatureImmobilisation

    r = f.remorque
    doit_exister = f.mode in (f.Mode.ACHAT, f.Mode.CREDIT, f.Mode.LEASING) and f.valeur_htva
    immo = f.immobilisation
    if not doit_exister:
        if immo:
            type(f).objects.filter(pk=f.pk).update(immobilisation=None)
            f.immobilisation = None
            immo.delete()
        return None

    leasing = f.mode == f.Mode.LEASING
    ded = D(f.tva_deductible_effective)
    tva = D(f.valeur_htva) * D(f.taux_tva or 0) / 100
    libelle = " ".join(x for x in (_("Remorque"), r.marque, r.modele) if x)
    valeurs = {
        "societe": r.societe,
        "nature": NatureImmobilisation.CAMION,
        "categorie": CategorieImmobilisation.LOCATION_FINANCEMENT if leasing else CategorieImmobilisation.MATERIEL_ROULANT,
        "libelle": f"{libelle} – {r.immatriculation}"[:200],
        "fournisseur": f.fournisseur,
        "immatriculation": (r.immatriculation or "")[:50],
        "reference_facture": (f.contrat or "")[:100],
        "date_acquisition": f.date_debut,
        "valeur_acquisition": D(f.valeur_htva),
        "taux_tva": ZERO if leasing else D(f.taux_tva or 0),
        "tva_deductible": ded,
        "frais_accessoires": ZERO if leasing else (tva * (1 - ded / 100)).quantize(D("0.01")),
        "valeur_residuelle": D(f.valeur_residuelle_amortissement or 0),
        "methode": Immobilisation.Methode.LINEAIRE,
        "duree_annees": int(f.duree_amortissement_annees or 0),
        "reprise": f.est_reprise,
        "compte_paiement": None if (leasing or f.est_reprise) else f.compte_paiement,
        "date_paiement": None if (leasing or f.est_reprise) else f.date_debut,
        "remarques": _("Créée automatiquement depuis la fiche de la remorque (ne pas modifier ici)."),
    }
    if immo is None:
        immo = Immobilisation.objects.create(**valeurs)
        type(f).objects.filter(pk=f.pk).update(immobilisation=immo)
        f.immobilisation = immo
    else:
        for k, v in valeurs.items():
            setattr(immo, k, v)
        immo.save()
    return immo
