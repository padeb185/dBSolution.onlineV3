# -*- coding: utf-8 -*-
"""
Couleurs des modèles rebaptisés : déduites automatiquement des couleurs du modèle d'origine.

Vauxhall : depuis 1975-1980, les Vauxhall sont des Opel rebaptisées ; le référentiel des générations le décrit dans
voiture_modele/data/detail/vauxhall.py (table REPRISES : génération Opel → modèle et génération Vauxhall). Chaque couleur
Opel est reprise pour la génération Vauxhall correspondante (même code, même nom, même source), avec une remarque et une
mention « à vérifier » : Vauxhall a parfois commercialisé une teinte Opel sous un autre nom, ou pas du tout au Royaume-Uni.
"""
from dataclasses import replace

from . import Cible

_NOTE_VX = ("Teinte reprise de l'Opel jumelle (Vauxhall = Opel rebaptisée) : disponibilité et nom au Royaume-Uni "
            "à vérifier.")


def _norm(x):
    return " ".join(str(x or "").split()).casefold()


def vauxhall(couleurs):
    try:
        from voiture.voiture_modele.data.detail.vauxhall import REPRISES
    except Exception:  # référentiel indisponible : pas de reprise
        return []
    out = []
    for c in couleurs:
        if _norm(c.marque) not in ("opel", _norm("Opel OPC")):
            continue
        cibles = []
        for t in c.cibles:
            cible = REPRISES.get((t.modele, t.generation))
            if cible:
                cibles.append(Cible(cible[0], cible[1], t.phase, t.variantes, t.exclure))
        if cibles:
            rem = (c.remarques + " " if c.remarques else "") + "Reprise Opel → Vauxhall."
            out.append(replace(c, marque="Vauxhall", cibles=cibles, remarques=rem,
                               a_verifier=list(c.a_verifier) + [_NOTE_VX]))
    return out


# Holden : modèles Opel importés ou assemblés en Australie (génération Opel → modèle et génération Holden du référentiel).
# Les palettes australiennes portaient souvent d'autres noms : hypothèse plus fragile que pour Vauxhall.
HOLDEN = {
    ("Astra", "Astra F"): ("Astra", "TR"),
    ("Astra", "Astra G"): ("Astra", "TS"),
    ("Astra", "Astra H"): ("Astra", "AH"),
    ("Astra", "Astra K"): ("Astra", "BK"),
    ("Corsa", "Corsa B"): ("Barina", "SB"),
    ("Corsa", "Corsa C"): ("Barina", "XC"),
    ("Calibra", "Calibra"): ("Calibra", "YE"),
    ("Vectra", "Vectra B"): ("Vectra", "JR / JS"),
    ("Vectra", "Vectra C"): ("Vectra", "ZC"),
    ("Insignia", "Insignia B"): ("Commodore", "ZB"),
}
# Holden : jumelles Chevrolet / Daewoo (GM Korea) — (marque, modèle, génération) source → (modèle, génération) Holden.
HOLDEN_GM = {
    ("chevrolet", "Captiva", "C100"): ("Captiva", "CG"),
    ("chevrolet", "Captiva", "C140"): ("Captiva", "CG"),
    ("chevrolet", "Epica", "V250"): ("Epica", "EP"),
    ("chevrolet", "Cruze", "J300"): ("Cruze", "JG / JH"),
    ("chevrolet", "Aveo", "T250"): ("Barina", "TK"),
    ("chevrolet", "Aveo", "T300"): ("Barina", "TM"),
    ("chevrolet", "Sonic", "Gamma II"): ("Barina", "TM"),
    ("chevrolet", "Trax", "Gamma II"): ("Trax", "TJ"),
    ("chevrolet", "Malibu", "V300"): ("Malibu", "EM"),
    ("chevrolet", "Lacetti", "J200"): ("Viva", "JF"),
    ("chevrolet", "SS", "VF"): ("Commodore", "VF"),
    ("chevrolet", "Equinox", "D2XX"): ("Equinox", "EQ"),
    ("daewoo", "Lacetti", "J200"): ("Viva", "JF"),
}
_NOTE_HO = ("Teinte reprise de la jumelle Opel, Chevrolet ou Daewoo (modèle GM vendu sous la marque Holden) : la palette australienne "
            "pouvait différer (autres noms, autres teintes) ; à vérifier.")


