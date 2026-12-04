"""
Contrôle des moyens de paiement : cartes (bancaires et carburant), comptes bancaires du monde entier, BIC.

Cartes (ISO/IEC 7812) : préfixe (IIN) → réseau, longueur du réseau et clé de Luhn (dernier chiffre).
  Les cartes carburant des pétroliers ont un numéro qui commence par 7 (MII 7) et suivent la même norme.
Comptes :
  - pays IBAN (Europe, Maghreb, Moyen-Orient, Émirats, Brésil, Amérique centrale…) : IBAN, clé mod 97 (core.iban) ;
  - États-Unis : routing number ABA (9 chiffres, pondération 3-7-1) + numéro de compte (4 à 17 chiffres) ;
  - Canada : transit (5 chiffres) + institution (3) + compte (7 à 12), sans clé de contrôle ;
  - Mexique : CLABE (18 chiffres, pondération 3-7-1, chaque produit modulo 10) ;
  - Argentine : CBU / CVU (22 chiffres, deux clés, pondérateur 9713) ;
  - Chine : numéro de compte (8 à 34 chiffres) et, pour les virements en CNY, code CNAPS (12 chiffres) ;
  - autres pays sans IBAN : 4 à 34 caractères, avec le BIC de la banque.
Seul le résultat du contrôle est conservé pour une carte : jamais le numéro complet (4 derniers chiffres).
"""
import re

from django.utils.translation import gettext_lazy as _

from core.iban import LONGUEURS as LONGUEURS_IBAN, erreur_iban, normaliser_iban

# ------------------------------------------------------------------ Cartes
# (code, libellé, préfixes « 4 » ou plages « 2221-2720 », longueurs) — du plus précis au plus général
RESEAUX = [
    ("mir", "Mir", ["2200-2204"], range(16, 20)),
    ("borica", "BORICA", ["2205"], [16]),
    ("mastercard", "Mastercard", ["2221-2720", "51-55"], [16]),
    ("amex", "American Express", ["34", "37"], [15]),
    ("jcb", "JCB", ["3528-3589"], range(16, 20)),
    ("diners", "Diners Club", ["36", "300-305", "38-39"], range(14, 20)),
    ("tunion", "China T-Union", ["31"], [19]),
    ("uatp", "UATP", ["1"], [15]),
    ("dankort", "Dankort", ["5019"], [16]),
    ("verve", "Verve", ["506099-506198", "507865-507964", "650002-650027"], [16, 18, 19]),
    ("maestro", "Maestro", ["5018", "5020", "5038", "5893", "6304", "6759", "6761-6763"], range(12, 20)),
    ("rupay", "RuPay", ["508", "6521-6522", "60", "81", "82"], [16]),
    ("unionpay", "UnionPay", ["62"], range(16, 20)),
    ("discover", "Discover", ["6011", "644-649", "65"], range(16, 20)),
    ("troy", "Troy", ["9792"], [16]),
    ("humo", "Humo", ["9860"], [16]),
    ("uzcard", "Uzcard", ["8600", "5614"], [16]),
    ("visa", "Visa", ["4"], [13, 16, 19]),
]
CARBURANT = ("carburant", _("Carte carburant"))   # MII 7 : industrie pétrolière


def libelle_reseau(code):
    """Libellé affiché d'un code réseau enregistré (visa → Visa, carburant → Carte carburant)."""
    if code == CARBURANT[0]:
        return str(CARBURANT[1])
    return next((libelle for c, libelle, _m, _l in RESEAUX if c == code), "")


CODES_RESEAUX = {c for c, *_r in RESEAUX} | {CARBURANT[0]}


def chiffres(valeur):
    return re.sub(r"\D", "", str(valeur or ""))


def luhn_valide(numero):
    n = chiffres(numero)
    if not n:
        return False
    total = 0
    for i, c in enumerate(reversed(n)):
        d = int(c)
        if i % 2:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def _correspond(numero, motif):
    if "-" in motif:
        debut, fin = motif.split("-")
        tete = numero[:len(debut)]
        return len(tete) == len(debut) and int(debut) <= int(tete) <= int(fin)
    return numero.startswith(motif)


