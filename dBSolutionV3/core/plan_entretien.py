"""
Prévision d'entretien commune (dBSolution et CarsCosts particulier) : rappels, frais à venir et
calcul de l'entretien fait trop tôt (« fait avant l'échéance »).

Postes suivis (règle du « premier des deux » : kilométrage ou durée) :
  • petit entretien  : vidange + filtre à huile — intervalle du véhicule (15 000 km par défaut), 12 mois ;
  • gros entretien   : grande révision (filtres à air, habitacle, carburant, bougies…) — 2 × l'intervalle
                       du petit entretien, 24 mois ; il comprend le petit entretien (remise à zéro) ;
  • freins avant     : disques + plaquettes avant — 60 000 km ;
  • freins arrière   : disques + plaquettes arrière — 80 000 km ;
  • courroie         : distribution (facultatif, fourni par l'appelant).

Coût estimé d'une opération, dans cet ordre :
  1. le dernier montant payé pour ce poste sur le véhicule ;
  2. la moyenne payée pour le même modèle (autres véhicules : au moins 2 interventions) ;
  3. la moyenne payée pour la même marque (au moins 3 interventions) ;
  4. le prix indicatif ci-dessous × le coefficient de la gamme de la marque.
Prix indicatifs TVAC d'un véhicule moyen toutes marques (Europe 2025-2026) :
  • petit entretien 350 € : révision constructeur avec vidange et filtres (prix moyen d'une révision
    générale en France en 2025 : 352 €, baromètre idGarages) ;
  • gros entretien 650 € : révision complète (filtres à air, habitacle, carburant, bougies, liquide de
    frein…) ;
  • disques + plaquettes avant 250 €, arrière 200 € ; courroie de distribution 600 €.
Coefficients de gamme (repères de marché : révision standard ≈ 312 € chez Renault / Citroën et ≈ 530 € chez
BMW / Audi, rapport BMW / Renault de 1,5 à 2,5 selon l'opération ; Dacia ≈ 20 % sous Renault) :
économique 0,7 · généraliste 0,9 · premium 1,5 · sport 2,5 · exception 4. Les gammes sport et exception
sont des estimations, remplacées par l'historique dès les premières interventions.

Fait avant l'échéance : la part de durée de vie non utilisée est la plus grande des deux parts
consommées (km ou temps) retirée de 1 ; la perte vaut le coût × cette part. L'échéance suivante repart
toujours du kilométrage et de la date réels de l'intervention.

Module sans dépendance Django (testable seul).
"""
import calendar
from collections import OrderedDict
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal

ZERO = Decimal("0.00")


def _(texte):
    """Marque les libellés pour la traduction (traduits par l'appelant avec gettext)."""
    return texte


KM_AN_DEFAUT = 15000                 # kilométrage annuel retenu quand l'historique ne suffit pas
SEUIL_JOURS = 30                     # « bientôt » : échéance dans les 30 jours…
SEUIL_KM = 1500                      # … ou dans les 1 500 km
FUSION_JOURS = 60                    # petit entretien inclus dans un gros entretien prévu à ± 60 jours

# code : (libellé fr, couleur, km par défaut, mois par défaut, prix indicatif TVAC)
POSTES = OrderedDict([
    ("petit_entretien", (_("Petit entretien"), "#2563eb", 15000, 12, Decimal("350"))),
    ("gros_entretien", (_("Gros entretien"), "#7c3aed", 30000, 24, Decimal("650"))),
    ("freins_avant", (_("Disques et plaquettes avant"), "#dc2626", 60000, None, Decimal("250"))),
    ("freins_arriere", (_("Disques et plaquettes arrière"), "#f97316", 80000, None, Decimal("200"))),
    ("courroie", (_("Courroie de distribution"), "#0891b2", 120000, 72, Decimal("600"))),
    # Pneus sans train encodé : un jeu complet (4 pneus) tous les 40 000 km
    ("pneus", (_("Pneus"), "#16a34a", 40000, None, Decimal("500"))),
])