def holden(couleurs):
    out = []
    for c in couleurs:
        mq = _norm(c.marque)
        if mq not in ("opel", "chevrolet", "daewoo"):
            continue
        cibles = []
        for t in c.cibles:
            cible = HOLDEN.get((t.modele, t.generation)) if mq == "opel" else HOLDEN_GM.get((mq, t.modele, t.generation))
            if cible:
                cibles.append(Cible(cible[0], cible[1], "", t.variantes, t.exclure))
        if cibles:
            rem = (c.remarques + " " if c.remarques else "") + ("Reprise Opel → Holden." if mq == "opel" else f"Reprise {c.marque} → Holden.")
            out.append(replace(c, marque="Holden", cibles=cibles, remarques=rem,
                               a_verifier=list(c.a_verifier) + [_NOTE_HO]))
    return out


# Versions sportives (Mercedes-AMG, BMW M, Audi S) : palette de la génération de série correspondante.
# Modèle sportif → modèle de série ; génération sportive → génération de série quand les codes diffèrent.
SPORT = {
    "Mercedes-AMG": ("Mercedes-Benz", {
        "A": ("Classe A", {}), "B": ("Classe B", {}), "C": ("Classe C", {}), "E": ("Classe E", {}), "G": ("Classe G", {}),
        "S": ("Classe S", {}), "ML": ("Classe M", {}), "GL": ("Classe GL", {}), "CL": ("CL", {}), "CLA": ("CLA", {}),
        "CLE": ("CLE", {}), "CLK": ("CLK", {}), "CLS": ("CLS", {}), "GLA": ("GLA", {}), "GLB": ("GLB", {}),
        "GLC": ("GLC", {}), "GLE": ("GLE", {}), "GLS": ("GLS", {}), "SL": ("SL", {}), "SLK": ("SLK", {}),
        "SLC": ("SLC", {}), "EQE": ("EQE", {}), "EQS": ("EQS", {}),
    }),
    "Alpina": ("BMW", {
        "B3": ("Série 3", {}), "D3": ("Série 3", {}), "D3 S": ("Série 3", {}),
        "B4": ("Série 4", {}), "D4": ("Série 4", {}), "B4 Gran Coupé": ("Série 4", {"G26": "G22"}),
        "B5": ("Série 5", {}), "D5": ("Série 5", {}), "B6": ("Série 6", {}), "B7": ("Série 7", {}),
        "B8 Gran Coupé": ("Série 8", {"G16": "G15"}), "XB7": ("X7", {}), "XD3": ("X3", {}), "XD4": ("X4", {}),
        "Roadster": ("Z4", {}), "Roadster S": ("Z4", {"E85 Z4": "E85"}),
    }),
    "BMW M": ("BMW", {
        "1M": ("Série 1", {"E82": "E87"}), "M2": ("Série 2", {"F87": "F22", "G87": "G42"}),
        "M3": ("Série 3", {"G80": "G20"}), "M3 CS Touring": ("Série 3", {"G81": "G20"}),
        "M4": ("Série 4", {"F82": "F32", "G82": "G22"}), "M5": ("Série 5", {"F90": "G30", "G90": "G60"}),
        "M6": ("Série 6", {}), "M8": ("Série 8", {"F92": "G15"}), "X3 M": ("X3", {"F97": "G01"}),
        "X4 M": ("X4", {"F98": "G02"}), "X5 M": ("X5", {"F85": "F15", "F95": "G05"}),
        "X6 M": ("X6", {"F86": "F16", "F96": "G06"}), "M Coupé": ("Z3", {"E36/8": "E36/7"}),
        "M Roadster": ("Z3", {}), "Z4 M": ("Z4", {"E85 / E86": "E85"}),
    }),
    "Maybach": ("Mercedes-Benz", {
        "Mercedes-Maybach Classe S": ("Classe S", {"X222": "W222", "Z223": "W223"}),
        "Mercedes-Maybach Pullman": ("Classe S", {"V222": "W222"}),
        "Mercedes-Maybach GLS": ("GLS", {}), "Mercedes-Maybach EQS SUV": ("EQS SUV", {}),
    }),
    "Abarth": ("Fiat", {
        "124 Spider": ("124 Spider", {}), "500 / 595 / 695": ("500", {}), "Grande Punto": ("Grande Punto", {}),
    }),
    "Audi RS": ("Audi", {
        "RS3": ("A3", {}), "RS4": ("A4", {}), "RS5": ("A5", {}), "RS6": ("A6", {}), "RS7": ("A7", {}),
        "RS Q3": ("Q3", {}), "RS Q8": ("Q8", {}), "TT RS": ("TT", {}), "RS e-tron GT": ("e-tron GT", {}),
    }),
    "Audi S": ("Audi", {
        "S3": ("A3", {}), "S4": ("A4", {}), "S5": ("A5", {}), "S6": ("A6", {}), "S7": ("A7", {}), "S8": ("A8", {}),
        "SQ5": ("Q5", {}), "SQ7": ("Q7", {}), "SQ8": ("Q8", {}),
    }),
}


