"""
Chauffeur VTC (application des particuliers) : import des relevés des plateformes et rentabilité.

Import CSV (Uber, Bolt, Heetch, FREENOW… ou tableur) :
  - séparateur, encodage et format des nombres (1 234,56 € / 1,234.56 / (12,30)) détectés ;
  - colonnes reconnues par leur nom (français, anglais, néerlandais) : date, montant des courses (brut),
    commission, pourboires, primes, net versé, courses, distance ; l'utilisateur peut corriger l'association ;
  - lignes regroupées par jour et par plateforme : un revenu par jour (référence import:<plateforme>:<jour>),
    remplacé si le même jour est réimporté (pas de doublon).
  Net absent : brut − commission + pourboires + primes ; brut absent : net + commission − pourboires − primes.

Rentabilité (année) : revenus nets (par plateforme, par mois), heures, courses, km en course ; coûts du véhicule
(rapport de calculs.py : énergie, entretiens, assurance, taxes, financement…) et amortissement de l'achat
(déductibilité) ; bénéfice = revenus nets − coûts − amortissement ; revenus et bénéfice par heure et par km.

Net par période (jour, semaine ISO, mois, année) : chaque revenu est réparti également sur les jours de sa période ;
les coûts d'un mois sont répartis sur ses jours, l'amortissement sur les jours de l'année.

Énergie (carburant, électricité, AdBlue) : montants de l'année, TVA déductible et part déductible à l'impôt,
avec les règles du pays d'immatriculation pour un véhicule VTC / taxi (deductibilite.regles_energie_vtc).
"""
import csv
import io
import re
import unicodedata
import calendar
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation

from django.utils.translation import gettext as _

ZERO = Decimal("0.00")
CHAMPS = ("date", "brut", "commission", "pourboires", "bonus", "net", "courses", "distance")

# Noms de colonnes reconnus (minuscules, sans accents) — le premier qui correspond l'emporte
SYNONYMES = {
    "date": ["date", "date/time", "datetime", "date et heure", "date de la course", "trip date", "request time",
             "requested at", "pickup time", "start time", "begin time", "heure de debut", "datum", "tijdstip",
             "date du trajet", "order created", "created"],
    "brut": ["fare", "gross", "gross earnings", "trip fare", "ride price", "price", "prix", "tarif", "prix de la course",
             "montant brut", "brut", "ritprijs", "fare amount", "total fare", "upfront fare", "chiffre d'affaires",
             "ride fare", "prix du trajet"],
    "commission": ["service fee", "uber service fee", "commission", "bolt commission", "platform fee", "frais de service",
                   "frais uber", "commissie", "servicekosten", "fee", "frais de plateforme"],
    "pourboires": ["tip", "tips", "pourboire", "pourboires", "fooi", "fooien", "gratuity"],
    "bonus": ["promotion", "promotions", "bonus", "incentive", "incentives", "prime", "primes", "quest", "boost",
              "surge bonus", "campaign", "campagne"],
    "net": ["your earnings", "earnings", "net earnings", "net", "net payout", "payout", "total earnings", "gains",
            "revenus", "versement", "montant net", "net verdiend", "verdiensten", "total", "paid to you", "total paid"],
    "courses": ["trips", "rides", "courses", "nombre de courses", "ritten", "number of trips", "orders"],
    "distance": ["distance (km)", "distance km", "distance", "km", "trip distance", "kilometres", "kilometers", "afstand"],
}


def _norm(s):
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().lower().strip()
    return re.sub(r"\s+", " ", s.replace("_", " "))


def detecter_colonnes(entetes):
    """{champ: nom de colonne} d'après les synonymes (correspondance exacte, puis « contient »)."""
    normes = {h: _norm(h) for h in entetes}
    choix, pris = {}, set()
    for champ in CHAMPS:
        for passe in ("exacte", "contient"):
            if champ in choix:
                break
            for syn in SYNONYMES[champ]:
                trouve = next((h for h, n in normes.items() if h not in pris and
                               (n == syn if passe == "exacte" else re.search(r"(^|\W)" + re.escape(syn) + r"($|\W)", n))),
                              None)
                if trouve:
                    choix[champ] = trouve
                    pris.add(trouve)
                    break
    return choix


