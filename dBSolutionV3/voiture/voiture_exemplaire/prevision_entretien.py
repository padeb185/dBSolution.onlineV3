"""
Rappels d'entretien et prévision des frais d'un véhicule de la flotte (moteur commun : core/plan_entretien.py).

Postes : petit entretien, gros entretien (grand / complet), disques et plaquettes avant (60 000 km par défaut)
et arrière (80 000 km), courroie de distribution (moteur à courroie : préconisation constructeur du moteur,
remplacement_courroie_km / remplacement_courroie_ans, sinon 120 000 km ou 6 ans). Intervalles : ceux du véhicule (intervalle d'entretien, intervalle du gros entretien,
intervalles des freins) ; durée : 12 mois (petit) et 24 mois (gros).

Interventions reconnues :
  • petit entretien : entretien atelier « Petit entretien », maintenance externe Entretien / Check-up ;
  • gros entretien  : entretien atelier « Grand entretien » ou « Entretien complet » (remet aussi le petit à zéro) ;
  • freins          : contrôle des freins avec plaquettes ou disques « Remplacé » à l'avant / à l'arrière ;
  • courroie        : intervention « Courroie de distribution » (pièces + main-d'œuvre).

Montants HTVA : pièces + main-d'œuvre de l'intervention (freins : part de l'essieu au prorata des pièces) ou
total HTVA de la facture externe. Sans historique sur le véhicule (petit et gros entretien) : moyenne payée
pour le même modèle dans l'atelier, puis pour la même marque, sinon prix indicatif TVAC × coefficient de la
gamme de la marque, ramené HTVA au taux du pays (core/plan_entretien.py).
"""
from datetime import date
from decimal import Decimal

from django.db.models import Q
from django.utils.translation import gettext as _g

from core import plan_entretien as pe

CODES = ("petit_entretien", "gros_entretien", "freins_avant", "freins_arriere", "courroie")
PIECES_COURROIE = ("courroie_distribution", "galet_enrouleur", "galet_tendeur", "pompe_a_eau", "refroidissement")
TYPES_EXTERNES_PETIT = ("entretien", "checkup")
MOIS = {"petit_entretien": 12, "gros_entretien": 24}


def _jour(maintenance, defaut=None):
    if maintenance is not None and maintenance.date_intervention:
        return maintenance.date_intervention
    if defaut is None:
        return None
    return defaut.date() if hasattr(defaut, "date") else defaut


def _montant(obj, attribut="total_general_avec_main_oeuvre"):
    try:
        v = getattr(obj, attribut)
        v = v() if callable(v) else v
        return Decimal(v or 0)
    except Exception:
        return Decimal(0)


