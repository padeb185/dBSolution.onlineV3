"""Contexte du rapport PDF « visuel » de métrologie moteur."""
from django.utils.translation import gettext_lazy as _

from maintenance.rapport_pdf import graphique_cotes, nombre

from .models import REPERES, StatutCote, _verifier


def _c(valeur, mini=None, maxi=None, decimales=2):
    """Cellule : {v, c} — c = « hors », « ok » ou « » (pas de tolérance)."""
    s = _verifier(valeur, mini, maxi)
    return {"v": nombre(valeur, decimales) if valeur is not None else "—",
            "c": "hors" if s == StatutCote.HORS else ("ok" if s == StatutCote.OK else "")}


def _plage(a, b, mini, maxi):
    if a is None:
        return {"v": "—", "c": ""}
    s = [_verifier(x, mini, maxi) for x in (a, b)]
    c = "hors" if StatutCote.HORS in s else ("ok" if StatutCote.OK in s else "")
    return {"v": f"{nombre(a, 2)} – {nombre(b, 2)}", "c": c}


def _paliers(qs, t, k):
    lignes = []
    for p in qs:
        dmin, dmax = t[f"{k}_diametre_min"], t[f"{k}_diametre_max"]
        lignes.append({
            "numero": p.numero, "cylindres": getattr(p, "cylindres", ""), "remarque": p.remarque,
            "cellules": [
                _c(p.section_1_a, dmin, dmax), _c(p.section_1_b, dmin, dmax),
                _c(p.section_2_a, dmin, dmax), _c(p.section_2_b, dmin, dmax),
                _c(p.ovalisation, None, t[f"{k}_ovalisation_max"]), _c(p.conicite, None, t[f"{k}_conicite_max"]),
                _c(p.coussinet_a), _c(p.coussinet_b),
                _plage(p.jeu_min, p.jeu_max, t[f"jeu_{k}_min"], t[f"jeu_{k}_max"]),
            ],
        })
    return lignes


