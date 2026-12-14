"""
Outils de saisie du référentiel des jantes d'origine.

Une génération (G) porte la fixation commune (entraxe, alésage, filetage, type de fixation, couple)
et la liste des tailles de jantes d'origine (T), chacune avec son ou ses pneus d'origine et les
puissances (kW ou ch) des versions qui la reçoivent. Le chargeur lie chaque taille aux modèles
CarsCosts de la génération (marque, modèle, génération, années de début) dont la puissance de la
variante (dernier nombre du nom de variante, en ch) correspond à ±4 ch, ou dont le nom de variante
correspond à l'expression « variantes ». Sans puissance ni expression : tous les modèles de la génération.
"""
import re
from dataclasses import dataclass, field
from decimal import Decimal

KW_EN_CH = Decimal("1.35962")
HP_EN_CH = Decimal("1.01387")
TOLERANCE_CH = 4

RE_JANTE = re.compile(r"^\s*(\d+(?:[.,]\d)?)\s*([A-Z]{0,2})\s*x\s*(\d+(?:[.,]\d)?)(?:\s*ET\s*(-?\d+(?:[.,]\d{1,2})?))?\s*$", re.I)


def analyser_jante(texte):
    """« 6.5Jx16 ET46 » → (largeur, profil, diamètre, déport) ; déport None si absent."""
    m = RE_JANTE.match(texte.replace("J x", "Jx"))
    if not m:
        raise ValueError(f"Taille de jante illisible : {texte!r}")
    largeur, profil, diametre, et = m.groups()
    return (Decimal(largeur.replace(",", ".")), (profil or "J").upper(), Decimal(diametre.replace(",", ".")),
            int(round(float(et.replace(",", ".")))) if et is not None else None)


@dataclass
class Fixation:
    trous: int
    entraxe: str            # « 112 »
    alesage: str            # « 57.1 »
    filetage: str = ""      # « M14 x 1,5 »
    type_fixation: str = "VIS"
    couple: int | None = None


@dataclass
class T:
    jante: str                          # « 6.5Jx16 ET46 » (avant si jante_ar)
    pneu: str = ""                      # « 205/55 R16 91V »
    kw: tuple = ()                      # puissances en kW des versions concernées
    hp: tuple = ()                      # ou en hp (SAE)
    ch: tuple = ()                      # ou en ch
    variantes: str = ""                 # ou expression sur le nom de variante
    jante_ar: str = ""                  # monte décalée
    pneu_ar: str = ""
    matiere: str = "NON_PRECISEE"

    def puissances_ch(self):
        p = [Decimal(x) * KW_EN_CH for x in self.kw] + [Decimal(x) * HP_EN_CH for x in self.hp]
        p += [Decimal(x) for x in self.ch]
        return [int(x.quantize(Decimal("1"))) for x in p]


@dataclass
class G:
    marque: str
    modele: str
    generation: str
    fixation: Fixation
    tailles: list
    source: str
    annees: tuple = (None, None)        # filtre sur l'année de début des modèles CarsCosts
    variantes: str = ""                 # filtre sur le nom de variante (ex. fixation propre à une version)
    exclure: str = ""                   # variantes exclues
    libelle: str = ""                   # complément de nom (« phase 2 »…)
    remarques: str = ""
    phase: str = ""                     # filtre sur la phase CarsCosts (« 1 », « 2 »…)
    tailles_vues: list = field(default_factory=list)


RE_CH = re.compile(r"(\d{2,4})\s*$")
# nombre isolé (pas une cylindrée « 1.6 », ni un modèle « e-208 », ni une capacité « 75 kWh » / « 94Ah »)
RE_NOMBRE = re.compile(r"(?<![\d.,\-])(\d{2,4})(?![\d.,])(?!\s*(?:kWh|Ah))", re.I)


def ch_variante(nom_variante):
    """Puissance en ch : nombre final du nom ; sinon dernier nombre isolé (« 1.2 PureTech 130 EAT8 » → 130)."""
    m = RE_CH.search(nom_variante or "")
    if m:
        return int(m.group(1))
    nombres = RE_NOMBRE.findall(nom_variante or "")
    return int(nombres[-1]) if nombres else None


def taille_concerne(taille, nom_variante):
    """La taille de jante est-elle d'origine sur cette variante ?"""
    if taille.variantes and re.search(taille.variantes, nom_variante or "", re.I):
        return True
    puissances = taille.puissances_ch()
    if puissances:
        ch = ch_variante(nom_variante)
        return ch is not None and any(abs(ch - p) <= TOLERANCE_CH for p in puissances)
    return not taille.variantes