# Gammes de marques : coefficient appliqué aux prix indicatifs (entretien, freins, courroie)
GAMMES = OrderedDict([
    ("economique", (Decimal("0.7"), ("dacia", "lada", "ssangyong", "kgm", "mg", "byd", "chery", "omoda",
                                     "jaecoo", "leapmotor", "dr", "mahindra", "tata", "great wall", "haval"))),
    ("generaliste", (Decimal("0.9"), ("renault", "peugeot", "citroen", "citroën", "opel", "vauxhall", "fiat",
                                      "ford", "volkswagen", "vw", "seat", "skoda", "škoda", "toyota", "hyundai",
                                      "kia", "nissan", "mazda", "honda", "suzuki", "mitsubishi", "subaru", "smart",
                                      "chevrolet", "dodge", "jeep", "ram", "lancia", "isuzu", "daihatsu",
                                      "abarth", "cupra", "ds", "ds automobiles", "chrysler", "buick", "gmc",
                                      "polestar", "xpeng", "nio", "lynk & co"))),
    ("premium", (Decimal("1.5"), ("bmw", "mercedes", "mercedes-benz", "audi", "volvo", "lexus", "mini",
                                  "jaguar", "land rover", "range rover", "alfa romeo", "infiniti", "genesis",
                                  "tesla", "cadillac", "lincoln", "acura", "lotus", "alpine", "bmw alpina"))),
    ("sport", (Decimal("2.5"), ("porsche", "maserati", "bmw m", "mercedes-amg", "audi rs", "audi sport",
                                "aston martin"))),
    ("exception", (Decimal("4"), ("ferrari", "lamborghini", "mclaren", "bentley", "rolls-royce", "bugatti",
                                  "pagani", "koenigsegg", "rimac", "maybach"))),
])
MIN_REFERENCES = {"modele": 2, "marque": 3}


def gamme_marque(marque):
    """(code de gamme, coefficient) ; ("moyenne", 1) si la marque n'est pas classée."""
    nom = " ".join((marque or "").casefold().split())
    for code, (coef, marques) in GAMMES.items():
        if nom in marques:
            return code, coef
    for code, (coef, marques) in GAMMES.items():        # « Mercedes-Benz Vans », « Land Rover Defender »…
        if any(nom.startswith(m + " ") for m in marques):
            return code, coef
    return "moyenne", Decimal("1")


def arrondi(v):
    return Decimal(v or 0).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def ajouter_mois(d, n):
    m = d.month - 1 + n
    a = d.year + m // 12
    m = m % 12 + 1
    return date(a, m, min(d.day, calendar.monthrange(a, m)[1]))


def mois_decimaux(debut, fin):
    return (fin - debut).days / 30.4375


# ------------------------------------------------------------------ Kilométrage annuel
def km_par_jour(points, aujourdhui=None, km_an_defaut=KM_AN_DEFAUT):
    """
    points : [(date, km)] (relevés, entretiens, compteur actuel). Pente entre le plus ancien point des
    3 dernières années et le plus récent ; au moins 60 jours et une progression positive, sinon le défaut.
    """
    aujourdhui = aujourdhui or date.today()
    pts = sorted({(d, int(k)) for d, k in points if d and k is not None and d <= aujourdhui})
    if len(pts) >= 2:
        limite = ajouter_mois(aujourdhui, -36)
        recents = [p for p in pts if p[0] >= limite] or pts
        debut, fin = recents[0], pts[-1]
        if debut[0] == fin[0] and len(pts) > len(recents):
            debut = pts[-len(recents) - 1]
        jours = (fin[0] - debut[0]).days
        if jours >= 60 and fin[1] > debut[1]:
            return (fin[1] - debut[1]) / jours, "historique"
    return km_an_defaut / 365.0, "defaut"


