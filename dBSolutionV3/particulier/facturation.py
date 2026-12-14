# -*- coding: utf-8 -*-
"""
Facturation des abonnements de l'application des particuliers par les stores.

Apple et Google vendent l'abonnement en leur nom (« merchant of record ») : ils encaissent le prix TVAC, déclarent
et reversent la TVA du pays du client, retiennent leur commission sur le prix hors TVA, puis versent le solde
chaque mois. Chaque facturation (premier achat, renouvellement, essai) devient une TransactionStore :

    prix TVAC − TVA (reversée par le store) = prix HTVA ; HTVA × taux de commission = commission ;
    HTVA − commission = net attendu ; « versé » quand le versement du store de la période est enregistré.

Taux de commission (ReglagesStores, modifiables) — sources consultées en décembre 2026 :
  • Apple : 30 % la première année d'un abonnement, 15 % ensuite ; 15 % dès le début pour les membres du
    Small Business Program ; 26 % dans l'Union européenne (nouvelles conditions annoncées le 18 août 2026) —
    apple.com/newsroom, revenuecat.com ;
  • Google Play : 15 % sur les abonnements (depuis le 30 juin 2026 dans l'EEE, au Royaume-Uni et aux États-Unis :
    10 % de frais de service sur le premier million de dollars + 5 % de frais de facturation) —
    support.google.com/googleplay/android-developer/answer/112622.
Prix : Apple transmet le prix payé, la devise et le pays (storefront) dans chaque transaction ; Google ne les
transmet pas dans l'API des abonnements : le tarif de la formule est appliqué et la transaction est marquée
« montant estimé » (à rapprocher du rapport des revenus de la Play Console).
"""
import logging
from datetime import timedelta
from decimal import Decimal, ROUND_HALF_UP

from django.db import transaction as db_transaction
from django.db.models import Count, Q, Sum
from django.utils import timezone

from .models import (AbonnementParticulier, Formule, PeriodeFacturation, ReglagesStores, SourceAbonnement,
                     StatutTransaction, TransactionStore, TypeTransaction, VersementStore)

log = logging.getLogger(__name__)
Q2 = Decimal("0.01")
ZERO = Decimal("0")

PAYS_UE = {"AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GR", "HR", "HU", "IE", "IT", "LT",
           "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"}
# Storefront Apple (ISO 3166-1 alpha-3) → alpha-2
ALPHA3 = {"AUT": "AT", "BEL": "BE", "BGR": "BG", "CYP": "CY", "CZE": "CZ", "DEU": "DE", "DNK": "DK", "EST": "EE",
          "ESP": "ES", "FIN": "FI", "FRA": "FR", "GRC": "GR", "HRV": "HR", "HUN": "HU", "IRL": "IE", "ITA": "IT",
          "LTU": "LT", "LUX": "LU", "LVA": "LV", "MLT": "MT", "NLD": "NL", "POL": "PL", "PRT": "PT", "ROU": "RO",
          "SWE": "SE", "SVN": "SI", "SVK": "SK", "GBR": "GB", "CHE": "CH", "NOR": "NO", "USA": "US", "CAN": "CA",
          "AUS": "AU", "JPN": "JP", "MCO": "MC", "ISL": "IS", "LIE": "LI", "MAR": "MA", "TUR": "TR"}
# TVA hors UE (taux normal) ; États-Unis et Canada : prix affichés hors taxe (taxe ajoutée par le store)
TVA_HORS_UE = {"GB": Decimal("20"), "CH": Decimal("8.1"), "NO": Decimal("25"), "IS": Decimal("24"),
               "LI": Decimal("8.1"), "MC": Decimal("20"), "US": ZERO, "CA": ZERO}


def q(x):
    return Decimal(x).quantize(Q2, rounding=ROUND_HALF_UP)


def pays_alpha2(code):
    code = (code or "").upper()
    return ALPHA3.get(code, code if len(code) == 2 else "")


def taux_tva(pays):
    """Taux normal de TVA du pays du client (None si inconnu)."""
    if not pays:
        return None
    if pays in TVA_HORS_UE:
        return TVA_HORS_UE[pays]
    if pays in PAYS_UE:
        from maintenance.choices import TVAConfig
        t = TVAConfig.TVA_PIECES.get(pays)
        return Decimal(str(t)) if t is not None else None
    return None


def taux_commission(plateforme, pays, date, debut_abonnement, reglages=None):
    """Taux de commission du store pour une facturation (en %)."""
    r = reglages or ReglagesStores.actuels()
    if plateforme == SourceAbonnement.GOOGLE:
        return Decimal(r.google_taux)
    if plateforme != SourceAbonnement.APPLE:
        return ZERO
    if r.apple_petite_entreprise:
        return Decimal(r.apple_taux_reduit)
    if debut_abonnement and date and date >= debut_abonnement + timedelta(days=365):
        return Decimal(r.apple_taux_reduit)
    if pays in PAYS_UE and r.apple_date_ue and date and date.date() >= r.apple_date_ue:
        return Decimal(r.apple_taux_ue)
    return Decimal(r.apple_taux_standard)