def reseau_carte(numero):
    """(code, libellé, longueurs) du réseau d'après le préfixe ; None si inconnu."""
    n = chiffres(numero)
    if n.startswith("7"):
        return CARBURANT[0], CARBURANT[1], range(16, 20)
    for code, libelle, motifs, longueurs in RESEAUX:
        if any(_correspond(n, m) for m in motifs):
            return code, libelle, longueurs
    return None


def analyser_carte(numero):
    """{numero, reseau, libelle, fin, valide, erreur} pour un numéro de carte bancaire ou carburant."""
    n = chiffres(numero)
    r = reseau_carte(n)
    resultat = {"numero": n, "reseau": r[0] if r else "", "libelle": str(r[1]) if r else "",
                "fin": n[-4:], "valide": False, "erreur": None}
    if not n:
        resultat["erreur"] = _("Numéro de carte vide.")
    elif re.search(r"[^\d\s-]", str(numero)):
        resultat["erreur"] = _("Un numéro de carte ne contient que des chiffres.")
    elif r and len(n) not in r[2]:
        resultat["erreur"] = _("Une carte %(reseau)s compte %(attendu)s chiffres (%(saisi)s saisis).") % {
            "reseau": r[1], "attendu": _plage(r[2]), "saisi": len(n)}
    elif not r and not 12 <= len(n) <= 19:
        resultat["erreur"] = _("Un numéro de carte compte 12 à 19 chiffres (%(saisi)s saisis).") % {"saisi": len(n)}
    elif not luhn_valide(n):
        resultat["erreur"] = _("Numéro de carte incorrect (clé de Luhn) : vérifiez les chiffres saisis.")
    else:
        resultat["valide"] = True
    return resultat


def erreur_carte(numero):
    return None if not chiffres(numero) else analyser_carte(numero)["erreur"]


def _plage(longueurs):
    l = sorted(longueurs)
    if len(l) == 1:
        return str(l[0])
    if l == list(range(l[0], l[-1] + 1)):
        return f"{l[0]}–{l[-1]}"
    return ", ".join(str(x) for x in l)


# ------------------------------------------------------------------ BIC
def normaliser_bic(valeur):
    return re.sub(r"[^A-Za-z0-9]", "", valeur or "").upper()


def erreur_bic(valeur):
    b = normaliser_bic(valeur)
    if not b:
        return None
    if not re.fullmatch(r"[A-Z]{4}[A-Z]{2}[A-Z0-9]{2}([A-Z0-9]{3})?", b):
        return _("Un BIC compte 8 ou 11 caractères : 4 lettres (banque), 2 lettres (pays), "
                 "2 caractères (ville) et éventuellement 3 (agence).")
    return None


def pays_bic(valeur):
    b = normaliser_bic(valeur)
    return b[4:6] if len(b) >= 6 else ""


# ------------------------------------------------------------------ Comptes nationaux
def aba_valide(routing):
    r = chiffres(routing)
    if len(r) != 9:
        return False
    poids = (3, 7, 1) * 3
    return sum(int(c) * p for c, p in zip(r, poids)) % 10 == 0


def clabe_valide(clabe):
    c = chiffres(clabe)
    if len(c) != 18:
        return False
    poids = (3, 7, 1) * 6
    somme = sum((int(x) * p) % 10 for x, p in zip(c[:17], poids))
    return (10 - somme % 10) % 10 == int(c[17])


def _cle_cbu(partie, poids):
    somme = sum(int(x) * p for x, p in zip(partie, poids))
    return (10 - somme % 10) % 10


def cbu_valide(cbu):
    c = chiffres(cbu)
    if len(c) != 22:
        return False
    return (_cle_cbu(c[:7], (7, 1, 3, 9, 7, 1, 3)) == int(c[7])
            and _cle_cbu(c[8:21], (3, 9, 7, 1, 3, 9, 7, 1, 3, 9, 7, 1, 3)) == int(c[21]))