# ------------------------------------------------------------------ Poste
def poste(code, intervalle_km=None, intervalle_mois=None, cout=None, dernier=None, origine=None,
          historique=None, libelle=None, actif=True, remises=None, marque=None, references=None):
    """
    Description d'un poste suivi.
      dernier    : {"date", "km", "montant"} de la dernière intervention (ou None) ;
      origine    : {"date", "km"} point de départ sans intervention (achat, mise en circulation…) ;
      historique : [{"date", "km", "montant"}] de toutes les interventions (calcul « fait avant ») ;
      cout       : coût imposé ; sinon dernier montant connu, sinon prix indicatif ;
      remises    : [{"date", "km"}] interventions d'un autre poste qui remettent celui-ci à zéro
                   (un gros entretien comprend le petit entretien) ;
      marque     : marque du véhicule (coefficient de gamme du prix indicatif) ;
      references : {"modele": (moyenne, nombre), "marque": (moyenne, nombre)} payés pour ce poste sur
                   d'autres véhicules du même modèle / de la même marque.
    """
    lib, couleur, km_def, mois_def, prix = POSTES[code]
    gamme, coef_gamme = gamme_marque(marque) if code != "pneus" else ("moyenne", Decimal("1"))
    prix = arrondi(prix * coef_gamme)
    references = references or {}
    historique = sorted(historique or ([dernier] if dernier else []),
                        key=lambda e: (e["date"] or date.min, e.get("km") or 0))
    dernier = dernier or (historique[-1] if historique else None)
    remises = sorted((r for r in (remises or []) if r and r.get("date")),
                     key=lambda r: (r["date"], r.get("km") or 0))
    montants = [e["montant"] for e in historique if e.get("montant")]
    if cout is not None:
        cout_retenu, source = arrondi(cout), "impose"
    elif montants:
        cout_retenu, source = arrondi(montants[-1]), "historique"
    else:
        cout_retenu, source = prix, "indicatif"
        for niveau in ("modele", "marque"):
            moyenne, nombre = references.get(niveau) or (None, 0)
            if moyenne and nombre >= MIN_REFERENCES[niveau]:
                cout_retenu, source = arrondi(moyenne), niveau
                break
    return {
        "code": code, "libelle": libelle or lib, "couleur": couleur, "actif": actif,
        "intervalle_km": intervalle_km if intervalle_km is not None else km_def,
        "intervalle_mois": intervalle_mois if intervalle_mois is not None else mois_def,
        "cout": cout_retenu, "source_cout": source, "prix_indicatif": prix,
        "gamme": gamme, "coefficient_gamme": coef_gamme,
        "references": {k: {"moyenne": arrondi(v[0]), "nombre": v[1]} for k, v in references.items() if v and v[0]},
        "dernier": dernier, "origine": origine, "historique": historique, "remises": remises,
    }


def _cle(e):
    return (e["date"] or date.min, e.get("km") or 0)


def base(p):
    """Point de départ de l'échéance : la plus récente des interventions et remises à zéro, sinon l'origine."""
    candidats = [e for e in [p["dernier"]] + p.get("remises", []) if e]
    return max(candidats, key=_cle) if candidats else p["origine"]


def echeances(p, depart=None):
    depart = depart or base(p)
    if not depart:
        return None, None
    jour = ajouter_mois(depart["date"], p["intervalle_mois"]) if p["intervalle_mois"] and depart.get("date") else None
    km = depart["km"] + p["intervalle_km"] if p["intervalle_km"] and depart.get("km") is not None else None
    return jour, km


def date_pour_km(km_cible, km_actuel, kmj, aujourdhui):
    if km_cible is None or not kmj:
        return None
    return aujourdhui + timedelta(days=round((km_cible - km_actuel) / kmj))


def km_pour_date(jour, km_actuel, kmj, aujourdhui):
    return int(round(km_actuel + (jour - aujourdhui).days * kmj))


def prochaine(p, km_actuel, kmj, aujourdhui=None):
    """Prochaine échéance : date et km limites, date et km prévus (le premier des deux), statut."""
    aujourdhui = aujourdhui or date.today()
    ech_date, ech_km = echeances(p)
    par_km = date_pour_km(ech_km, km_actuel, kmj, aujourdhui)
    candidates = [d for d in (ech_date, par_km) if d]
    prevue = min(candidates) if candidates else None
    jours = (prevue - aujourdhui).days if prevue else None
    km_restants = ech_km - km_actuel if ech_km is not None else None
    if prevue is None:
        statut = "inconnu"
    elif (ech_date and ech_date < aujourdhui) or (km_restants is not None and km_restants <= 0):
        statut = "en_retard"
    elif (jours is not None and jours <= SEUIL_JOURS) or (km_restants is not None and km_restants <= SEUIL_KM):
        statut = "proche"
    else:
        statut = "a_venir"
    return {
        "echeance_date": ech_date, "echeance_km": ech_km,
        "date_prevue": max(prevue, aujourdhui) if prevue else None,
        "km_prevu": max(km_pour_date(max(prevue, aujourdhui), km_actuel, kmj, aujourdhui), km_actuel)
        if prevue else None,
        "limite": "km" if prevue and par_km and prevue == par_km else ("date" if prevue else None),
        "jours_restants": jours, "km_restants": km_restants, "statut": statut,
    }