def calculer(montant_ttc, taux_tva_pct, taux_com):
    """(TVA, HTVA, commission, net) à partir du prix TVAC."""
    ttc = Decimal(montant_ttc)
    if taux_tva_pct:
        ht = q(ttc * 100 / (100 + Decimal(taux_tva_pct)))
    else:
        ht = q(ttc)
    tva = q(ttc - ht)
    com = q(ht * Decimal(taux_com) / 100)
    return tva, ht, com, q(ht - com)


def _prix_tarif(formule, periode):
    from .abonnements import tarifs
    t = tarifs().get(formule) or {}
    cle = "annuel" if periode == PeriodeFacturation.ANNUEL else "mensuel"
    return Decimal(t.get(cle) or 0), t.get("devise") or "EUR"


def enregistrer(ab, achat, type_tx=None):
    """
    Enregistre (ou met à jour) la facturation décrite par `achat` (dict de abonnements._achat_apple /
    abonnement_google, avec reference_transaction, prix, devise, pays, essai, date_facturation…).
    Idempotent : une ligne par (plateforme, référence de transaction). Renvoie la transaction ou None.
    """
    plateforme = achat.get("source")
    ref = achat.get("reference_transaction")
    if plateforme not in (SourceAbonnement.APPLE, SourceAbonnement.GOOGLE, SourceAbonnement.TEST) or not ref:
        return None
    from .abonnements import formule_du_produit, periode_du_produit
    try:
        formule = formule_du_produit(achat.get("produit", ""))
    except Exception:
        return None
    periode = periode_du_produit(achat.get("produit", ""))
    date = achat.get("date_facturation") or timezone.now()
    pays = pays_alpha2(achat.get("pays"))
    essai = bool(achat.get("essai"))
    estime = achat.get("prix") is None
    if essai:
        prix, devise = ZERO, achat.get("devise") or "EUR"
    elif estime:
        prix, devise = _prix_tarif(formule, periode)
    else:
        prix, devise = Decimal(achat["prix"]), achat.get("devise") or "EUR"
    tva_pct = taux_tva(pays) if pays else None
    if tva_pct is None and estime and not pays:
        tva_pct = taux_tva("BE")       # tarif affiché TVAC belge (pays du client inconnu)
    com_pct = taux_commission(plateforme, pays, date, achat.get("date_debut") or (ab.date_debut if ab else None))
    tva, ht, com, net = calculer(prix, tva_pct, com_pct)
    if type_tx is None:
        if essai:
            type_tx = TypeTransaction.ESSAI
        elif achat.get("renouvellement"):
            type_tx = TypeTransaction.RENOUVELLEMENT
        else:
            type_tx = TypeTransaction.ACHAT
    valeurs = {
        "reference_abonnement": achat.get("reference") or "", "utilisateur": ab.utilisateur if ab else None,
        "type": type_tx, "formule": formule, "periode": periode, "produit": achat.get("produit", ""),
        "date": date, "pays": pays, "devise": devise, "montant_ttc": q(prix), "taux_tva": tva_pct,
        "montant_tva": tva, "montant_ht": ht, "taux_commission": com_pct, "commission": com, "net": net,
        "montant_estime": estime and not essai, "environnement": achat.get("environnement", ""),
    }
    with db_transaction.atomic():
        tx, cree = TransactionStore.objects.select_for_update().get_or_create(
            plateforme=plateforme, reference_transaction=ref, defaults=valeurs)
        if not cree and tx.statut != StatutTransaction.VERSE:
            # Une information plus précise (prix réel Apple) remplace une estimation ; le statut est conservé.
            for k, v in valeurs.items():
                if k == "utilisateur" and v is None:
                    continue
                setattr(tx, k, v)
            tx.save()
        if achat.get("date_revocation"):
            rembourser(tx, achat["date_revocation"])
    return tx


def rembourser(tx, quand=None):
    if tx.statut != StatutTransaction.REMBOURSE:
        tx.statut = StatutTransaction.REMBOURSE
        tx.date_remboursement = quand or timezone.now()
        tx.save(update_fields=["statut", "date_remboursement", "updated_at"])
    return tx


def rembourser_reference(plateforme, reference_transaction, quand=None):
    tx = TransactionStore.objects.filter(plateforme=plateforme, reference_transaction=reference_transaction).first()
    return rembourser(tx, quand) if tx else None


