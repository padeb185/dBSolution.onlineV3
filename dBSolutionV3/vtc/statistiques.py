"""Statistiques VTC de l'année : chiffres clés et camemberts 3D (page et PDF)."""
from collections import OrderedDict, defaultdict
from datetime import timedelta
from decimal import Decimal

from django.utils.dates import MONTHS, WEEKDAYS
from django.utils.safestring import mark_safe
from django.utils.translation import gettext as _

from .camembert import camembert_3d
from .models import ZERO, r2


def _somme(releves, cle, attr):
    d = OrderedDict()
    for r in releves:
        k = cle(r)
        d[k] = d.get(k, ZERO) + Decimal(getattr(r, attr) or 0)
    return d


def courses_par_jour_semaine(releves):
    """Courses réparties sur les jours couverts par chaque relevé (lundi = 0)."""
    jours = defaultdict(Decimal)
    for r in releves:
        d, f = r.date_debut, (r.date_fin or r.date_debut)
        n = (f - d).days + 1
        if n <= 0:
            continue
        part = Decimal(r.nb_courses or 0) / n
        while d <= f:
            jours[d.weekday()] += part
            d += timedelta(days=1)
    return jours


def evolution(actuel, precedent):
    if not precedent:
        return None
    return r2((Decimal(actuel) - Decimal(precedent)) * 100 / Decimal(precedent))