# ------------------------------------------------------------------ Fait avant l'échéance
def anticipation(p, depart, fait_date, fait_km):
    """
    Intervention faite à (fait_date, fait_km) alors que la précédente datait de depart {"date", "km"}.
    Retourne la part consommée, la part perdue (0 si faite à temps ou en retard), les km et mois non
    utilisés et la perte en euros (coût du poste × part perdue) ; « retard » si l'échéance était dépassée.
    """
    parts = []
    km_faits = mois_faits = None
    if p["intervalle_km"] and depart and depart.get("km") is not None and fait_km is not None:
        km_faits = max(fait_km - depart["km"], 0)
        parts.append(km_faits / p["intervalle_km"])
    if p["intervalle_mois"] and depart and depart.get("date") and fait_date:
        mois_faits = max(mois_decimaux(depart["date"], fait_date), 0)
        parts.append(mois_faits / p["intervalle_mois"])
    if not parts:
        return None
    consommee = max(parts)
    perdue = max(0.0, 1 - consommee)
    return {
        "part_consommee": round(consommee * 100, 1),
        "part_perdue": round(perdue * 100, 1),
        "km_faits": km_faits, "mois_faits": round(mois_faits, 1) if mois_faits is not None else None,
        "km_non_utilises": int(round(p["intervalle_km"] * perdue)) if p["intervalle_km"] and perdue else 0,
        "perte": arrondi(p["cout"] * Decimal(str(perdue))),
        "retard": consommee > 1,
        "depassement_km": max(km_faits - p["intervalle_km"], 0)
        if consommee > 1 and p["intervalle_km"] and km_faits is not None else None,
    }


def historique_anticipations(p):
    """Chaque intervention de l'historique comparée à la précédente (la première à l'origine)."""
    lignes, total = [], ZERO
    precedente = p["origine"]
    for e in p["historique"]:
        avant = [r for r in p.get("remises", []) if _cle(r) < _cle(e)]
        candidats = [x for x in [precedente] + avant if x]
        depart = max(candidats, key=lambda x: _cle(x) if x.get("date") else (date.min, 0)) if candidats else None
        calc = anticipation(p, depart, e["date"], e.get("km")) if depart else None
        if calc:
            total += calc["perte"]
        lignes.append({"date": e["date"], "km": e.get("km"), "montant": e.get("montant"), "calcul": calc})
        precedente = e
    return {"lignes": lignes, "perte_totale": arrondi(total)}


def simulation(p, fait_date, fait_km):
    """« Si je le fais à (date, km) » : perte par rapport à l'échéance et prochaine échéance qui en découle."""
    calc = anticipation(p, base(p), fait_date, fait_km)
    suivante = echeances(p, {"date": fait_date, "km": fait_km})
    return {"calcul": calc, "echeance_suivante_date": suivante[0], "echeance_suivante_km": suivante[1]}


# ------------------------------------------------------------------ Prévision des frais
def occurrences(p, km_actuel, kmj, aujourdhui, fin, remises_prevues=()):
    """
    Interventions prévues du poste jusqu'à la date fin. remises_prevues : [(date, km)] d'interventions
    prévues d'un autre poste qui le remettent à zéro (gros entretien pour le petit) ; une échéance qui
    tombe à ± FUSION_JOURS d'une remise, ou après elle, repart de la remise.
    """
    if not p["actif"] or not base(p) or not (p["intervalle_km"] or p["intervalle_mois"]):
        return []
    remises = sorted(remises_prevues)
    res = []
    prochaine_ = prochaine(p, km_actuel, kmj, aujourdhui)
    jour, km = prochaine_["date_prevue"], prochaine_["km_prevu"]
    garde = 0
    while jour and jour <= fin and garde < 80:
        garde += 1
        remise = next((r for r in remises if r[0] <= jour + timedelta(days=FUSION_JOURS)), None)
        if remise:
            remises.remove(remise)
            jour, km = remise                  # intervention comprise dans l'autre poste
            inclus = True
        else:
            inclus = False
            res.append({"code": p["code"], "libelle": p["libelle"], "couleur": p["couleur"],
                        "date": jour, "km": km, "cout": p["cout"], "inclus": False})
        ech_date, ech_km = echeances(p, {"date": jour, "km": km})
        par_km = date_pour_km(ech_km, km_actuel, kmj, aujourdhui)
        suivant = min(d for d in (ech_date, par_km) if d) if (ech_date or par_km) else None
        if suivant is None or (suivant <= jour and not inclus):
            break
        jour, km = max(suivant, jour), km_pour_date(max(suivant, jour), km_actuel, kmj, aujourdhui)
    return res