def evenements(ex):
    """{poste: [{"date", "km", "montant"}]} des interventions du véhicule (montants HTVA)."""
    from maintenance.entretien.models import Entretien, TypeEntretien
    from maintenance.freins.models import ControleFreins, EtatOKNotOK

    res = {c: [] for c in CODES}
    for e in (Entretien.objects.filter(Q(voiture_exemplaire=ex) | Q(maintenance__voiture_exemplaire=ex))
              .select_related("maintenance").distinct()):
        if e.type_entretien == TypeEntretien.PETIT:
            code = "petit_entretien"
        elif e.type_entretien in (TypeEntretien.GRAND, TypeEntretien.COMPLET):
            code = "gros_entretien"
        else:
            continue
        jour = _jour(e.maintenance, e.date)
        if jour:
            km = e.kilometres_chassis or (e.maintenance.kilometres_chassis if e.maintenance else None)
            res[code].append({"date": jour, "km": km, "montant": _montant(e) or None})

    remplace = EtatOKNotOK.REMPLACE
    for f in (ControleFreins.objects.filter(Q(voiture_exemplaire=ex) | Q(maintenance__voiture_exemplaire=ex))
              .select_related("maintenance", "main_oeuvre").distinct()):
        avant = remplace in (f.avant_freins_pl_plaquettes_remplacer, f.avant_freins_d_disques_remplacer)
        arriere = remplace in (f.arriere_freins_pl_plaquettes_remplacer, f.arriere_freins_d_disques_remplacer)
        if not (avant or arriere):
            continue
        jour = _jour(f.maintenance, f.date)
        km = f.kilometrage_controle_brake or (f.maintenance.kilometres_chassis if f.maintenance else None)

        def pieces(prefixe):
            total = Decimal(0)
            for piece in ("pl", "d"):
                champ_etat = f"{prefixe}_freins_{piece}_{'plaquettes' if piece == 'pl' else 'disques'}_remplacer"
                if getattr(f, champ_etat) == remplace:
                    total += Decimal(getattr(f, f"{prefixe}_freins_{piece}_quantite") or 0) * \
                        Decimal(getattr(f, f"{prefixe}_freins_{piece}_prix") or 0)
            return total

        p_av, p_ar = pieces("avant") if avant else Decimal(0), pieces("arriere") if arriere else Decimal(0)
        mo = _montant(f, "cout_main_oeuvre")
        somme = p_av + p_ar
        if somme:
            part_av = p_av / somme
        elif avant and arriere:
            part_av = Decimal("0.5")
        else:
            part_av = Decimal(1) if avant else Decimal(0)
        if jour and avant:
            m = p_av + mo * part_av
            res["freins_avant"].append({"date": jour, "km": km, "montant": pe.arrondi(m) if m else None})
        if jour and arriere:
            m = p_ar + mo * (1 - part_av)
            res["freins_arriere"].append({"date": jour, "km": km, "montant": pe.arrondi(m) if m else None})

    try:
        from maintenance.autres_interventions.moteur.courroie.models import CourroieDistribution
        for c in (CourroieDistribution.objects.filter(Q(voiture_exemplaire=ex) | Q(maintenance__voiture_exemplaire=ex))
                  .select_related("maintenance").distinct()):
            jour = _jour(c.maintenance, c.date)
            if not jour:
                continue
            pieces = sum((Decimal(getattr(c, f"{x}_prix", 0) or 0) * Decimal(getattr(c, f"{x}_quantite", 1) or 1)
                          for x in PIECES_COURROIE if getattr(c, f"{x}_prix", None)), Decimal(0))
            m = pieces + _montant(c, "cout_main_oeuvre")
            km = c.kilometres_chassis or (c.maintenance.kilometres_chassis if c.maintenance else None)
            res["courroie"].append({"date": jour, "km": km, "montant": pe.arrondi(m) if m else None})
    except Exception:
        pass
    try:
        from maintenance.maintenance_externe.models import MaintenanceExterne
        for m in MaintenanceExterne.objects.filter(voiture_exemplaire=ex, type_maintenance__in=TYPES_EXTERNES_PETIT):
            res["petit_entretien"].append({"date": m.date_facture, "km": m.kilometrage,
                                           "montant": Decimal(m.total_htva or 0) or None})
    except Exception:
        pass
    for liste in res.values():
        liste.sort(key=lambda x: (x["date"], x["km"] or 0))
    return res


REFERENCES_MAX = 60                     # interventions les plus récentes prises en compte par groupe


def _societe(ex):
    return ex.client.societe if ex.client_id and ex.client else ex.societe


def references(ex):
    """{poste: {"modele": (moyenne HTVA, n), "marque": (moyenne HTVA, n)}} des petits et gros entretiens
    faits par l'atelier sur les autres véhicules du même modèle / de la même marque."""
    from maintenance.entretien.models import Entretien, TypeEntretien
    modele = ex.voiture_modele
    if modele is None:
        return {}
    societe = _societe(ex)
    base = (Entretien.objects.exclude(voiture_exemplaire=ex)
            .filter(Q(voiture_exemplaire__client__societe=societe)
                    | Q(voiture_exemplaire__client__isnull=True, voiture_exemplaire__societe=societe))
            .select_related("main_oeuvre").order_by("-id"))
    types = {"petit_entretien": [TypeEntretien.PETIT],
             "gros_entretien": [TypeEntretien.GRAND, TypeEntretien.COMPLET]}
    res = {}
    for code, liste in types.items():
        res[code] = {}
        for niveau, filtre in (("modele", Q(voiture_exemplaire__voiture_modele=modele)),
                               ("marque", Q(voiture_exemplaire__voiture_modele__voiture_marque=modele.voiture_marque))):
            montants = [m for m in (_montant(e) for e in base.filter(filtre, type_entretien__in=liste)[:REFERENCES_MAX])
                        if m > 0]
            if montants:
                res[code][niveau] = (sum(montants) / len(montants), len(montants))
    return res


def points_km(ex):
    from maintenance.models import Maintenance
    return list(Maintenance.objects.filter(voiture_exemplaire=ex, kilometres_chassis__isnull=False)
                .values_list("date_intervention", "kilometres_chassis"))


def origine(ex):
    if ex.date_mise_en_circulation:
        return {"date": ex.date_mise_en_circulation, "km": 0}
    if ex.annee_production:
        return {"date": date(ex.annee_production, 1, 1), "km": 0}
    return None