def nombre(valeur):
    """« 1 234,56 € », « 1,234.56 », « (12,30) », « -4.5 » → Decimal ; vide ou illisible → None."""
    s = str(valeur or "").strip()
    if not s:
        return None
    negatif = s.startswith("(") and s.endswith(")") or s.startswith("-") or s.endswith("-")
    s = re.sub(r"[^\d,.\-]", "", s).strip("-")
    if not s:
        return None
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif "," in s:
        entier, _sep, dec = s.rpartition(",")
        s = s.replace(",", ".") if len(dec) != 3 or "," in entier else s.replace(",", "")
    try:
        d = Decimal(s)
    except InvalidOperation:
        return None
    return -d if negatif else d


FORMATS_DATE = ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d", "%d/%m/%Y %H:%M:%S",
                "%d/%m/%Y %H:%M", "%d/%m/%Y", "%d-%m-%Y %H:%M", "%d-%m-%Y", "%d.%m.%Y %H:%M", "%d.%m.%Y")


def lire_date(valeur):
    s = str(valeur or "").strip()
    if not s:
        return None
    s2 = re.sub(r"(\.\d+)?(Z|[+-]\d{2}:?\d{2})$", "", s.replace("T", " ") if re.match(r"\d{4}-\d{2}-\d{2}T", s) else s)
    for f in FORMATS_DATE:
        try:
            return datetime.strptime(s2.strip(), f).date()
        except ValueError:
            continue
    try:
        from dateutil import parser
        return parser.parse(s, dayfirst=True, fuzzy=True).date()
    except (ValueError, OverflowError, ImportError):
        return None


def lire_csv(contenu):
    """(entêtes, lignes dict) d'un fichier CSV (bytes) : encodage et séparateur détectés."""
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            texte = contenu.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    echantillon = texte[:5000]
    try:
        dialecte = csv.Sniffer().sniff(echantillon, delimiters=",;\t|")
        sep = dialecte.delimiter
    except csv.Error:
        sep = max(",;\t", key=echantillon.count)
    lecteur = csv.DictReader(io.StringIO(texte), delimiter=sep)
    entetes = [h for h in (lecteur.fieldnames or []) if h]
    lignes = [l for l in lecteur if any((v or "").strip() for v in l.values() if isinstance(v, str))]
    return entetes, lignes


def apercu(contenu, plateforme, colonnes=None):
    """
    Lecture d'un relevé : colonnes détectées (ou imposées), revenus regroupés par jour, totaux et lignes ignorées.
    Montants négatifs : commission en valeur absolue ; lignes sans date ignorées.
    """
    entetes, lignes = lire_csv(contenu)
    detectees = detecter_colonnes(entetes)
    colonnes = {c: v for c, v in (colonnes or detectees).items() if v in entetes and c in CHAMPS}
    jours, ignorees = {}, 0
    if "date" not in colonnes:
        return {"entetes": entetes, "colonnes": colonnes, "detectees": detectees, "jours": [], "lignes_lues": len(lignes),
                "lignes_ignorees": len(lignes), "erreur": _("Choisissez la colonne de la date.")}
    for l in lignes:
        jour = lire_date(l.get(colonnes["date"]))
        if jour is None:
            ignorees += 1
            continue
        v = {c: nombre(l.get(colonnes[c])) if c in colonnes else None for c in CHAMPS if c != "date"}
        if all(v[c] is None for c in ("brut", "net", "pourboires", "bonus", "commission")):
            ignorees += 1
            continue
        j = jours.setdefault(jour, {"date": jour, "courses": 0, "brut": ZERO, "commission": ZERO, "pourboires": ZERO,
                                    "bonus": ZERO, "net": ZERO, "km": ZERO, "a_net": False, "a_brut": False})
        commission = abs(v["commission"] or ZERO)
        pourboires = abs(v["pourboires"] or ZERO)
        bonus = v["bonus"] or ZERO
        brut, net = v["brut"], v["net"]
        if net is None and brut is not None:
            net = brut - commission + pourboires + bonus
        if brut is None and net is not None:
            brut = net + commission - pourboires - bonus
        j["brut"] += brut or ZERO
        j["net"] += net or ZERO
        j["commission"] += commission
        j["pourboires"] += pourboires
        j["bonus"] += bonus
        j["km"] += v["distance"] or ZERO
        if v["courses"] is not None:
            j["courses"] += int(v["courses"])
        elif (v["brut"] or ZERO) > 0:
            j["courses"] += 1                      # une ligne = une course (relevé détaillé)
    resultat = []
    for jour in sorted(jours):
        j = jours[jour]
        resultat.append({"date": jour.isoformat(), "plateforme": plateforme, "courses": j["courses"] or None,
                         **{c: str(j[c].quantize(Decimal("0.01"))) for c in ("brut", "commission", "pourboires", "bonus", "net")},
                         "km_en_course": int(j["km"]) if j["km"] else None})
    totaux = {c: str(sum((Decimal(r[c]) for r in resultat), ZERO)) for c in ("brut", "commission", "pourboires", "bonus", "net")}
    totaux["courses"] = sum(r["courses"] or 0 for r in resultat)
    return {"entetes": entetes, "colonnes": colonnes, "detectees": detectees, "jours": resultat, "totaux": totaux,
            "lignes_lues": len(lignes), "lignes_ignorees": ignorees, "erreur": None if resultat else
            _("Aucune ligne lisible : vérifiez les colonnes choisies.")}