def statistiques(releves, releves_precedents, fisc, devise="€"):
    from .calculs import totaux
    t = totaux(releves)
    tp = totaux(releves_precedents)
    autre = _("Autres")

    brut_plateforme = _somme(releves, lambda r: str(r.plateforme) if r.plateforme_id else _("Sans plateforme"),
                             "montant_brut")
    courses_chauffeur = _somme(releves, lambda r: str(r.chauffeur), "nb_courses")
    km_vehicule = _somme(releves, lambda r: str(r.vehicule) if r.vehicule_id else _("Sans véhicule"), "km")
    revenu_vehicule = _somme(releves, lambda r: str(r.vehicule) if r.vehicule_id else _("Sans véhicule"),
                             "revenu_societe")
    semaine = courses_par_jour_semaine(releves)
    revenu_mois = _somme(releves, lambda r: r.date_reference.month, "revenu_societe")

    part_chauffeurs = max(t["net"] - t["revenu_societe"], ZERO)
    repartition_ca = [(_("Commissions des plateformes"), t["commission"]),
                      (_("Part des chauffeurs"), part_chauffeurs),
                      (_("Revenu de la société"), t["revenu_societe"])]
    usage = []
    if fisc:
        usage = [(_("Énergie"), fisc["energie"]), (_("Entretien et réparations"), fisc["entretien"]),
                 (_("Assurance et coûts annuels"), fisc["annuels"]), (_("Taxe VTC"), fisc["taxe_vtc"]),
                 (_("Amortissement"), fisc["amortissement"]),
                 (_("Financement (loyers, intérêts)"), fisc.get("financement", ZERO)),
                 (_("Impôt estimé"), fisc["impot"]["total"]),
                 (_("Résultat après impôt"), max(fisc["apres_impot"], ZERO))]

    graphiques = [
        (_("Chiffre d'affaires brut par plateforme"), camembert_3d(list(brut_plateforme.items()), devise, 0,
                                                                     autre=autre)),
        (_("Répartition du chiffre d'affaires"), camembert_3d(repartition_ca, devise, 0, autre=autre)),
        (_("Utilisation du revenu de la société"), camembert_3d(usage, devise, 0, autre=autre)),
        (_("Courses par chauffeur"), camembert_3d(list(courses_chauffeur.items()), "", 0, autre=autre)),
        (_("Courses par jour de la semaine"),
         camembert_3d([(str(WEEKDAYS[j]).capitalize(), semaine.get(j, 0)) for j in range(7)], "", 0, maximum=7)),
        (_("Kilomètres par véhicule"), camembert_3d(list(km_vehicule.items()), "km", 0, autre=autre)),
        (_("Revenu de la société par véhicule"), camembert_3d(list(revenu_vehicule.items()), devise, 0, autre=autre)),
    ]
    graphiques = [{"titre": titre, "svg": mark_safe(svg)} for titre, svg in graphiques if svg]

    # Chiffres clés
    cles = []

    def ajouter(libelle, valeur, detail=""):
        cles.append({"libelle": libelle, "valeur": valeur, "detail": detail})

    def evo(a, b):
        e = evolution(a, b)
        if e is None:
            return ""
        return _("%(e)s %% par rapport à l'année précédente") % {"e": ("+" if e > 0 else "") + _fr(e, 1)}

    ajouter(_("Courses"), _fr(t["nb_courses"], 0), evo(t["nb_courses"], tp["nb_courses"]))
    ajouter(_("Chiffre d'affaires brut HT"), f"{_fr(t['montant_brut'], 2)} {devise}", evo(t["montant_brut"], tp["montant_brut"]))
    ajouter(_("Revenu de la société"), f"{_fr(t['revenu_societe'], 2)} {devise}",
            evo(t["revenu_societe"], tp["revenu_societe"]))
    if t["nb_courses"]:
        ajouter(_("Course moyenne (CA brut HT)"), f"{_fr(t['montant_brut'] / t['nb_courses'], 2)} {devise}")
    if t["commission_pct"] is not None:
        ajouter(_("Commission moyenne des plateformes"), f"{_fr(t['commission_pct'], 1)} %")
    if revenu_mois:
        haut = max(revenu_mois.items(), key=lambda x: x[1])
        bas = min(revenu_mois.items(), key=lambda x: x[1])
        ajouter(_("Meilleur mois"), str(MONTHS[haut[0]]).capitalize(), f"{_fr(haut[1], 2)} {devise}")
        ajouter(_("Mois le plus faible"), str(MONTHS[bas[0]]).capitalize(), f"{_fr(bas[1], 2)} {devise}")
    if semaine:
        j, n = max(semaine.items(), key=lambda x: x[1])
        tot = sum(semaine.values())
        ajouter(_("Jour le plus actif"), str(WEEKDAYS[j]).capitalize(),
                _("%(p)s %% des courses") % {"p": _fr(n * 100 / tot, 1)} if tot else "")
    if courses_chauffeur:
        nom, n = max(courses_chauffeur.items(), key=lambda x: x[1])
        ajouter(_("Chauffeur le plus actif"), nom,
                _("%(n)s courses (%(p)s %%)") % {"n": _fr(n, 0), "p": _fr(n * 100 / t["nb_courses"], 1)}
                if t["nb_courses"] else "")
    if brut_plateforme and t["montant_brut"]:
        nom, v = max(brut_plateforme.items(), key=lambda x: x[1])
        ajouter(_("Plateforme principale"), nom,
                _("%(p)s %% du chiffre d'affaires") % {"p": _fr(v * 100 / t["montant_brut"], 1)})
    if fisc and fisc.get("jours_travailles"):
        ajouter(_("Kilomètres par jour travaillé"), f"{_fr(Decimal(t['km']) / fisc['jours_travailles'], 0)} km")
        ajouter(_("Revenu de la société par jour travaillé"),
                f"{_fr(t['revenu_societe'] / fisc['jours_travailles'], 2)} {devise}")
    if fisc and t["revenu_societe"]:
        ajouter(_("Marge (résultat avant impôt / revenu de la société)"),
                f"{_fr(fisc['resultat'] * 100 / t['revenu_societe'], 1)} %")
    return {"graphiques": graphiques, "chiffres_cles": cles, "totaux": t}


def _fr(v, decimales):
    """Nombre au format de la langue active (séparateur de milliers)."""
    from django.utils.formats import number_format
    return number_format(Decimal(str(v)).quantize(Decimal(1).scaleb(-decimales)), decimales, force_grouping=True)