import re as _re

# Autres sous-marques sportives : règle (marque de série, fonction modèle, fonction génération).
def _sans(*suffixes):
    def f(x):
        for suf in suffixes:
            if x.endswith(suf):
                return x[: -len(suf)].strip()
        return x
    return f


_RS_GEN = {"Clio II": "B/C/S", "Clio III": "R", "Clio IV": "X98", "Mégane II": "M", "Mégane III": "Z", "Mégane IV": "B9A",
           "Twingo II": "CN0"}
SPORT_REGLES = {
    "Cadillac V-Series": ("Cadillac", _sans("-V"), lambda g: g),
    "Chevrolet Camaro ZL1": ("Chevrolet", lambda m: "Camaro", lambda g: g),
    "Dodge SRT": ("Dodge", lambda m: _re.sub(r"\s+SRT.*$", "", m), lambda g: g),
    "Kia GT": ("Kia", lambda m: {"K5": "K5 / Optima"}.get(_sans(" GT")(m), _sans(" GT")(m)), lambda g: g),
    "Hyundai N": ("Hyundai", _sans(" N"), lambda g: {"PDe": "PD"}.get(_sans(" N")(g), _sans(" N")(g))),
    "Lexus F": ("Lexus", lambda m: m.split()[0], lambda g: g),
    "Renault RS": ("Renault", _sans(" RS", " V6"), lambda g: _RS_GEN.get(g, g)),
    "Opel OPC": ("Opel", _sans(" OPC", " GSe", " GSE", " GSi"), _sans(" OPC", " GSe", " GSE", " GSi")),
    "Honda Type R": ("Honda", _sans(" Type R"), lambda g: {"FK8": "FK7", "FL5": "FL"}.get(g, g)),
    "Jaguar R": ("Jaguar", lambda m: {"XFR": "XF", "XFR-S": "XF", "XJR": "XJ", "XKR": "XK", "XKR-S": "XK"}.get(
        m, _re.sub(r"\s+(SVR|R|SV Project 8)$", "", m)), lambda g: g),
}

_NOTE_SP = ("Teinte du modèle de série de même génération, appliquée à la version sportive (hypothèse) : les versions "
            "sportives avaient en plus des teintes exclusives et pouvaient ne pas proposer toutes les teintes de série ; à vérifier.")
_CACHE = {}


# Brabus : préparations Mercedes ; la base se lit dans la génération (« W463A G 63 » → Classe G W463A).
_BRABUS = (("W463A", "Classe G", "W463A"), ("W465", "Classe G", "W465"), ("W222", "Classe S", "W222"))


def _base_de(marque, modele, generation):
    if marque == "Brabus":
        for motif, base_modele, base_gen in _BRABUS:
            if str(generation).startswith(motif):
                return "Mercedes-Benz", base_modele, base_gen
        return None
    if marque in SPORT_REGLES:
        base_marque, fm, fg = SPORT_REGLES[marque]
        return base_marque, fm(modele), fg(generation)
    regle = SPORT.get(marque)
    if not regle:
        return None
    base_marque, table = regle
    cle = modele if modele in table else modele.split()[0] if modele.split() else modele
    if cle not in table:
        return None
    base_modele, gens = table[cle]
    return base_marque, base_modele, gens.get(generation, generation)


def _generations_sportives():
    if "gen" not in _CACHE:
        try:
            from voiture.voiture_modele.data.detail import detail
            ref = detail()
        except Exception:
            ref = {}
        gens = {}
        for marque in list(SPORT) + list(SPORT_REGLES) + ["Brabus"]:
            for l in ref.get(marque, []):
                gens.setdefault((marque, l["modele"], l["generation"]), set()).add(l.get("phase", ""))
        _CACHE["gen"] = gens
    return _CACHE["gen"]


def sportives(couleurs):
    """Pour chaque génération sportive sans couleur propre, reprend les couleurs de la génération de série."""
    deja = {(_norm(c.marque), _norm(t.modele), _norm(t.generation)) for c in couleurs for t in c.cibles}
    par_base = {}
    for (marque, modele, gen), _phases in _generations_sportives().items():
        if (_norm(marque), _norm(modele), _norm(gen)) in deja:
            continue
        b = _base_de(marque, modele, gen)
        if b:
            par_base.setdefault((_norm(b[0]), _norm(b[1]), _norm(b[2])), []).append((marque, modele, gen))
    out = []
    for c in couleurs:
        cibles_par_marque = {}
        for t in c.cibles:
            if t.variantes:
                continue
            for marque, modele, gen in par_base.get((_norm(c.marque), _norm(t.modele), _norm(t.generation)), []):
                cibles_par_marque.setdefault(marque, []).append(Cible(modele, gen, ""))
        for marque, cibles in cibles_par_marque.items():
            uniques = list({(x.modele, x.generation): x for x in cibles}.values())
            rem = (c.remarques + " " if c.remarques else "") + f"Reprise {c.marque} → {marque} (même génération)."
            out.append(replace(c, marque=marque, cibles=uniques, remarques=rem,
                               a_verifier=list(c.a_verifier) + [_NOTE_SP]))
    return out