def contexte_pdf(m):
    t = m.tolerances_dict()
    cylindres = list(m.cylindres.all())
    manetons = list(m.manetons.all())
    tourillons = list(m.tourillons.all())
    rotors = list(m.rotors.all())

    # Moteur rotatif (Wankel)
    lignes_rotors = []
    for r in rotors:
        smin, smax = t["stator_largeur_min"], t["stator_largeur_max"]
        lignes_rotors.append({
            "numero": r.numero, "remarque": r.remarque,
            "stator": [_c(getattr(r, f"stator_largeur_{i}"), smin, smax) for i in (1, 2, 3, 4)],
            "ecart": _c(r.stator_largeur_ecart, None, t["stator_largeur_ecart_max"]),
            "trochoide": _c(r.trochoide_usure, None, t["trochoide_usure_max"]),
            "flasques": [_c(r.flasque_avant_usure, None, t["flasque_usure_max"]),
                         _c(r.flasque_arriere_usure, None, t["flasque_usure_max"]),
                         _c(r.flasque_planeite, None, t["flasque_planeite_max"])],
            "rotor": _c(r.rotor_largeur),
            "jeu_lateral": _c(r.jeu_lateral, t["jeu_lateral_rotor_min"], t["jeu_lateral_rotor_max"]),
            "apex": [_c(getattr(r, f"apex_{i}_hauteur"), t["apex_hauteur_min"], None) for i in (1, 2, 3)],
            "jeux": [_c(r.apex_gorge_jeu, None, t["jeu_apex_gorge_max"]),
                     _c(r.apex_longueur_jeu, None, t["jeu_apex_longueur_max"]),
                     _c(r.segment_lateral_gorge_jeu, None, t["jeu_segment_lateral_gorge_max"]),
                     _c(r.segment_lateral_coin_jeu, None, t["jeu_segment_lateral_coin_max"]),
                     _c(r.segment_coin_jeu, None, t["jeu_segment_coin_max"])],
        })

    lignes_cyl = []
    for c in cylindres:
        dmin, dmax = t["chemise_diametre_min"], t["chemise_diametre_max"]
        lignes_cyl.append({
            "numero": c.numero, "remarque": c.remarque,
            "chemise": [_c(getattr(c, f"chemise_{n}"), dmin, dmax)
                        for n in REPERES],
            "ovalisation": _c(c.chemise_ovalisation, None, t["chemise_ovalisation_max"]),
            "conicite": _c(c.chemise_conicite, None, t["chemise_conicite_max"]),
            "piston": [_c(v) for v in c.piston_mesures],
            "piston_ovalisation": _c(c.piston_ovalisation), "piston_conicite": _c(c.piston_conicite),
            "jeux": [_c(j, 0 if j is not None and j < 0 else None) for j in c.jeux_mesures],
            "jeu_piston": _plage(c.jeu_piston_min, c.jeu_piston_max, t["jeu_piston_min"], t["jeu_piston_max"]),
            "segments": [_c(c.segment_feu_jeu, t["segment_feu_min"], t["segment_feu_max"]),
                         _c(c.segment_etancheite_jeu, t["segment_etancheite_min"], t["segment_etancheite_max"]),
                         _c(c.segment_racleur_jeu, t["segment_racleur_min"], t["segment_racleur_max"])],
            "pied_bielle": {"v": f"{nombre(c.pied_bielle_a, 2)} / {nombre(c.pied_bielle_b, 2)}",
                            "c": _c(c.pied_bielle_ovalisation, None, t["pied_bielle_ovalisation_max"])["c"]},
            "axe": _c(c.axe_piston_diametre),
            "jeu_pied": _plage(c.jeu_pied_bielle_min, c.jeu_pied_bielle_max,
                               t["jeu_pied_bielle_min"], t["jeu_pied_bielle_max"]),
            "chambre": c.chambre_combustion_cm3, "taux": c.taux_compression,
        })

    graphiques = []
    g = graphique_cotes(
        [(_("Cyl. %(n)s") % {"n": c.numero}, c.chemise_mesures)
         for c in cylindres],
        t["chemise_diametre_min"], t["chemise_diametre_max"], m.alesage_nominal)
    if g:
        graphiques.append({"titre": _("Alésage des chemises (6 mesures par cylindre)"), "g": g})
    g = graphique_cotes([(_("Cyl. %(n)s") % {"n": c.numero}, [c.jeu_piston_min, c.jeu_piston_max]) for c in cylindres],
                        t["jeu_piston_min"], t["jeu_piston_max"])
    if g:
        graphiques.append({"titre": _("Jeu de jupe piston / chemise (mini et maxi)"), "g": g})
    g = graphique_cotes([(_("Rotor %(n)s") % {"n": r.numero}, r.stator_valeurs) for r in rotors],
                        t["stator_largeur_min"], t["stator_largeur_max"], m.wankel_largeur)
    if g:
        graphiques.append({"titre": _("Largeur des stators (4 mesures par rotor)"), "g": g})
    rot = m.est_rotatif
    for qs, k, titre, lib in ((manetons, "maneton", _("Diamètre des portées de rotor") if rot else _("Diamètre des manetons"),
                               _("Rotor %(n)s") if rot else _("Man. %(n)s")),
                              (tourillons, "tourillon", _("Diamètre des paliers principaux") if rot else _("Diamètre des tourillons"),
                               _("Pal. %(n)s") if rot else _("Tour. %(n)s"))):
        g = graphique_cotes([(lib % {"n": p.numero}, p.valeurs) for p in qs],
                            t[f"{k}_diametre_min"], t[f"{k}_diametre_max"])
        if g:
            graphiques.append({"titre": titre, "g": g})

    hors = m.synthese()
    elements = cylindres + manetons + tourillons + rotors
    nb_controles = sum(len(x.controles()) for x in elements)
    nb_tol = sum(1 for x in elements for ctl in x.controles() if ctl["statut"] is not None)
    return {
        "lignes_cyl": lignes_cyl,
        "lignes_rotors": lignes_rotors,
        "lignes_manetons": _paliers(manetons, t, "maneton"),
        "lignes_tourillons": _paliers(tourillons, t, "tourillon"),
        "graphiques": graphiques,
        "hors": hors,
        "nb_hors": len(hors),
        "nb_controles": nb_controles,
        "nb_controles_tol": nb_tol,
        "nb_ok": nb_tol - len(hors),
        "tolerances_lignes": _par_deux([
            (m._meta.get_field(f"tol_{k}").verbose_name, nombre(v, 3))
            for k, v in t.items() if v is not None
        ]),
    }


def _par_deux(elements):
    """[(a, b), (c, None)…] pour un tableau à deux colonnes."""
    return [(elements[i], elements[i + 1] if i + 1 < len(elements) else None) for i in range(0, len(elements), 2)]
