# -*- coding: utf-8 -*-
"""Traduction des noms de couleur constructeur dans la langue de l'interface.

Seuls les mots de couleur, les nuances (foncé, clair) et les finitions sont traduits ;
les autres mots (Daytona, Magnetic, Saphir…) sont des noms propres et restent tels quels.
Exemples : « Nero Daytona » → fr « Noir Daytona », en « Daytona Black » ;
« Saphirschwarz metallic » → fr « Noir Saphir métallisé ».
Le nom officiel du constructeur reste la référence (champ « Couleur (nom officiel) »).
"""
import re
import unicodedata

LANGUES = ("fr", "en", "nl", "de", "it", "el", "es")

# concept : (mots sources toutes langues, {langue: traduction})
COULEURS = {
    "noir": ("black nero nera neri schwarz noir noire negro negra zwart preto preta svart", ("Noir", "Black", "Zwart", "Schwarz", "Nero", "Μαύρο", "Negro")),
    "blanc": ("white bianco bianca weiss weiß blanc blanche blanco blanca wit branco branca vit", ("Blanc", "White", "Wit", "Weiß", "Bianco", "Λευκό", "Blanco")),
    "rouge": ("red rosso rossa rot rouge rojo roja rood vermelho röd", ("Rouge", "Red", "Rood", "Rot", "Rosso", "Κόκκινο", "Rojo")),
    "bleu": ("blue blu blau bleu bleue azul blauw blå", ("Bleu", "Blue", "Blauw", "Blau", "Blu", "Μπλε", "Azul")),
    "azur": ("azzurro azzurra celeste", ("Bleu ciel", "Sky Blue", "Hemelsblauw", "Himmelblau", "Azzurro", "Γαλάζιο", "Celeste")),
    "vert": ("green verde grün gruen vert verte groen grön", ("Vert", "Green", "Groen", "Grün", "Verde", "Πράσινο", "Verde")),
    "jaune": ("yellow giallo gialla gelb jaune amarillo amarilla geel amarelo gul", ("Jaune", "Yellow", "Geel", "Gelb", "Giallo", "Κίτρινο", "Amarillo")),
    "orange": ("orange arancio arancione naranja oranje laranja", ("Orange", "Orange", "Oranje", "Orange", "Arancio", "Πορτοκαλί", "Naranja")),
    "gris": ("gray grey grigio grigia grau gris grise grijs cinza grå", ("Gris", "Grey", "Grijs", "Grau", "Grigio", "Γκρι", "Gris")),
    "argent": ("silver argento argent plata zilver prata silber", ("Argent", "Silver", "Zilver", "Silber", "Argento", "Ασημί", "Plata")),
    "marron": ("brown marrone braun marron marrón bruin castanho", ("Marron", "Brown", "Bruin", "Braun", "Marrone", "Καφέ", "Marrón")),
    "beige": ("beige", ("Beige", "Beige", "Beige", "Beige", "Beige", "Μπεζ", "Beige")),
    "or": ("gold oro goud dorado dourado", ("Or", "Gold", "Goud", "Gold", "Oro", "Χρυσό", "Oro")),
    "violet": ("purple violet violette viola violett violeta paars lila", ("Violet", "Purple", "Paars", "Violett", "Viola", "Μωβ", "Violeta")),
    "rose": ("pink rosa rose roze", ("Rose", "Pink", "Roze", "Rosa", "Rosa", "Ροζ", "Rosa")),
    "bronze": ("bronze bronzo bronce brons", ("Bronze", "Bronze", "Brons", "Bronze", "Bronzo", "Μπρονζέ", "Bronce")),
    "cuivre": ("copper rame kupfer cuivre cobre koper", ("Cuivre", "Copper", "Koper", "Kupfer", "Rame", "Χάλκινο", "Cobre")),
    "bordeaux": ("burgundy bordeaux bordò borgogna burdeos", ("Bordeaux", "Burgundy", "Bordeaux", "Bordeaux", "Bordeaux", "Μπορντό", "Burdeos")),
    "turquoise": ("turquoise turchese türkis tuerkis turquesa turkoois", ("Turquoise", "Turquoise", "Turkoois", "Türkis", "Turchese", "Τιρκουάζ", "Turquesa")),
    "anthracite": ("anthracite antracite anthrazit antracita antraciet", ("Anthracite", "Anthracite", "Antraciet", "Anthrazit", "Antracite", "Ανθρακί", "Antracita")),
    "ivoire": ("ivory avorio elfenbein ivoire marfil ivoor", ("Ivoire", "Ivory", "Ivoor", "Elfenbein", "Avorio", "Ελεφαντόδοντο", "Marfil")),
    "creme": ("cream crema creme crème", ("Crème", "Cream", "Crème", "Creme", "Crema", "Κρεμ", "Crema")),
}
NUANCES = {
    "fonce": ("dark scuro scura dunkel foncé foncée oscuro oscura donker escuro", ("foncé", "Dark", "Donker", "Dunkel", "scuro", "Σκούρο", "oscuro")),
    "clair": ("light chiaro chiara hell clair claire claro clara licht", ("clair", "Light", "Licht", "Hell", "chiaro", "Ανοιχτό", "claro")),
}
FINITIONS = {
    "metal": ("metallic metallizzato metallizzata métallisé métallisée metallise metallisee metalizado metalizada metallic-lackierung metaalkleur", ("métallisé", "Metallic", "metallic", "Metallic", "metallizzato", "μεταλλικό", "metalizado")),
    "nacre": ("pearl pearlescent perla perlato perlata perleffekt nacré nacrée nacre perlado perlada parelmoer mica", ("nacré", "Pearl", "parelmoer", "Perleffekt", "perlato", "περλέ", "perlado")),
    "tricouche": ("tricoat tri-coat tricouche tristrato tricapa dreischicht", ("tricouche", "Tri-coat", "drielaags", "Dreischicht", "tristrato", "τριών στρώσεων", "tricapa")),
    "unie": ("uni unie solid pastello lisa", ("uni", "Solid", "uni", "uni", "pastello", "μονόχρωμο", "sólido")),
    "mat": ("matt matte mat opaco opaca frozen", ("mat", "Matte", "mat", "Matt", "opaco", "ματ", "mate")),
}
IGNORES = {"clearcoat", "clear", "coat", "mc", "pearlcoat"}
# Langues où la couleur précède les autres mots (« Noir Daytona ») ; ailleurs elle suit (« Daytona Black »).
COULEUR_D_ABORD = {"fr", "it", "es", "el"}