PAYS_SANS_IBAN_FORMATS = {
    "US": _("routing number (9 chiffres) puis numéro de compte (4 à 17 chiffres), ex. 021000021 123456789"),
    "CA": _("transit (5 chiffres), institution (3) et compte (7 à 12), ex. 12345-003-1234567"),
    "MX": _("CLABE de 18 chiffres"),
    "AR": _("CBU ou CVU de 22 chiffres"),
    "CN": _("numéro de compte de 8 à 34 chiffres"),
}


def format_compte(pays):
    """Texte d'aide : format attendu pour le pays (IBAN de n caractères, CLABE…)."""
    pays = (pays or "").upper()
    if pays in LONGUEURS_IBAN:
        return _("IBAN de %(n)s caractères (%(pays)s + 2 chiffres de contrôle…)") % {
            "n": LONGUEURS_IBAN[pays] if isinstance(LONGUEURS_IBAN[pays], int) else
            " ou ".join(str(x) for x in LONGUEURS_IBAN[pays]), "pays": pays}
    return PAYS_SANS_IBAN_FORMATS.get(pays, _("numéro de compte (4 à 34 caractères) et BIC de la banque"))


def _groupes(valeur):
    return re.findall(r"\d+", str(valeur or ""))


def _code_pays(code):
    """Code ISO 3166 connu (liste des pays de l'application)."""
    try:
        from particulier.pays import PAYS
        return code in {c for c, _n in PAYS}
    except Exception:  # noqa: BLE001
        return bool(re.fullmatch(r"[A-Z]{2}", code or ""))