def importer(vehicule, contenu, plateforme, colonnes=None):
    """Enregistre l'aperçu : un revenu par jour, remplacé s'il existe déjà (même référence). (créés, remplacés)."""
    from .models import RevenuVTC
    a = apercu(contenu, plateforme, colonnes)
    crees = remplaces = 0
    for j in a["jours"]:
        ref = f"import:{plateforme}:{j['date']}"
        champs = {"plateforme": plateforme, "date_debut": j["date"], "date_fin": None, "courses": j["courses"],
                  "brut": j["brut"], "commission": j["commission"], "pourboires": j["pourboires"], "bonus": j["bonus"],
                  "net": j["net"], "km_en_course": j["km_en_course"], "source": "import"}
        obj, cree = RevenuVTC.objects.update_or_create(vehicule=vehicule, reference=ref, defaults=champs)
        crees += cree
        remplaces += not cree
    return {**a, "crees": crees, "remplaces": remplaces}


# ------------------------------------------------------------------ Rentabilité
def _nombre(v, minimum, maximum):
    """Paramètre numérique optionnel borné (None si absent ou invalide)."""
    try:
        x = float(str(v).replace(",", "."))
    except (TypeError, ValueError):
        return None
    return x if minimum <= x <= maximum else None


def seuil_vtc(rapport, amortissement, periodes, tot, annee, aujourdhui, jours_semaine=None, semaines_an=None,
              km_jour=None):
    """Seuil de rentabilité (core/seuil_rentabilite.py) à partir des coûts de l'année et des revenus réels."""
    from core.seuil_rentabilite import annualiser, seuil
    totaux = {k: Decimal(v) for k, v in rapport["couts"]["totaux"].items()}
    variables = sum((totaux.get(k, ZERO) for k in ("energie", "electricite", "entretiens")), ZERO)
    fixes = sum((v for k, v in totaux.items() if k not in ("energie", "electricite", "entretiens")), ZERO)
    debut = date(annee, 1, 1)
    fin = min(date(annee, 12, 31), aujourdhui) if annee == aujourdhui.year else date(annee, 12, 31)
    jours_ecoules = (fin - debut).days + 1
    jours_annee = 366 if calendar.isleap(annee) else 365
    km = Decimal(rapport["kilometres"]["total"] or 0)
    jt = periodes["jour"]["jours_travailles"]
    st = periodes["semaine"]["semaines_travaillees"]
    # Hypothèses observées : jours par semaine et km par jour travaillé
    if jours_semaine is None and jt and st:
        jours_semaine = round(min(jt / st, 7), 1)
    if km_jour is None and jt and km:
        km_jour = int(km / jt)
    net_annee = Decimal(periodes["annee"]["net"])
    reel = {"jour": periodes["jour"]["net_moyen"], "semaine": periodes["semaine"]["net_moyen"],
            "mois": periodes["mois"]["net_moyen"],
            "annee": annualiser(net_annee, jours_ecoules, jours_annee) if net_annee else None}
    commission = (tot["commission"] * 100 / tot["brut"]) if tot["brut"] else None
    return seuil(annualiser(fixes, jours_ecoules, jours_annee) + Decimal(amortissement),
                 (variables / km) if km else ZERO, jours_semaine, semaines_an, km_jour,
                 commission.quantize(Decimal("0.1")) if commission is not None else None,
                 (tot["net"] / tot["courses"]) if tot["courses"] else None,
                 (tot["net"] / tot["heures"]) if tot["heures"] else None,
                 {k: v for k, v in reel.items() if v is not None})


