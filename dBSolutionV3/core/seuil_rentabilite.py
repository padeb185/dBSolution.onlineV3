"""
Seuil de rentabilité d'un véhicule exploité en VTC / taxi (ou en location) : revenus nets à réaliser par
jour travaillé, par semaine, par mois et par an pour couvrir tous ses coûts. Partagé par CarsCosts
(particulier/vtc.py) et dBSolution (voiture_exemplaire/rentabilite.py).

Coûts :
  - fixes (par an) : assurance, taxes, documents, financement, amortissement, autres frais ;
  - variables (par km) : énergie (carburant, électricité, AdBlue), entretiens, pneus.
Seuil annuel = coûts fixes + coût au km × km par jour × jours travaillés par an ;
par jour travaillé = seuil annuel / jours travaillés ; par semaine = par jour × jours par semaine ;
par mois = seuil annuel / 12.
Exprimé aussi en brut plateforme (net / (1 − commission)), en courses et en heures en ligne quand les moyennes
réelles sont connues, et comparé aux revenus réels moyens de chaque période (marge de sécurité).

Hypothèses par défaut (modifiables) : 5 jours par semaine, 46 semaines par an, km par jour = moyenne réelle,
sinon 150 km.
"""
from decimal import ROUND_HALF_UP, Decimal as D

JOURS_SEMAINE = 5
SEMAINES_AN = 46
KM_JOUR = 150


def _r(x, pas="0.01"):
    return D(x).quantize(D(pas), rounding=ROUND_HALF_UP)


def annualiser(montant, jours_ecoules, jours_annee=365):
    """Coût de la période ramené à l'année (année en cours : prorata des jours écoulés)."""
    if not jours_ecoules:
        return D(0)
    return D(montant) * D(jours_annee) / D(jours_ecoules)


def seuil(couts_fixes_an, cout_km, jours_semaine=None, semaines_an=None, km_jour=None, taux_commission=None,
          net_par_course=None, net_par_heure=None, reel=None):
    """
    {hypotheses, periodes: {jour, semaine, mois, annee: {net, brut, km, courses, heures, reel, ecart, couvert}}}.
    reel : {jour, semaine, mois, annee} revenus nets réels moyens (None si inconnus).
    """
    jours_semaine = D(str(jours_semaine or JOURS_SEMAINE))
    semaines_an = D(str(semaines_an or SEMAINES_AN))
    km_jour = D(str(km_jour or KM_JOUR))
    jours_an = jours_semaine * semaines_an
    fixes, cout_km = D(couts_fixes_an or 0), D(cout_km or 0)
    annee = fixes + cout_km * km_jour * jours_an
    jour = annee / jours_an if jours_an else D(0)
    nets = {"jour": jour, "semaine": jour * jours_semaine, "mois": annee / 12, "annee": annee}
    kms = {"jour": km_jour, "semaine": km_jour * jours_semaine, "mois": km_jour * jours_an / 12,
           "annee": km_jour * jours_an}
    commission = D(str(taux_commission)) / 100 if taux_commission not in (None, "") else None
    reel = reel or {}
    periodes = {}
    for p, net in nets.items():
        r = reel.get(p)
        periodes[p] = {
            "net": _r(net),
            "brut": _r(net / (1 - commission)) if commission is not None and commission < 1 else None,
            "km": int(kms[p]),
            "courses": _r(net / D(str(net_par_course)), "0.1") if net_par_course else None,
            "heures": _r(net / D(str(net_par_heure)), "0.1") if net_par_heure else None,
            "reel": _r(r) if r is not None else None,
            "ecart": _r(D(r) - net) if r is not None else None,
            "couvert": (D(r) >= net) if r is not None else None,
        }
    return {
        "hypotheses": {"jours_semaine": float(jours_semaine), "semaines_an": float(semaines_an),
                       "jours_an": float(jours_an), "km_jour": int(km_jour),
                       "couts_fixes_an": _r(fixes), "cout_km": _r(cout_km, "0.001"),
                       "taux_commission": taux_commission},
        "periodes": periodes,
    }