# Phases restylées sans couleur : reprise des teintes d'une autre phase de la même génération, seulement si les
# années de disponibilité connues de la teinte recouvrent celles de la phase vide (teinte proposée de part et d'autre
# du restylage). Sans années connues, aucune reprise.
_NOTE_PH = ("Teinte reprise d'une autre phase de la même génération (années de disponibilité communes) : "
            "palette de la phase restylée à vérifier.")


def phases_voisines(couleurs):
    try:
        from voiture.voiture_modele.data.detail import detail
    except Exception:
        return []
    phases = {}
    for marque, lignes in detail().items():
        for l in lignes:
            ph = str(l.get("phase") or "")
            if not ph:
                continue
            k = (_norm(marque), l["modele"], l["generation"])
            d, f = l.get("annee_debut"), l.get("annee_fin")
            o = phases.setdefault(k, {}).setdefault(ph, [d, f])
            if d and (not o[0] or d < o[0]): o[0] = d
            if f and (not o[1] or f > o[1]): o[1] = f
    phases = {k: v for k, v in phases.items() if len(v) > 1}
    if not phases:
        return []

    def recouvre(c, d, f):
        a, b = c.annees
        return a is not None and b is not None and d is not None and a <= (f or 9999) and b >= d

    par_gen = {}
    for c in couleurs:
        mq = _norm(c.marque)
        for t in c.cibles:
            k = (mq, t.modele, t.generation)
            if k in phases:
                par_gen.setdefault(k, []).append((c, t))
    out = []
    for k, lst in par_gen.items():
        for ph, (d, f) in phases[k].items():
            couverte = any((not t.phase or t.phase == ph) and (c.annees[0] is None or recouvre(c, d, f)) for c, t in lst)
            if couverte:
                continue
            vus = set()
            for c, t in lst:
                if not t.phase or t.phase == ph or c.code in vus or not recouvre(c, d, f):
                    continue
                vus.add(c.code)
                rem = (c.remarques + " " if c.remarques else "") + f"Reprise de la phase {t.phase} (années communes)."
                out.append(replace(c, cibles=[Cible(t.modele, t.generation, ph, t.variantes, t.exclure)], remarques=rem,
                                   a_verifier=list(c.a_verifier) + [_NOTE_PH]))
    return out


# Jumelles GM et autres rebadges ponctuels : (marque, modèle, génération) source → (marque, modèle, génération) cible.
JUMELLES = {
    ("pontiac", "Solstice", "Kappa"): ("Saturn", "Sky", "Sky"),
    ("opel", "Astra", "Astra H"): ("Saturn", "Astra", "Astra"),
    ("gmc", "Acadia", "Lambda"): ("Saturn", "Outlook", "Outlook"),
    ("gmc", "Acadia", "C1XX"): ("Holden", "Acadia", "AC"),
    ("dodge", "Grand Caravan", "RT"): [("Chrysler", "Grand Voyager", "RT"), ("Chrysler", "Town & Country", "RT")],
    ("chrysler", "Pacifica", "RU"): ("Chrysler", "Voyager", "RU"),
}
_NOTE_JU = ("Teinte reprise du modèle jumeau d'une autre marque du même groupe (même plateforme et même usine) : "
            "nom et disponibilité propres à la marque à vérifier.")


def jumelles(couleurs):
    out = []
    for c in couleurs:
        par_marque = {}
        for t in c.cibles:
            cible = JUMELLES.get((_norm(c.marque), t.modele, t.generation))
            for cb in (cible if isinstance(cible, list) else [cible] if cible else []):
                par_marque.setdefault(cb[0], []).append(Cible(cb[1], cb[2], "", t.variantes, t.exclure))
        for marque, cibles in par_marque.items():
            rem = (c.remarques + " " if c.remarques else "") + f"Reprise {c.marque} → {marque} (modèle jumeau)."
            out.append(replace(c, marque=marque, cibles=cibles, remarques=rem, a_verifier=list(c.a_verifier) + [_NOTE_JU]))
    return out