def rentabilite(vehicule, annee=None, aujourdhui=None, jours_semaine=None, semaines_an=None, km_jour=None):
    from . import calculs, deductibilite
    from .models import PlateformeVTC
    aujourdhui = aujourdhui or date.today()
    annee = annee or aujourdhui.year
    rapport = calculs.rapport(vehicule, str(annee), aujourdhui)
    mois = [m["mois"] for m in rapport["couts"]["par_mois"]]
    revenus = [r for r in vehicule.revenus_vtc.all() if r.date_debut.year == annee]
    libelles = dict(PlateformeVTC.choices)

    par_mois = {m: {"mois": m, "net": ZERO, "brut": ZERO, "heures": ZERO, "courses": 0} for m in mois}
    par_plateforme, tot = {}, {"brut": ZERO, "commission": ZERO, "pourboires": ZERO, "bonus": ZERO, "net": ZERO,
                               "heures": ZERO, "courses": 0, "km_en_course": 0}
    for r in revenus:
        net = r.net_effectif
        cle = f"{r.date_debut.year}-{r.date_debut.month:02d}"
        if cle in par_mois:
            pm = par_mois[cle]
            pm["net"] += net
            pm["brut"] += Decimal(r.brut)
            pm["heures"] += Decimal(r.heures_en_ligne or 0)
            pm["courses"] += r.courses or 0
        p = par_plateforme.setdefault(r.plateforme, {"code": r.plateforme, "libelle": str(libelles.get(r.plateforme, r.plateforme)),
                                                     "net": ZERO, "brut": ZERO, "commission": ZERO, "courses": 0, "heures": ZERO})
        p["net"] += net
        p["brut"] += Decimal(r.brut)
        p["commission"] += Decimal(r.commission)
        p["courses"] += r.courses or 0
        p["heures"] += Decimal(r.heures_en_ligne or 0)
        for c in ("brut", "commission", "pourboires", "bonus"):
            tot[c] += Decimal(getattr(r, c) or 0)
        tot["net"] += net
        tot["heures"] += Decimal(r.heures_en_ligne or 0)
        tot["courses"] += r.courses or 0
        tot["km_en_course"] += r.km_en_course or 0

    couts = rapport["couts"]
    km = rapport["kilometres"]["total"] or 0
    # Amortissement de l'achat (comptant / prêt) selon le profil fiscal ; leasing : déjà dans les coûts (financement)
    ded = deductibilite.deductibilite(vehicule, annee, aujourdhui)
    amortissement = sum((Decimal(l["montant"]) for l in ded["lignes"] if l["code"] == "amortissement"), ZERO)
    couts_total = Decimal(couts["total"]) + amortissement
    benefice = tot["net"] - couts_total
    s = lambda x: str(Decimal(x).quantize(Decimal("0.01")))  # noqa: E731
    par = lambda num, den, pas="0.01": str((num / den).quantize(Decimal(pas))) if den else None  # noqa: E731
    couts_mois = {c["mois"]: Decimal(c["total"]) for c in couts["par_mois"]}
    periodes = net_par_periode(revenus, annee, couts_mois, amortissement, aujourdhui)
    return {
        "periodes": periodes,
        "seuil": seuil_vtc(rapport, amortissement, periodes, tot, annee, aujourdhui,
                           _nombre(jours_semaine, 1, 7), _nombre(semaines_an, 1, 52), _nombre(km_jour, 1, 2000)),
        "energie": energie(vehicule, ded),
        "annee": annee,
        "revenus": {**{c: s(tot[c]) for c in ("brut", "commission", "pourboires", "bonus", "net")},
                    "taux_commission": par(tot["commission"] * 100, tot["brut"], "0.1"),
                    "courses": tot["courses"], "heures": s(tot["heures"]), "km_en_course": tot["km_en_course"]},
        "couts": {"vehicule": s(couts["total"]), "amortissement": s(amortissement), "total": s(couts_total),
                  "detail": {k: s(v) for k, v in couts["totaux"].items()}},
        "benefice": s(benefice),
        "marge": par(benefice * 100, tot["net"], "0.1"),
        "km": km,
        "part_km_en_course": par(Decimal(tot["km_en_course"]) * 100, Decimal(km), "0.1") if tot["km_en_course"] else None,
        "par_heure": {"net": par(tot["net"], tot["heures"]), "benefice": par(benefice, tot["heures"])},
        "par_km": {"net": par(tot["net"], Decimal(km), "0.001"), "cout": par(couts_total, Decimal(km), "0.001"),
                   "benefice": par(benefice, Decimal(km), "0.001")},
        "par_course": {"net": par(tot["net"], Decimal(tot["courses"]))},
        "par_plateforme": sorted(({**p, **{c: s(p[c]) for c in ("net", "brut", "commission", "heures")},
                                   "par_heure": par(p["net"], p["heures"])}
                                  for p in par_plateforme.values()), key=lambda p: -Decimal(p["net"])),
        "par_mois": [{"mois": m, "net": s(par_mois[m]["net"]), "couts": s(couts_mois.get(m, ZERO)),
                      "benefice": s(par_mois[m]["net"] - couts_mois.get(m, ZERO)),
                      "heures": s(par_mois[m]["heures"]), "courses": par_mois[m]["courses"]} for m in mois],
        "annees": sorted({r.date_debut.year for r in vehicule.revenus_vtc.all()} | {aujourdhui.year}, reverse=True),
    }