def prevision(postes, km_actuel, kmj, aujourdhui=None, horizon_mois=36):
    """
    Interventions prévues sur l'horizon, total par année, provision mensuelle et coût au km.
    Un petit entretien prévu à ± FUSION_JOURS d'un gros entretien est inclus dans celui-ci (coût 0).
    """
    aujourdhui = aujourdhui or date.today()
    fin = ajouter_mois(aujourdhui, horizon_mois)
    lignes = []
    gros = next((p for p in postes if p["code"] == "gros_entretien"), None)
    lignes_gros = occurrences(gros, km_actuel, kmj, aujourdhui, fin) if gros else []
    remises = [(l["date"], l["km"]) for l in lignes_gros]
    for p in postes:
        if p is gros:
            lignes += lignes_gros
        else:
            lignes += occurrences(p, km_actuel, kmj, aujourdhui, fin,
                                  remises if p["code"] == "petit_entretien" else ())
    lignes.sort(key=lambda l: (l["date"], l["code"]))
    par_annee, par_poste = OrderedDict(), OrderedDict()
    for l in lignes:
        par_annee[l["date"].year] = par_annee.get(l["date"].year, ZERO) + l["cout"]
        par_poste[l["code"]] = par_poste.get(l["code"], ZERO) + l["cout"]
    total = sum((l["cout"] for l in lignes), ZERO)
    km_horizon = int(round((fin - aujourdhui).days * kmj))
    return {
        "lignes": lignes, "total": arrondi(total),
        "par_annee": [{"annee": a, "total": arrondi(v)} for a, v in par_annee.items()],
        "par_poste": [{"code": c, "libelle": next(p["libelle"] for p in postes if p["code"] == c),
                       "couleur": POSTES[c][1], "total": arrondi(v)} for c, v in par_poste.items()],
        "provision_mensuelle": arrondi(total / horizon_mois) if horizon_mois else ZERO,
        "km_horizon": km_horizon,
        "cout_km": (total / km_horizon).quantize(Decimal("0.001")) if km_horizon else None,
        "horizon_mois": horizon_mois, "fin": fin,
    }


def plan_complet(postes, km_actuel, points_km=(), aujourdhui=None, horizon_mois=36):
    """Tout en un : km/jour, prochaines échéances, historique « fait avant », simulation « maintenant »
    et prévision des frais."""
    aujourdhui = aujourdhui or date.today()
    kmj, source_km = km_par_jour(list(points_km) + [(aujourdhui, km_actuel)], aujourdhui)
    detail = []
    for p in postes:
        if not p["actif"]:
            continue
        detail.append({
            **{k: p[k] for k in ("code", "libelle", "couleur", "intervalle_km", "intervalle_mois", "cout",
                                 "source_cout", "prix_indicatif", "dernier", "origine")},
            **{k: p.get(k) for k in ("gamme", "coefficient_gamme", "references")},
            "prochaine": prochaine(p, km_actuel, kmj, aujourdhui),
            "historique": historique_anticipations(p),
            "si_maintenant": simulation(p, aujourdhui, km_actuel) if base(p) else None,
        })
    return {
        "km_actuel": km_actuel, "km_par_an": int(round(kmj * 365)), "source_km": source_km,
        "postes": detail,
        "prevision": prevision(postes, km_actuel, kmj, aujourdhui, horizon_mois),
        "perte_totale": arrondi(sum((d["historique"]["perte_totale"] for d in detail), ZERO)),
    }