def appliquer_versement(versement):
    """Marque « versées » les transactions encaissées du store sur la période du versement. Renvoie leur nombre."""
    qs = TransactionStore.objects.filter(
        plateforme=versement.plateforme, date__date__gte=versement.periode_debut,
        date__date__lte=versement.periode_fin, statut=StatutTransaction.ATTENDU).exclude(environnement__iexact="sandbox")
    n = qs.update(statut=StatutTransaction.VERSE, versement=versement)
    return n


def annuler_versement(versement):
    return TransactionStore.objects.filter(versement=versement, statut=StatutTransaction.VERSE).update(
        statut=StatutTransaction.ATTENDU, versement=None)


# ------------------------------------------------------------------ rapports
def transactions(debut=None, fin=None, plateforme="", tests=False):
    qs = TransactionStore.objects.select_related("utilisateur", "versement")
    if debut:
        qs = qs.filter(date__date__gte=debut)
    if fin:
        qs = qs.filter(date__date__lte=fin)
    if plateforme:
        qs = qs.filter(plateforme=plateforme)
    if not tests:
        qs = qs.exclude(Q(environnement__iexact="sandbox") | Q(plateforme=SourceAbonnement.TEST))
    return qs


def _somme(qs):
    a = qs.aggregate(n=Count("id"), ttc=Sum("montant_ttc"), tva=Sum("montant_tva"), ht=Sum("montant_ht"),
                     com=Sum("commission"), net=Sum("net"))
    return {k: (v or (0 if k == "n" else ZERO)) for k, v in a.items()}


def totaux(qs):
    """Totaux par devise : encaissé (hors remboursements), remboursé, versé, attendu."""
    res = []
    for devise in sorted(set(qs.values_list("devise", flat=True))):
        d = qs.filter(devise=devise)
        payes = d.exclude(statut=StatutTransaction.REMBOURSE)
        res.append({"devise": devise, **_somme(payes),
                    "rembourse": _somme(d.filter(statut=StatutTransaction.REMBOURSE)),
                    "verse": _somme(d.filter(statut=StatutTransaction.VERSE))["net"],
                    "attendu": _somme(d.filter(statut=StatutTransaction.ATTENDU))["net"],
                    "estimes": payes.filter(montant_estime=True).count()})
    return res


def ventilation(qs, champ, libelles=None):
    """Lignes groupées par `champ` (plateforme, formule, pays, devise…) : nombre et montants."""
    lignes = []
    payes = qs.exclude(statut=StatutTransaction.REMBOURSE)
    for row in (payes.values(champ, "devise").annotate(n=Count("id"), ttc=Sum("montant_ttc"), tva=Sum("montant_tva"),
                                                       com=Sum("commission"), net=Sum("net"))
                .order_by(champ, "devise")):
        cle = row[champ]
        lignes.append({"cle": cle, "libelle": (libelles or {}).get(cle, cle) or "—", **row})
    return lignes


def par_mois(qs, annee):
    from django.db.models.functions import ExtractMonth
    payes = qs.exclude(statut=StatutTransaction.REMBOURSE)
    rows = (payes.annotate(mois=ExtractMonth("date")).values("mois", "devise")
            .annotate(n=Count("id"), ttc=Sum("montant_ttc"), tva=Sum("montant_tva"), com=Sum("commission"),
                      net=Sum("net"))
            .order_by("mois", "devise"))
    return list(rows)


def licences(maintenant=None):
    """Licences (abonnements payants en cours) par formule, plateforme et période."""
    from .abonnements import formule_effective
    maintenant = maintenant or timezone.now()
    payants = AbonnementParticulier.objects.exclude(formule=Formule.GRATUIT).select_related("utilisateur")
    actifs = [a for a in payants if formule_effective(a.utilisateur, a, maintenant) != Formule.GRATUIT]
    res = {"total": len(actifs), "formules": {}, "plateformes": {}, "periodes": {}, "renouvellement_auto": 0}
    for a in actifs:
        res["formules"][a.formule] = res["formules"].get(a.formule, 0) + 1
        res["plateformes"][a.source or "admin"] = res["plateformes"].get(a.source or "admin", 0) + 1
        res["periodes"][a.periode or "—"] = res["periodes"].get(a.periode or "—", 0) + 1
        res["renouvellement_auto"] += 1 if a.renouvellement_auto else 0
    res["formules_lignes"] = [(Formule(f).label, res["formules"].get(f, 0)) for f in
                              (Formule.BRONZE, Formule.SILVER, Formule.GOLD)]
    res["plateformes_lignes"] = [(dict(SourceAbonnement.choices).get(p, p), n) for p, n in
                                 sorted(res["plateformes"].items())]
    res["periodes_lignes"] = [(dict(PeriodeFacturation.choices).get(p, p) if p != "—" else "—", n)
                              for p, n in sorted(res["periodes"].items())]
    return res
