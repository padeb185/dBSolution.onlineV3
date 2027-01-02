"""
Simulateur d'achat d'un véhicule pour la société (espace Direction).

Reprend le simulateur de l'application CarsCosts (particulier/simulateur.py : taxes de mise en circulation,
taxe annuelle, immatriculation, prêt, rapport financier) et y ajoute, pour une société :
  • la dévaluation année par année et la valeur de revente espérée : âge + kilométrage + coefficient de
    décote de la marque (core/decote.py) ;
  • l'entretien et les freins sur la durée de détention : intervalles et prix indicatifs × coefficient de
    gamme de la marque (core/plan_entretien.py) ;
  • l'amortissement comptable linéaire, comparé chaque année à la valeur de marché estimée ;
  • le coût au kilomètre, poste par poste.

Tout est indicatif : ce sont des estimations de marché, pas une cote ni un devis.
Les fonctions de calcul de ce module (devaluation, entretien, amortissement, synthese) ne dépendent pas de
Django ; seule simuler_achat() appelle le simulateur CarsCosts.
"""
from decimal import ROUND_HALF_UP, Decimal as D

from . import decote as dc
from . import plan_entretien as pe

ZERO = D("0.00")
# Pays dont le simulateur calcule les taxes (particulier/taxes_belgique.py et taxes_pays.py)
PAYS_AVEC_BAREME = ("BE", "FR", "LU", "NL", "DE", "AT", "ES", "IT", "GB", "CH", "PT", "IE", "DK", "SE", "FI", "NO", "PL", "CZ", "SK",
                    "HU", "SI", "RO", "BG", "GR", "CY", "EE", "LV", "LT", "MC", "US", "CA", "MX")


def r2(x):
    return D(str(x or 0)).quantize(D("0.01"), rounding=ROUND_HALF_UP)


def _dec(d, cle, defaut=0):
    v = d.get(cle)
    if v in (None, ""):
        return D(str(defaut))
    try:
        return D(str(v))
    except Exception:
        return D(str(defaut))


# ------------------------------------------------------------------ Dévaluation et valeur de revente
def devaluation(prix, marque, energie, age_achat=0, km_an=15000, annees=5):
    """
    Valeur de marché estimée à la fin de chaque année de détention.
    Renvoie {coefficient, marque_etude, km_reference, lignes: [{annee, age, km, valeur, perte, decote_pct,
    correction_km_pct}], valeur_finale}.
    Même méthode que core.decote.estimer : résiduel(âge) / résiduel(âge à l'achat), puis correction
    kilométrique sur les km parcourus depuis l'achat. Par prudence, la valeur ne remonte jamais d'une année
    à l'autre (ni au-dessus du prix d'achat), même avec un faible kilométrage.
    """
    prix = D(str(prix or 0))
    age_achat = float(age_achat or 0)
    coef, marque_etude = dc.coefficient_marque(marque)
    depart = dc.residuel(age_achat, energie, coef)
    lignes, precedente = [], prix
    for n in range(1, max(int(annees), 0) + 1):
        rapport = dc.residuel(age_achat + n, energie, coef) / depart
        corr = dc.correction_km(int(km_an * n), n, energie)
        valeur = max(prix * D(str(rapport)) * (1 + corr), prix * dc.PLANCHER)
        valeur = r2(min(valeur, precedente))          # prudence : jamais au-dessus de l'année précédente
        lignes.append({
            "annee": n, "age": round(age_achat + n, 1), "km": int(km_an * n), "valeur": valeur,
            "perte": r2(precedente - valeur),
            "decote_pct": r2((1 - valeur / prix) * 100) if prix else ZERO,
            "correction_km_pct": r2(corr * 100),
        })
        precedente = valeur
    return {
        "coefficient": round(coef, 2), "marque_etude": marque_etude,
        "km_reference": dc.KM_REFERENCE.get(dc.normaliser_energie(energie), dc.KM_REFERENCE_DEFAUT),
        "lignes": lignes, "valeur_finale": lignes[-1]["valeur"] if lignes else r2(prix),
    }