# ------------------------------------------------------------------ Net par jour, semaine, mois, année
def _q(x):
    return str(Decimal(x).quantize(Decimal("0.01")))


def net_par_periode(revenus, annee, couts_mois, amortissement=ZERO, aujourdhui=None):
    """
    Net, coûts et bénéfice par jour (jours avec revenus), par semaine ISO et par mois, total de l'année et moyennes
    (par jour, semaine et mois travaillés). Un revenu sur plusieurs jours est réparti également sur ces jours.
    """
    aujourdhui = aujourdhui or date.today()
    debut = date(annee, 1, 1)
    fin = min(date(annee, 12, 31), aujourdhui) if annee == aujourdhui.year else date(annee, 12, 31)
    jours_annee = 366 if calendar.isleap(annee) else 365

    net_jour = {}
    for r in revenus:
        dernier = r.date_fin if r.date_fin and r.date_fin >= r.date_debut else r.date_debut
        n = (dernier - r.date_debut).days + 1
        part = Decimal(r.net_effectif) / n
        for i in range(n):
            j = r.date_debut + timedelta(days=i)
            if j.year == annee:
                net_jour[j] = net_jour.get(j, ZERO) + part

    def cout_jour(j):
        mois = f"{j.year}-{j.month:02d}"
        # Mois en cours : coûts répartis sur les jours écoulés
        jours = fin.day if (j.year, j.month) == (fin.year, fin.month) else calendar.monthrange(j.year, j.month)[1]
        return (couts_mois.get(mois, ZERO) / jours
                + Decimal(amortissement) / jours_annee)

    # Semaines ISO de l'année (jusqu'à aujourd'hui pour l'année en cours), jours sans revenu compris
    semaines = {}
    j = debut
    while j <= max(fin, debut):
        an, num, _jour = j.isocalendar()
        cle = f"{an}-W{num:02d}"
        s = semaines.setdefault(cle, {"semaine": cle, "debut": j - timedelta(days=j.weekday()), "net": ZERO,
                                      "couts": ZERO, "jours": 0})
        s["net"] += net_jour.get(j, ZERO)
        s["couts"] += cout_jour(j)
        if net_jour.get(j):
            s["jours"] += 1
        j += timedelta(days=1)
    # Revenus après la date limite (saisis en avance) : ajoutés à leur semaine
    for jj, net in net_jour.items():
        if jj > fin:
            an, num, _jour = jj.isocalendar()
            cle = f"{an}-W{num:02d}"
            s = semaines.setdefault(cle, {"semaine": cle, "debut": jj - timedelta(days=jj.weekday()), "net": ZERO,
                                          "couts": ZERO, "jours": 0})
            s["net"] += net
            s["jours"] += 1

    mois = {}
    for jj, net in net_jour.items():
        m = mois.setdefault(jj.month, {"net": ZERO, "jours": 0})
        m["net"] += net
        m["jours"] += 1
    liste_mois = []
    for numero in range(1, 13):
        cle = f"{annee}-{numero:02d}"
        if date(annee, numero, 1) > fin and numero not in mois:
            continue
        net = mois.get(numero, {}).get("net", ZERO)
        dernier_jour = min(date(annee, numero, calendar.monthrange(annee, numero)[1]), fin)
        jours_mois = max((dernier_jour - date(annee, numero, 1)).days + 1, 0)
        couts = couts_mois.get(cle, ZERO) + Decimal(amortissement) * jours_mois / jours_annee
        liste_mois.append({"mois": cle, "net": _q(net), "couts": _q(couts), "benefice": _q(net - couts),
                           "jours": mois.get(numero, {}).get("jours", 0)})

    total_net = sum(net_jour.values(), ZERO)
    # Amortissement compté sur les jours écoulés de l'année (année en cours : jusqu'à aujourd'hui)
    total_couts = sum(couts_mois.values(), ZERO) + Decimal(amortissement) * ((fin - debut).days + 1) / jours_annee
    jours_travailles = len([v for v in net_jour.values() if v])
    semaines_travaillees = len([s for s in semaines.values() if s["jours"]])
    mois_travailles = len([m for m in mois.values() if m["net"]])
    moyenne = lambda total, n: _q(total / n) if n else None  # noqa: E731
    meilleur = max(net_jour.items(), key=lambda kv: kv[1]) if net_jour else None
    meilleure_semaine = max(semaines.values(), key=lambda s: s["net"]) if semaines_travaillees else None
    return {
        "jour": {
            "jours_travailles": jours_travailles,
            "net_moyen": moyenne(total_net, jours_travailles),
            "benefice_moyen": moyenne(total_net - total_couts, jours_travailles),
            "meilleur": {"date": meilleur[0], "net": _q(meilleur[1])} if meilleur else None,
            "liste": [{"date": jj, "net": _q(net), "couts": _q(cout_jour(jj)), "benefice": _q(net - cout_jour(jj))}
                      for jj, net in sorted(net_jour.items(), reverse=True)],
        },
        "semaine": {
            "semaines_travaillees": semaines_travaillees,
            "net_moyen": moyenne(total_net, semaines_travaillees),
            "benefice_moyen": moyenne(total_net - total_couts, semaines_travaillees),
            "meilleure": ({"semaine": meilleure_semaine["semaine"], "net": _q(meilleure_semaine["net"])}
                          if meilleure_semaine else None),
            "liste": [{"semaine": s["semaine"], "debut": s["debut"], "net": _q(s["net"]), "couts": _q(s["couts"]),
                       "benefice": _q(s["net"] - s["couts"]), "jours": s["jours"]}
                      for s in sorted(semaines.values(), key=lambda s: s["semaine"])],
        },
        "mois": {
            "mois_travailles": mois_travailles,
            "net_moyen": moyenne(total_net, mois_travailles),
            "benefice_moyen": moyenne(total_net - total_couts, mois_travailles),
            "liste": liste_mois,
        },
        "annee": {"net": _q(total_net), "couts": _q(total_couts), "benefice": _q(total_net - total_couts),
                  "jours_travailles": jours_travailles},
    }


