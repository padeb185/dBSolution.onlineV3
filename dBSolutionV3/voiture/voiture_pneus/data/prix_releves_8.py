# -*- coding: utf-8 -*-
"""Relevés (8e série) : Michelin Energy Saver+ (toutes les tailles connues) et Energy Saver (tailles encore listées).

Sources : liste des tailles et étiquettes UE de tyrereviews.com (Energy Saver + et Energy Saver), tailles et prix
« à partir de » de testpneus.fr (sa page « michelin-energy-saver » est celle de l'Energy Saver+), relevés 11-12/2026.
Une seule valeur de prix par dimension (reprise sur ses variantes) ; prix aberrant écarté (205/60 R16 92V MO à 226 €).
L'Energy Saver d'origine (2008) a été remplacé par l'Energy Saver+ (2012) : tailles restantes sans prix."""

RELEVES_8 = {
    ("MICHELIN", "Energy Saver+"): ("ete", """
165/65R14 | 79T | | -
165/70R14 | 81T | | 78
175/65R14 | 82H | | 76
175/65R14 | 82T | | 76
175/70R14 | 84T | | 96
175/70R14 | 88T | XL | 96
185/55R14 | 80H | | -
185/60R14 | 82H | | 101
185/65R14 | 86H | | 91
185/65R14 | 86T | | 91
185/70R14 | 88H | | 96
185/70R14 | 88T | | 96
195/70R14 | 91T | | -
165/65R15 | 81T | | -
175/65R15 | 84H | | -
185/55R15 | 82H | | -
185/60R15 | 84H | | 80
185/60R15 | 84T | | 80
185/65R15 | 88H | | 97
185/65R15 | 88T | | 97
195/50R15 | 82T | | -
195/55R15 | 85V | | -
195/60R15 | 88H | | -
195/60R15 | 88T | | -
195/60R15 | 88V | | -
195/65R15 | 91H | | -
195/65R15 | 91T | | -
195/65R15 | 91V | | -
195/65R15 | 95T | XL | -
205/60R15 | 91H | | 130
205/60R15 | 91V | | 130
205/65R15 | 94H | | 124
205/65R15 | 94V | | 124
215/65R15 | 96H | | 110
185/55R16 | 83V | | -
195/50R16 | 88V | XL | -
195/55R16 | 87H | | -
195/55R16 | 91V | XL | -
195/65R16 | 92H | | -
205/55R16 | 91H | | 106
205/55R16 | 91V | | 106
205/60R16 | 92H | | -
205/60R16 | 92V | MO | -
205/60R16 | 96H | XL | -
205/60R16 | 96V | XL | -
205/65R16 | 95V | | -
215/60R16 | 95H | | -
215/60R16 | 95V | | -
"""),
    ("MICHELIN", "Energy Saver"): ("ete", """
175/65R15 | 84H | * | -
175/65R15 | 88H | XL * | -
195/55R16 | 87H | | -
195/55R16 | 87V | | -
195/55R16 | 87W | | -
205/55R16 | 91H | | -
205/55R16 | 91W | | -
205/60R16 | 92H | | -
205/60R16 | 92W | | -
"""),
}