# ------------------------------------------------------------------ Entretien et freins
def _passages(km_debut, km_fin, intervalle):
    """Nombre d'échéances d'intervalle `intervalle` (km) franchies entre km_debut (exclu) et km_fin (inclus)."""
    if not intervalle or intervalle <= 0:
        return 0
    return int(km_fin // intervalle) - int(km_debut // intervalle)


def entretien(marque, energie="essence", km_depart=0, km_an=15000, annees=5, intervalle_km=None,
              courroie=True, freins_avant_km=None, freins_arriere_km=None):
    """
    Entretiens, freins, courroie et pneus prévus sur la durée de détention.
    Règle du « premier des deux » : l'intervalle retenu est le plus court entre l'intervalle kilométrique et
    l'intervalle en mois converti en km au rythme annuel. Le véhicule est supposé entretenu aux échéances
    depuis le km 0 (les échéances déjà dépassées à l'achat ne sont pas comptées).
    Prix : prix indicatif du poste × coefficient de gamme de la marque (plan_entretien.GAMMES).
    Freins : disques et plaquettes avant tous les 60 000 km, arrière tous les 80 000 km, sauf intervalles
    imposés (freins_avant_km, freins_arriere_km).
    """
    km_an = int(km_an or 0)
    km_depart = int(km_depart or 0)
    km_fin = km_depart + int(km_an * float(annees or 0))
    gamme, coef = pe.gamme_marque(marque)
    electrique = dc.normaliser_energie(energie) == "electrique"
    petit_km = int(intervalle_km or pe.POSTES["petit_entretien"][2])
    intervalles = {"petit_entretien": petit_km, "gros_entretien": 2 * petit_km,
                   "freins_avant": int(freins_avant_km) if freins_avant_km else None,
                   "freins_arriere": int(freins_arriere_km) if freins_arriere_km else None}
    lignes, nb_gros = [], 0
    for code in ("gros_entretien", "petit_entretien", "freins_avant", "freins_arriere", "courroie", "pneus"):
        if code == "courroie" and (electrique or not courroie):
            continue
        p = pe.poste(code, intervalle_km=intervalles.get(code), marque=marque)
        effectif = p["intervalle_km"]
        if p["intervalle_mois"] and km_an:
            effectif = min(effectif, int(km_an * p["intervalle_mois"] / 12))
        nombre = _passages(km_depart, km_fin, effectif)
        if code == "gros_entretien":
            nb_gros = nombre
        elif code == "petit_entretien":
            nombre = max(nombre - nb_gros, 0)          # un gros entretien comprend le petit
        lignes.append({
            "code": code, "libelle": p["libelle"], "couleur": p["couleur"], "intervalle_km": effectif,
            "nombre": nombre, "cout_unitaire": p["cout"], "total": r2(p["cout"] * nombre),
            "freins": code.startswith("freins"),
        })
    ordre = ["petit_entretien", "gros_entretien", "freins_avant", "freins_arriere", "courroie", "pneus"]
    lignes.sort(key=lambda l: ordre.index(l["code"]))
    total = r2(sum((l["total"] for l in lignes), ZERO))
    freins = r2(sum((l["total"] for l in lignes if l["freins"]), ZERO))
    km_total = km_fin - km_depart
    annees_d = D(str(annees or 0))
    return {
        "gamme": gamme, "coefficient": coef, "lignes": lignes, "total": total, "total_freins": freins,
        "par_an": r2(total / annees_d) if annees_d else ZERO,
        "par_km": (total / km_total).quantize(D("0.001")) if km_total else None,
        "km_depart": km_depart, "km_fin": km_fin,
    }


# ------------------------------------------------------------------ Amortissement comptable
def amortissement(prix, duree_ans, valeurs_marche=()):
    """
    Amortissement linéaire sur duree_ans années (base : prix saisi, sans valeur résiduelle comptable).
    valeurs_marche : valeur de marché estimée en fin d'année 1, 2… ; l'écart (marché − valeur nette
    comptable) est la plus-value (+) ou moins-value (−) si le véhicule était revendu cette année-là.
    Le tableau couvre la plus longue des deux durées (amortissement, détention).
    """
    prix = D(str(prix or 0))
    duree = max(int(duree_ans or 0), 0)
    dotation = r2(prix / duree) if duree else ZERO
    lignes, cumul = [], ZERO
    for n in range(1, max(duree, len(valeurs_marche)) + 1):
        dot = ZERO
        if n <= duree:
            dot = r2(prix - cumul) if n == duree else dotation       # dernière année : solde
        cumul = r2(cumul + dot)
        vnc = r2(prix - cumul)
        marche = valeurs_marche[n - 1] if n <= len(valeurs_marche) else None
        lignes.append({"annee": n, "dotation": dot, "cumul": cumul, "vnc": vnc, "marche": marche,
                       "ecart": r2(marche - vnc) if marche is not None else None})
    return {"duree": duree, "dotation_annuelle": dotation, "taux_pct": r2(D(100) / duree) if duree else ZERO,
            "lignes": lignes}


# ------------------------------------------------------------------ Synthèse au kilomètre
def synthese(postes, revente, annees, km_an):
    """Coût total, coût net de la revente, par an, par mois et par km ; part de chaque poste au km."""
    annees = D(str(annees or 0))
    km_total = D(str(km_an or 0)) * annees
    total = r2(sum((p["montant"] for p in postes), ZERO))
    net = r2(total - D(str(revente or 0)))
    for p in postes:
        p["par_km"] = (p["montant"] / km_total).quantize(D("0.001")) if km_total else None
        p["part_pct"] = r2(p["montant"] / total * 100) if total else ZERO
    return {
        "postes": postes, "cout_total": total, "valeur_revente": r2(revente), "cout_net": net,
        "km_total": int(km_total),
        "par_an": r2(net / annees) if annees else None,
        "par_mois": r2(net / (annees * 12)) if annees else None,
        "par_km": (net / km_total).quantize(D("0.001")) if km_total else None,
    }


# ------------------------------------------------------------------ Simulation complète
def simuler_achat(d):
    """
    d : hypothèses (dict du formulaire). Renvoie le résultat du simulateur CarsCosts (taxes, prêt, rapport)
    complété par : devaluation, entretien, amortissement et cout_km.
    Montants imposés à la main : valeur_revente et entretien_an remplacent les estimations.
    """
    from django.utils.translation import gettext as _
    from particulier.simulateur import simuler

    prix = _dec(d, "prix")
    marque = (d.get("marque") or "").strip()
    energie = d.get("energie") or "essence"
    age = float(_dec(d, "age"))
    annees = _dec(d, "annees_detention", 5)
    km_an = int(_dec(d, "km_an", 15000))
    km_depart = int(_dec(d, "km_actuel"))

    deval = devaluation(prix, marque, energie, age, km_an, int(annees))
    revente_estimee = deval["valeur_finale"]
    revente_imposee = d.get("valeur_revente") not in (None, "")
    revente = r2(d["valeur_revente"]) if revente_imposee else revente_estimee

    ent = entretien(marque, energie, km_depart, km_an, annees, int(_dec(d, "intervalle_entretien_km")) or None,
                    bool(d.get("courroie")), int(_dec(d, "freins_avant_km")) or None,
                    int(_dec(d, "freins_arriere_km")) or None)
    for l in ent["lignes"]:
        l["libelle"] = _(l["libelle"])
    entretien_impose = d.get("entretien_an") not in (None, "")
    entretien_an = r2(d["entretien_an"]) if entretien_impose else ent["par_an"]

    donnees = {k: v for k, v in d.items() if v not in (None, "")}
    donnees.update({"valeur_revente": str(revente), "entretien_an": str(entretien_an)})
    res = simuler(donnees)

    # Coût au kilomètre : la dévaluation remplace le prix d'achat (le prix est récupéré en partie à la revente)
    postes = [{"code": "devaluation", "libelle": _("Dévaluation (prix d'achat − valeur de revente)"),
               "montant": r2(prix - revente)}]
    postes += [{**p, "montant": D(str(p["montant"]))} for p in res["rapport"]["postes"] if p["code"] != "prix"]
    res["cout_km"] = synthese([p for p in postes if p["montant"]], 0, annees, km_an)
    res["devaluation"] = {**deval, "valeur_retenue": revente, "imposee": revente_imposee,
                          "perte_totale": r2(prix - revente),
                          "perte_pct": r2((prix - revente) / prix * 100) if prix else ZERO}
    gammes = {"economique": _("économique"), "generaliste": _("généraliste"), "premium": _("premium"),
              "sport": _("sport"), "exception": _("exception"), "moyenne": _("moyenne (marque non classée)")}
    res["entretien"] = {**ent, "impose": entretien_impose, "retenu_an": entretien_an,
                        "gamme_libelle": gammes.get(ent["gamme"], ent["gamme"])}
    res["amortissement"] = amortissement(prix, int(_dec(d, "duree_amortissement", 5)),
                                         [l["valeur"] for l in deval["lignes"]])
    pays = (d.get("pays") or "").upper()
    res["pays"] = {"code": pays, "sans_bareme": pays not in PAYS_AVEC_BAREME,
                   "taxes_saisies": d.get("force_taxes_achat") not in (None, "")
                   or d.get("force_annuel") not in (None, "")}
    res["hypotheses"] = {"prix": r2(prix), "marque": marque, "energie": energie, "age": age,
                         "annees": annees, "km_an": km_an, "km_depart": km_depart}
    return res