def _cle(mot):
    m = unicodedata.normalize("NFKD", mot.casefold().replace("ß", "ss"))
    return "".join(ch for ch in m if not unicodedata.combining(ch)).strip(".,;:()")


def _index(table):
    idx = {}
    for concept, (mots, _) in table.items():
        for m in mots.split():
            idx[_cle(m)] = concept
    return idx


_I_COUL, _I_NUAN, _I_FIN = _index(COULEURS), _index(NUANCES), _index(FINITIONS)
# Composés allemands : « Saphirschwarz », « Alpinweiß », « Karmesinrot ».
_SUFFIXES_DE = sorted(((_cle(m), c) for c, m in (("noir", "schwarz"), ("blanc", "weiss"), ("rouge", "rot"), ("bleu", "blau"),
                                                  ("vert", "grun"), ("vert", "gruen"), ("jaune", "gelb"), ("gris", "grau"),
                                                  ("argent", "silber"), ("marron", "braun"), ("beige", "beige"), ("orange", "orange"),
                                                  ("violet", "violett"), ("bronze", "bronze"), ("or", "gold"), ("turquoise", "turkis"))),
                      key=lambda x: -len(x[0]))


def _t(table, concept, langue):
    return table[concept][1][LANGUES.index(langue)]


def _decouper(mot):
    """Renvoie (préfixe propre, concept couleur) pour un composé allemand, sinon None."""
    mot = mot.replace("ß", "ss")
    k = _cle(mot)
    for suf, concept in _SUFFIXES_DE:
        if k.endswith(suf) and len(k) - len(suf) >= 3:
            return mot[: len(k) - len(suf)].rstrip("-").capitalize(), concept
    return None


