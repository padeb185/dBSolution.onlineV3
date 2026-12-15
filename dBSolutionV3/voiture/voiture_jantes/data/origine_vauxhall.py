"""
Jantes d'origine — Vauxhall.

Depuis 1975-1980, les Vauxhall sont des Opel rebaptisées et le référentiel des modèles reprend les générations
Opel (mêmes variantes, mêmes moteurs ; OPC renommées VXR). Les jantes d'origine sont donc celles des groupes Opel
correspondants, recopiées sous le nom Vauxhall avec la même source (base wheel-size via koleso.ee, pages Opel).
Les filtres de variantes « OPC » acceptent aussi « VXR ».
Non repris : Vauxhall propres (avant 1980), versions VXR / GSi / GSe / GSE (modèles à part, pas de jantes OPC
saisies chez Opel), Signum, Lotus Carlton, Monaro / VXR8 (Holden), Frontera et Grandland 2024
(pas de jantes Opel saisies pour ces générations).
"""
import copy
import dataclasses

# (modèle Vauxhall, génération Vauxhall) → (modèle Opel, génération Opel)
CORRESPONDANCES = {
    ("Astra", "Astra Mk1 (D)"): ("Kadett", "Kadett D"),
    ("Astra", "Astra Mk2 (E)"): ("Kadett", "Kadett E"),
    ("Astra", "Astra Mk3 (F)"): ("Astra", "Astra F"),
    ("Astra", "Astra Mk4 (G)"): ("Astra", "Astra G"),
    ("Astra", "Astra Mk5 (H)"): ("Astra", "Astra H"),
    ("Astra", "Astra Mk6 (J)"): ("Astra", "Astra J"),
    ("Astra", "Astra Mk7 (K)"): ("Astra", "Astra K"),
    ("Astra", "Astra Mk8 (L)"): ("Astra", "Astra L"),
    ("Cavalier", "Cavalier Mk1"): ("Ascona", "Ascona B"),
    ("Cavalier", "Cavalier Mk2"): ("Ascona", "Ascona C"),
    ("Cavalier", "Cavalier Mk3"): ("Vectra", "Vectra A"),
    ("Carlton", "Carlton Mk1"): ("Rekord", "Rekord E"),
    ("Carlton", "Carlton Mk2"): ("Omega", "Omega A"),
    ("Nova", "Nova"): ("Corsa", "Corsa A"),
    ("Senator", "Royale / Senator A"): ("Senator", "Senator A"),
    ("Crossland", "Crossland X / Crossland"): ("Crossland", "Crossland"),
    ("Mokka", "Mokka / Mokka X"): ("Mokka", "Mokka A"),
    ("VX220", "VX220"): ("Speedster", "Speedster"),
    ("Viva", "Viva (2015)"): ("Karl", "Karl"),
    ("Zafira Tourer", "Zafira Tourer"): ("Zafira", "Zafira C"),
}
# générations au même nom chez Opel et Vauxhall
MEMES_NOMS = [
    ("Adam", "Adam"), ("Agila", "Agila A"), ("Agila", "Agila B"), ("Ampera", "Ampera"), ("Antara", "Antara"),
    ("Calibra", "Calibra"), ("Cascada", "Cascada"), ("Corsa", "Corsa B"), ("Corsa", "Corsa C"), ("Corsa", "Corsa D"),
    ("Corsa", "Corsa E"), ("Corsa", "Corsa F"), ("Frontera", "Frontera A"), ("Frontera", "Frontera B"),
    ("Grandland", "Grandland X"), ("Insignia", "Insignia A"), ("Insignia", "Insignia B"), ("Meriva", "Meriva A"),
    ("Meriva", "Meriva B"), ("Mokka", "Mokka B"), ("Omega", "Omega B"), ("Senator", "Senator B"), ("Tigra", "Tigra A"),
    ("Tigra", "Tigra TwinTop"), ("Vectra", "Vectra B"), ("Vectra", "Vectra C"), ("Zafira", "Zafira A"),
    ("Zafira", "Zafira B"),
]


def _vxr(motif):
    return motif.replace("OPC", "(?:OPC|VXR)") if motif else motif


def jantes_vauxhall(jantes_origine):
    """Copie Vauxhall des groupes Opel correspondants."""
    corr = dict(CORRESPONDANCES)
    corr.update({k: k for k in MEMES_NOMS})
    res = []
    for (modele, generation), (m_opel, g_opel) in corr.items():
        for g in jantes_origine:
            if g.marque != "Opel" or g.modele != m_opel or g.generation != g_opel:
                continue
            tailles = [dataclasses.replace(copy.deepcopy(t), variantes=_vxr(t.variantes)) for t in g.tailles]
            note = f"Jantes de l'Opel {m_opel} ({g_opel}), modèle identique vendu sous le nom Vauxhall."
            res.append(dataclasses.replace(
                g, marque="Vauxhall", modele=modele, generation=generation, tailles=tailles,
                variantes=_vxr(g.variantes), exclure=_vxr(g.exclure),
                remarques=(note + " " + g.remarques).strip(), tailles_vues=[]))
    return res