def _analyser(valeur, pays=None, bic=None):
    """
    {type, pays, normalise, valide, erreur} — type : iban, aba, canada, clabe, cbu, chine, autre.
    Pays : préfixe saisi (« US 021000021 123456789 », « CA 12345-003-1234567 »), sinon le paramètre,
    sinon le BIC (lettres 5-6). Hors IBAN, « normalise » garde le code pays devant : US021000021-123456789.
    """
    brut = (valeur or "").strip()
    compact = normaliser_iban(brut)
    pays = (pays or pays_bic(bic) or "").upper()
    res = {"type": "", "pays": pays, "normalise": compact, "valide": False, "erreur": None}
    if not compact:
        return res
    tete = compact[:2]
    if re.fullmatch(r"[A-Z]{2}", tete):
        if tete in LONGUEURS_IBAN:
            # IBAN : 2 lettres + 2 chiffres de contrôle + BBAN
            res.update(type="iban", pays=tete, erreur=erreur_iban(compact))
            res["valide"] = res["erreur"] is None
            return res
        if _code_pays(tete):
            # Compte hors IBAN précédé du code pays
            return _analyser(re.sub(r"^\s*[A-Za-z]{2}", "", brut), tete)
        res["erreur"] = _("Code pays inconnu au début du numéro de compte.")
        return res
    if pays in LONGUEURS_IBAN:
        res["erreur"] = _("Les comptes de ce pays s'indiquent en IBAN : %(format)s.") % {"format": format_compte(pays)}
        return res
    if pays in LONGUEURS_IBAN:
        res["erreur"] = _("Les comptes de ce pays s'indiquent en IBAN : %(format)s.") % {"format": format_compte(pays)}
        return res
    g = _groupes(brut)
    tout = "".join(g)
    if pays == "US" or (not pays and len(g) == 2 and len(g[0]) == 9 and aba_valide(g[0])):
        res.update(type="aba", pays="US")
        routing, compte = (g[0], "".join(g[1:])) if len(g) >= 2 else (tout[:9], tout[9:])
        if not aba_valide(routing):
            res["erreur"] = _("Routing number ABA incorrect (9 chiffres, clé 3-7-1) : vérifiez les chiffres.")
        elif not 4 <= len(compte) <= 17:
            res["erreur"] = _("Le numéro de compte américain compte 4 à 17 chiffres (%(saisi)s saisis).") % {
                "saisi": len(compte)}
        else:
            res.update(valide=True, normalise=f"{routing}-{compte}")
        return res
    if pays == "CA" or (not pays and len(g) == 3 and len(g[0]) == 5 and len(g[1]) == 3):
        res.update(type="canada", pays="CA")
        if len(g) >= 3 and len(g[0]) == 4 and g[0].startswith("0") and len(g[1]) == 5:   # EFT 0III TTTTT compte
            institution, transit, compte = g[0][1:], g[1], "".join(g[2:])
        elif len(g) >= 3 and len(g[0]) == 9 and g[0].startswith("0"):      # format EFT 0IIITTTTT + compte
            institution, transit, compte = g[0][1:4], g[0][4:], "".join(g[1:])
        elif len(g) >= 3:
            transit, institution, compte = g[0], g[1], "".join(g[2:])
        elif len(g) == 2 and len(g[0]) == 9 and g[0].startswith("0"):
            institution, transit, compte = g[0][1:4], g[0][4:], g[1]
        else:
            transit, institution, compte = tout[:5], tout[5:8], tout[8:]
        if len(transit) != 5 or len(institution) != 3:
            res["erreur"] = _("Compte canadien : transit (5 chiffres), institution (3) puis compte, "
                              "ex. 12345-003-1234567.")
        elif not 7 <= len(compte) <= 12:
            res["erreur"] = _("Le numéro de compte canadien compte 7 à 12 chiffres (%(saisi)s saisis).") % {
                "saisi": len(compte)}
        else:
            res.update(valide=True, normalise=f"{transit}-{institution}-{compte}")
        return res
    if pays == "MX" or (not pays and len(tout) == 18 and clabe_valide(tout)):
        res.update(type="clabe", pays="MX")
        if len(tout) != 18:
            res["erreur"] = _("La CLABE compte 18 chiffres (%(saisi)s saisis).") % {"saisi": len(tout)}
        elif not clabe_valide(tout):
            res["erreur"] = _("CLABE incorrecte (chiffre de contrôle) : vérifiez les chiffres saisis.")
        else:
            res.update(valide=True, normalise=tout)
        return res
    if pays == "AR" or (not pays and len(tout) == 22 and cbu_valide(tout)):
        res.update(type="cbu", pays="AR")
        if len(tout) != 22:
            res["erreur"] = _("Le CBU / CVU compte 22 chiffres (%(saisi)s saisis).") % {"saisi": len(tout)}
        elif not cbu_valide(tout):
            res["erreur"] = _("CBU / CVU incorrect (chiffres de contrôle) : vérifiez les chiffres saisis.")
        else:
            res.update(valide=True, normalise=tout)
        return res
    if pays == "CN":
        res.update(type="chine")
        if not re.fullmatch(r"[\d\s-]+", brut) or not 8 <= len(tout) <= 34:
            res["erreur"] = _("Le numéro de compte chinois compte 8 à 34 chiffres.")
        else:
            res.update(valide=True, normalise=tout)
        return res
    res["type"] = "autre"
    if not 4 <= len(compact) <= 34:
        res["erreur"] = _("Le numéro de compte compte 4 à 34 caractères.")
    elif not pays:
        res["erreur"] = _("Indiquez un IBAN, ou le code pays devant un compte hors IBAN "
                          "(ex. US 021000021 123456789, CA 12345-003-1234567, MX + CLABE).")
    else:
        res.update(valide=True)
    return res


def analyser_compte(valeur, pays=None, bic=None):
    r = _analyser(valeur, pays, bic)
    if r["valide"] and r["type"] != "iban" and r["pays"]:
        r["normalise"] = r["pays"] + r["normalise"]
    return r


def erreur_compte(valeur, pays=None, bic=None):
    return analyser_compte(valeur, pays, bic)["erreur"]


def erreur_cnaps(valeur):
    c = chiffres(valeur)
    if not c and not (valeur or "").strip():
        return None
    if not re.fullmatch(r"[\d\s]+", (valeur or "").strip()) or len(c) != 12:
        return _("Le code CNAPS compte 12 chiffres.")
    return None