def _couleur(concept, nuance, langue):
    c = _t(COULEURS, concept, langue)
    if not nuance:
        return c
    n = _t(NUANCES, nuance, langue)
    if langue in ("de", "nl"):
        return n + c.lower()
    if langue in ("en", "el"):
        return f"{n} {c.lower() if langue == 'el' else c}"
    return f"{c} {n}"


# Mots déjà « dans la langue » : un nom qui n'emploie que ceux-là n'est pas retraduit (« Black Opal Pearl » en anglais).
_EXTRAS = {"en": "gray grey mica pearlescent tricoat tri-coat matt metallic pearl", "de": "weiss metallic perleffekt matt uni",
           "fr": "uni unie metallise metallisee nacre nacree noire blanche grise verte bleue", "it": "metallizzata perlata nera bianca rossa grigia",
           "es": "metalizada perlada negra blanca roja", "nl": "metallic uni", "el": ""}
_MOTS_LANGUE = {}
for _l in LANGUES:
    _m = set(_cle(w) for w in _EXTRAS[_l].split())
    for _table in (COULEURS, NUANCES, FINITIONS):
        for _c in _table:
            _m.update(_cle(w) for w in _t(_table, _c, _l).split())
    _MOTS_LANGUE[_l] = _m


def _deja_dans_la_langue(nom, langue):
    reconnus = []
    for m in re.split(r"[\s/]+", nom):
        k = _cle(m)
        if k in _I_COUL or k in _I_NUAN or k in _I_FIN:
            reconnus.append(k)
        elif _decouper(m):
            reconnus.append("de:" + k)   # composé allemand : seulement « dans la langue » en allemand
    return bool(reconnus) and all(k in _MOTS_LANGUE[langue] or (langue == "de" and k.startswith("de:")) for k in reconnus)


def traduire(nom, langue):
    """Nom de couleur traduit dans « langue » ; le nom d'origine s'il n'y a aucun mot de couleur reconnu."""
    langue = (langue or "fr").split("-")[0].lower()
    if langue not in LANGUES or not nom or _deja_dans_la_langue(nom, langue):
        return nom
    couleurs, nuances, finitions, propres = [], [], [], []
    for mot in re.split(r"[\s/]+", nom.strip()):
        k = _cle(mot)
        if not k:
            continue
        if k in _I_COUL:
            couleurs.append(_I_COUL[k])
        elif k in _I_NUAN:
            nuances.append(_I_NUAN[k])
        elif k in _I_FIN:
            if _I_FIN[k] not in finitions:
                finitions.append(_I_FIN[k])
        elif k in IGNORES:
            continue
        elif _decouper(mot):
            p, c = _decouper(mot)
            propres.append(p)
            couleurs.append(c)
        else:
            propres.append(mot)
    if not couleurs and not (finitions and not propres):
        return nom
    if len(couleurs) > 1:
        # plusieurs couleurs (« Silver Blue ») : on garde l'ordre d'origine
        mots_c = [_couleur(couleurs[0], nuances[0] if nuances else None, langue)] + [_t(COULEURS, c, langue).lower() for c in couleurs[1:]]
        teinte = " ".join(mots_c)
    elif couleurs:
        teinte = _couleur(couleurs[0], nuances[0] if nuances else None, langue)
    else:
        teinte = ""
    fins = [_t(FINITIONS, f, langue) for f in finitions]
    propre = " ".join(propres)
    if langue in COULEUR_D_ABORD:
        parts = [teinte, propre, *fins]
    else:
        parts = [propre, teinte, *fins]
    res = " ".join(p for p in parts if p).strip()
    return res[:1].upper() + res[1:] if res else nom


def traduction_utile(nom, langue):
    """Traduction si elle diffère du nom officiel (à la casse et aux accents près), sinon chaîne vide."""
    t = traduire(nom, langue)
    return "" if _cle(t.replace(" ", "")) == _cle(nom.replace(" ", "")) else t