def courroie(ex):
    """(km, mois) du remplacement de la courroie de distribution, ou None si aucun moteur à courroie."""
    moteurs = [m for m in ex.moteurs.all() if m.a_courroie]
    if not moteurs:
        return None
    km, ans = moteurs[0].remplacement_courroie()
    if not km and not ans:
        km, mois = pe.POSTES["courroie"][2], pe.POSTES["courroie"][3]
        return km, mois
    return km, (ans * 12 if ans else None)


def intervalles(ex):
    petit = ex.intervalle_entretien
    return {
        "petit_entretien": petit,
        "gros_entretien": ex.intervalle_gros_entretien or petit * 2,
        "freins_avant": ex.intervalle_freins_avant or pe.POSTES["freins_avant"][2],
        "freins_arriere": ex.intervalle_freins_arriere or pe.POSTES["freins_arriere"][2],
    }


def postes(ex, evts=None):
    from core.pays import taux_tva_defaut
    evts = evts if evts is not None else evenements(ex)
    km = intervalles(ex)
    mois = dict(MOIS)
    c = courroie(ex)
    codes = CODES if c else tuple(x for x in CODES if x != "courroie")
    if c:
        km["courroie"], mois["courroie"] = c
    orig = origine(ex)
    coef = 1 + Decimal(taux_tva_defaut()) / 100
    modele = ex.voiture_modele
    marque = getattr(getattr(modele, "voiture_marque", None), "nom_marque", "") if modele else ""
    refs = references(ex)
    res = []
    for code in codes:
        p = pe.poste(code, km[code] or 0, mois.get(code) or 0, historique=evts[code], origine=orig,
                     libelle=_g(pe.POSTES[code][0]),
                     remises=evts["gros_entretien"] if code == "petit_entretien" else None,
                     marque=marque, references=refs.get(code))
        if p["source_cout"] == "indicatif":                   # prix indicatif TVAC → HTVA
            p["cout"] = pe.arrondi(p["prix_indicatif"] / coef)
        p["prix_indicatif_htva"] = pe.arrondi(p["prix_indicatif"] / coef)
        res.append(p)
    return res


def prevision(ex, horizon_mois=36, simuler_km=None, simuler_date=None):
    liste = postes(ex)
    km_actuel = ex.kilometres_chassis or 0
    res = pe.plan_complet(liste, km_actuel, points_km(ex), horizon_mois=horizon_mois)
    if simuler_km is not None or simuler_date is not None:
        jour = simuler_date or date.today()
        km_sim = simuler_km if simuler_km is not None else \
            pe.km_pour_date(jour, km_actuel, res["km_par_an"] / 365.0, date.today())
        res["simulation"] = {"date": jour, "km": km_sim, "postes": [
            {"code": p["code"], "libelle": p["libelle"], **pe.simulation(p, jour, km_sim)}
            for p in liste if pe.base(p)]}
    return res


def rappels_flotte(exemplaires, horizon_mois=12):
    """Échéances de tous les véhicules (les plus urgentes d'abord) et frais prévus de la flotte par année."""
    ordre = {"en_retard": 0, "proche": 1, "a_venir": 2, "inconnu": 3}
    lignes, par_annee, total = [], {}, Decimal(0)
    compte = {"en_retard": 0, "proche": 0}
    for ex in exemplaires:
        liste = postes(ex)
        km_actuel = ex.kilometres_chassis or 0
        kmj, _s = pe.km_par_jour(points_km(ex) + [(date.today(), km_actuel)])
        for p in liste:
            if not pe.base(p):
                continue
            prochaine = pe.prochaine(p, km_actuel, kmj)
            if prochaine["statut"] in compte:
                compte[prochaine["statut"]] += 1
            lignes.append({"exemplaire": ex, "poste": p, "prochaine": prochaine})
        prev = pe.prevision(liste, km_actuel, kmj, horizon_mois=horizon_mois)
        for a in prev["par_annee"]:
            par_annee[a["annee"]] = par_annee.get(a["annee"], Decimal(0)) + a["total"]
        total += prev["total"]
    lignes.sort(key=lambda l: (ordre.get(l["prochaine"]["statut"], 9), l["prochaine"]["date_prevue"] or date.max))
    return {"lignes": lignes, "compte": compte, "total": pe.arrondi(total),
            "par_annee": [{"annee": a, "total": pe.arrondi(v)} for a, v in sorted(par_annee.items())],
            "horizon_mois": horizon_mois}