# ------------------------------------------------------------------ Carburant, électricité, AdBlue
def energie(vehicule, ded):
    """Montants de l'année et déduction (TVA, impôt) du carburant, de l'électricité et de l'AdBlue, règles du pays."""
    from .deductibilite import regles_energie_vtc
    regles = regles_energie_vtc(ded["pays"])
    libelles = {"carburant": _("Carburant"), "electricite": _("Électricité (recharges)"), "adblue": _("AdBlue")}
    lignes = []
    for code in ("carburant", "electricite", "adblue"):
        ls = [l for l in ded["lignes"] if l["code"] == code]
        somme = lambda cle: sum((Decimal(l[cle]) for l in ls), ZERO)  # noqa: E731
        montant, tva = somme("montant"), somme("tva")
        tva_ded, imp = somme("tva_deductible"), somme("deductible_impot")
        taux_tva, taux_impot, notes = regles[code]
        lignes.append({
            "code": code, "libelle": str(libelles[code]),
            "montant": _q(montant), "tva": _q(tva), "tva_deductible": _q(tva_ded), "deductible_impot": _q(imp),
            "taux_tva_regle": taux_tva, "taux_impot_regle": taux_impot,
            "taux_tva_applique": _q(tva_ded * 100 / tva) if tva else None,
            "taux_impot_applique": _q(imp * 100 / (montant - tva_ded)) if montant - tva_ded else None,
            "notes": notes,
        })
    total = lambda cle: _q(sum((Decimal(l[cle]) for l in lignes), ZERO))  # noqa: E731
    return {"pays": ded["pays"], "statut": ded["profil"]["statut"], "usage_pro": ded["profil"]["usage_pro"],
            "lignes": lignes,
            "totaux": {"montant": total("montant"), "tva_deductible": total("tva_deductible"),
                       "deductible_impot": total("deductible_impot")}}
