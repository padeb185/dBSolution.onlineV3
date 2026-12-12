# -*- coding: utf-8 -*-
"""
Prix approximatifs des pneus (TVAC, par pneu, marché européen) et tailles supplémentaires.

Source : comparateur testpneus.fr, qui agrège les offres de 1001pneus, Tirendo, Pneus Online, Euromaster,
Feu Vert, Norauto, Allopneus… (prix « à partir de », relevés en décembre 2026). Les sites marchands eux-mêmes
(Oponeo, 1001pneus, Pneus-Online / Tirendo, Norauto, Feu Vert, Vroomly) refusent la lecture automatique de
leurs pages : leurs prix sont repris à travers le comparateur.

Les prix changent souvent (promotions, stock) : ce sont des ORDRES DE GRANDEUR pour estimer un budget.
  - relevé : prix le plus bas constaté pour la gamme et la dimension ;
  - estimation : gamme non relevée → médiane des autres gammes de la même catégorie de marque relevées dans
    la même dimension ; sinon, relevés de la même catégorie de marque
    (premium, qualité, économique) et du même diamètre de jante (35e centile), ajustée à la largeur ;
    versions Run Flat +25 %, Seal Inside +20 %, semi-slicks et pneus piste (Cup 2, Trofeo, Corsa, Sport S 5) +50 %.
Les prix aberrants (moins de 35 €, ou plus de 2,2 fois la médiane de la gamme pour ce diamètre) sont ignorés.

Format d'une ligne :  "<dimension> | <indice charge+vitesse> | <marquages> | <prix ou ->"
  (séries suivantes : prix_releves_2.py, prix_releves_3.py, prix_releves_4.py)
  (indice et marquages facultatifs ; indice illisible → la dimension sert au prix seulement).
Compléter : ajouter un bloc (marque, gamme) ou des lignes, même format.
"""
import re
import statistics
from decimal import Decimal

SOURCE = "testpneus.fr (1001pneus, Tirendo, Pneus Online, Euromaster, Feu Vert…), décembre 2026"

CATEGORIES = {
    "premium": {"MICHELIN", "CONTINENTAL", "PIRELLI", "BRIDGESTONE", "GOODYEAR", "DUNLOP"},
    "qualite": {"HANKOOK", "VREDESTEIN", "NOKIAN", "FALKEN", "TOYO", "YOKOHAMA", "KLEBER", "UNIROYAL",
                "BFGOODRICH", "FIRESTONE", "GENERAL_TIRE", "KUMHO", "NEXEN", "SEMPERIT", "FULDA", "COOPER",
                "MAXXIS", "AVON", "GISLAVED", "VIKING"},
    # tout le reste : économique (Barum, Dębica, Matador, Laufenn, Nankang, Sailun, Minerva, Imperial…)
}

# (marque, gamme du référentiel) : (saison, relevé)
RELEVES = {
    ("MICHELIN", "Primacy 5"): ("ete", """
195/55R16 | | | 121
195/60R16 | | | 137
205/55R16 | | | 83
205/60R16 | | | 119
205/65R16 | 95W | | 154
215/55R16 | | | 138
215/60R16 | | | 121
215/65R16 | | | 121
215/70R16 | 100H | | 154
225/55R16 | | | 158
225/60R16 | 102W | | 193
205/45R17 | 88W | XL | 123
205/50R17 | | | 125
205/55R17 | | | 125
215/45R17 | | | 116
215/50R17 | | | 126
215/55R17 | | | 121
215/60R17 | | | 126
215/65R17 | | | 121
225/45R17 | | | 100
225/50R17 | | | 119
225/55R17 | | | 131
225/60R17 | | | 146
225/65R17 | | | 141
235/45R17 | | | 113
235/50R17 | 96W | | 169
235/55R17 | | | 140
235/60R17 | 102V | | 168
235/65R17 | 108V | | 140
245/45R17 | 99Y | | 162
265/65R17 | 112H | | 209
215/40R18 | 89Y | | 128
215/45R18 | 93W | | 146
215/50R18 | | | 151
215/55R18 | 99V | XL | 142
225/40R18 | 92Y | XL | 110
225/45R18 | | | 141
225/50R18 | | | 161
225/55R18 | | | 134
225/60R18 | | | 151
235/40R18 | 95Y | | 137
235/45R18 | 98Y | XL | 160
235/50R18 | | | 155
235/55R18 | | | 145
235/60R18 | | | 156
235/65R18 | 106V | | 202
245/45R18 | | | 148
245/50R18 | 104W | | 198
245/60R18 | 105V | | 202
255/45R18 | | | 165
255/60R18 | 112V | | 158
265/60R18 | 110H | | 182
285/60R18 | 116V | | 208
195/55R19 | 94T | | 163
205/55R19 | 97V | XL | 147
215/50R19 | 97V | | 152
225/45R19 | 96W | XL | 187
225/50R19 | 100W | | 195
225/55R19 | | | 152
235/40R19 | 96W | XL | 179
235/45R19 | 99W | XL | 203
235/50R19 | | | 152
235/55R19 | | | 158
235/60R19 | 107V | | 182
245/40R19 | 98W | | 169
245/45R19 | | | 201
245/55R19 | 103V | | 202
255/45R19 | 104W | MO (Mercedes-Benz) | 192
255/50R19 | 107W | | 177
255/55R19 | 111V | | 187
255/60R19 | 113V | | 193
195/55R20 | 95H | | 125
215/45R20 | 95T | | 171
235/45R20 | | | 226
235/50R20 | | | 181
235/55R20 | | | 235
245/40R20 | 99Y | * (BMW, Mini) | 215
245/45R20 | 103W | | 244
245/50R20 | 102W | | 243
255/45R20 | | | 247
255/50R20 | 109V | | 276
255/55R20 | 110V | | 251
265/50R20 | 111V | | 272
265/55R20 | 113V | | 245
275/60R20 | 115H | | 282
235/45R21 | | | 243
245/40R21 | 100W | | 274
255/40R21 | | | 269
275/45R21 | 110W | | 247
265/50R22 | 112V | | 274
285/45R22 | 114V | | 350
"""),
    ("MICHELIN", "Primacy 4+"): ("ete", """
185/50R16 | | | 215
185/55R16 | | | 140
195/50R16 | | | 134
195/55R16 | | | 123
195/65R16 | | | 154
205/45R16 | | | 133
205/55R16 | 91V | | 94
205/60R16 | | | 117
205/65R16 | | | 177
215/55R16 | | | 136
215/60R16 | | | 140
215/65R16 | | | 154
215/70R16 | | | 146
225/50R16 | | | 163
225/55R16 | | | 152
225/60R16 | | | 167
245/70R16 | | | 159
175/65R17 | | | 139
205/50R17 | | | 137
205/55R17 | | | 132
215/40R17 | | | 140
215/45R17 | | | 118
215/50R17 | | | 126
215/55R17 | | | 130
215/60R17 | | | 130
225/45R17 | | | 99
225/50R17 | | | 142
225/55R17 | | | 142
225/60R17 | | | 156
225/65R17 | | | 132
235/45R17 | | | 159
235/55R17 | | | 142
235/60R17 | | | 168
245/45R17 | | | 158
245/65R17 | | | 146
175/60R18 | | | 136
215/45R18 | | | 120
215/50R18 | | | 153
215/55R18 | | | 191
225/40R18 | | | 110
225/55R18 | | | 150
235/40R18 | | | 137
235/45R18 | | | 162
235/50R18 | | | 172
235/55R18 | | | 206
255/45R18 | | | 192
255/50R18 | | | 184
255/60R18 | | | 156
205/50R19 | | | 154
195/55R20 | | | 126
245/45R20 | | | 222
245/40R21 | | | 242
"""),
    ("MICHELIN", "CrossClimate 3"): ("4saisons", """
195/60R16 | 93H | | 136
195/65R16 | 92V | | 174
205/50R16 | 87Y | | 159
205/40R17 | 84W | | 129
205/45R17 | 88W | | 142
205/60R17 | 97W | | 163
215/40R17 | 87W | | 158
215/45R17 | 91Y | | 124
215/65R17 | 103V | | 128
235/65R17 | 108W | | 142
175/60R18 | 85H | | 145
195/60R18 | 96H | | 150
205/45R18 | 90V | | 184
215/45R18 | 93W | | 157
215/60R18 | 102H | | 171
225/40R18 | 92W | | 119
225/45R18 | 95Y | | 165
225/60R18 | 104W | | 159
235/60R18 | 103V | | 159
235/65R18 | 110V | | 167
245/35R18 | 92Y | | 163
245/45R18 | 100W | | 173
245/50R18 | 100W | | 190
255/35R18 | 94Y | | 165
255/45R18 | 103Y | | 201
255/50R18 | 106Y | | 214
255/55R18 | 109W | | 167
265/35R18 | 97Y | | 230
265/60R18 | 110H | | 182
205/50R19 | 94H | | 169
205/55R19 | 97V | | 159
215/50R19 | 97H | | 156
225/45R19 | 96W | | 188
225/50R19 | 100V | | 192
235/45R19 | 99Y | | 216
235/50R19 | 103W | | 186
245/45R19 | 102V | | 208
245/50R19 | 105V | | 200
255/55R19 | 111W | | 184
255/65R19 | 114V | | 241
265/50R19 | 110W | | 209
265/55R19 | 113W | | 293
275/45R19 | 108V | | 200
285/45R19 | 111W | | 227
195/55R20 | 95H | | 125
225/40R20 | 94Y | | 227
235/45R20 | 100V | | 246
235/50R20 | 104W | | 242
235/55R20 | 105H | VOL (Volvo) | 257
255/50R20 | 109H | VOL (Volvo) | 293
265/40R20 | 104Y | | 273
265/45R20 | 108Y | | 251
265/50R20 | 111V | | 241
275/45R20 | 110Y | | 232
285/40R20 | 108W | | 330
235/45R21 | 101T | | 244
245/45R21 | 104W | | 305
265/40R22 | 106W | | 337
275/40R22 | 108Y | | 295
"""),
    ("MICHELIN", "Alpin 7"): ("hiver", """
205/55R16 | 94H | XL | 97
195/55R16 | 87H | XL | 121
175/60R16 | 82H | | 155
195/60R16 | 89T | | 112
205/60R16 | 96H | XL | 113
215/55R16 | 97H | XL | 125
215/60R16 | 99H | XL | 128
215/65R16 | 98H | | 132
225/55R16 | 99H | XL | 140
195/65R15 | 91T | XL | 74
185/65R15 | 88T | XL | 79
195/45R17 | 81V | | 128
205/45R17 | 88V | XL | 164
205/50R17 | 93V | XL | 142
205/55R17 | 95V | XL | 163
215/50R17 | 95V | XL | 152
215/55R17 | 98V | XL | 162
215/60R17 | 100H | XL | 148
215/65R17 | 99H | XL | 163
225/45R17 | 94V | XL | 139
225/50R17 | 98V | XL | 147
225/55R17 | 101V | XL | 149
225/60R17 | 103H | XL | 195
225/65R17 | 106H | XL | 195
235/55R17 | 103V | XL | 182
235/65R17 | 104H | XL | 164
195/55R18 | 93H | XL | 169
195/60R18 | 96H | XL | 167
215/50R18 | 96V | XL | 193
215/55R18 | 99V | XL | 188
215/60R18 | 98H | | 186
225/50R18 | 99V | XL | 204
225/55R18 | 102V | XL | 184
225/60R18 | 104H | XL | 189
235/45R18 | 98V | XL | 178
235/50R18 | 101V | XL | 203
235/55R18 | 104H | XL | 182
235/60R18 | 107H | XL | 158
245/40R18 | 97V | XL | 161
245/45R18 | 100V | XL | 178
195/55R19 | 94T | XL | 160
205/55R19 | 97H | XL | 155
215/50R19 | 93T | | 190
225/50R19 | 100H | XL | 230
235/45R19 | 99V | XL | 209
235/50R19 | 103V | XL | 212
235/55R19 | 105V | XL | 203
195/55R20 | 95H | XL | 158
"""),
    ("MICHELIN", "Pilot Sport 5"): ("ete", """
195/45R16 | 84W | | 128
205/45R16 | 87W | XL | 139
205/50R16 | 87W | | 142
225/50R16 | 96Y | | 170
205/40R17 | 84Y | XL | 120
205/45R17 | 88Y | XL | 140
215/40R17 | 87Y | XL | 136
215/45R17 | 91Y | XL | 115
215/50R17 | 95Y | XL | 145
215/55R17 | 98Y | XL | 136
225/45R17 | 94Y | XL | 105
225/50R17 | 98Y | XL | 136
225/55R17 | 101Y | XL | 154
245/40R17 | 95Y | XL | 145
245/45R17 | 99Y | XL | 158
205/40R18 | 86Y | XL | 175
215/40R18 | 89Y | XL | 139
215/45R18 | 93Y | XL | 144
225/40R18 | 92Y | XL | 111
225/45R18 | 95Y | XL MO (Mercedes-Benz) | 144
225/50R18 | 99Y | XL | 167
235/40R18 | 95Y | XL | 133
235/45R18 | 98Y | XL | 169
235/50R18 | 101Y | XL | 169
245/35R18 | 92Y | XL | 169
245/40R18 | 97Y | XL | 139
245/45R18 | 100Y | XL | 144
245/50R18 | 104Y | XL | 186
255/35R18 | 94Y | XL | 154
255/40R18 | 99Y | XL MO (Mercedes-Benz) | 204
255/45R18 | 103Y | XL | 192
265/35R18 | 97Y | XL | 185
275/35R18 | 99Y | XL | 203
275/40R18 | 103Y | XL | 232
275/45R18 | 107Y | XL | 196
225/40R19 | 93Y | XL | 177
225/45R19 | 96Y | XL | 185
235/35R19 | 91Y | XL | 149
235/40R19 | 96Y | XL | 190
235/45R19 | 99Y | XL | 179
245/35R19 | 93Y | XL | 185
245/40R19 | 98Y | XL | 179
245/45R19 | 102Y | XL | 202
255/35R19 | 99Y | XL | 167
255/40R19 | 100Y | XL | 177
255/45R19 | 104Y | XL | 228
275/35R19 | 100Y | XL | 238
275/40R19 | 105Y | XL | 214
285/40R19 | 107Y | XL | 270
235/45R20 | 100W | XL MO (Mercedes-Benz) | 244
245/35R20 | 95Y | XL | 226
245/45R20 | 103Y | XL | 225
255/35R20 | 97Y | XL | 188
255/40R20 | 104Y | XL MO (Mercedes-Benz) | 224
275/45R20 | 110Y | XL | 222
255/35R21 | 101Y | XL | 291
255/40R21 | 102Y | XL R0 (Audi RS) | 279
285/35R21 | 105Y | R0 (Audi RS) | 334
315/35R22 | 115Y | * (BMW, Mini) | 474
"""),
    ("CONTINENTAL", "PremiumContact 7"): ("ete", """
205/60R16 | 96V | XL | 134
215/60R16 | 99V | XL | 143
215/65R16 | 102V | XL | 128
225/55R16 | 99W | XL | 156
205/45R17 | 88Y | XL | 119
205/55R17 | 95W | XL | 129
215/45R17 | 91W | | 132
215/50R17 | 95Y | XL | 127
215/55R17 | 98W | XL | 128
215/60R17 | 96V | | 133
215/65R17 | 99V | | 116
225/45R17 | 94Y | XL | 91
225/50R17 | 98Y | XL | 122
225/55R17 | 101Y | XL | 130
235/45R17 | 97Y | XL | 110
205/40R18 | 86Y | XL | 145
215/40R18 | 89Y | XL | 130
215/50R18 | 92V | | 138
215/55R18 | 99V | XL | 131
225/40R18 | 92Y | XL | 96
225/45R18 | 95Y | XL | 133
225/50R18 | 99W | XL | 152
225/55R18 | 98V | | 124
235/40R18 | 95Y | XL | 126
235/45R18 | 98Y | XL | 145
235/50R18 | 101Y | XL | 158
235/55R18 | 104Y | XL | 132
235/60R18 | 107V | XL | 136
245/35R18 | 92Y | XL | 149
245/40R18 | 97Y | XL | 125
245/45R18 | 96Y | XL | 135
245/50R18 | 100Y | | 176
255/40R18 | 99Y | XL MO (Mercedes-Benz) | 218
255/45R18 | 103Y | XL | 176
225/45R19 | 96Y | XL | 165
235/55R19 | 105Y | XL | 150
235/60R19 | 107V | XL | 151
245/45R19 | 102Y | XL | 178
255/50R19 | 107Y | XL | 169
255/55R19 | 111V | XL | 156
255/50R20 | 109Y | XL | 231
255/55R20 | 110Y | XL | 227
285/45R20 | 112Y | XL | 238
285/50R20 | 116W | XL | 259
265/40R21 | 108T | XL | 251
275/40R21 | 107Y | XL | 241
285/40R21 | 109Y | XL | 245
285/45R21 | 113V | | 314
315/35R21 | 111Y | XL | 286
"""),
    ("GOODYEAR", "Eagle F1 Asymmetric 6"): ("ete", """
205/40R17 | 84W | XL | 117
205/45R17 | 88Y | XL | 115
205/50R17 | 93Y | XL | 114
205/55R17 | 95Y | XL | 130
205/60R17 | 97W | XL | 156
205/65R17 | 100Y | XL | 126
215/40R17 | 87Y | XL | 176
215/45R17 | 91Y | XL | 106
225/45R17 | 94Y | XL | 85
225/50R17 | 98Y | XL | 118
225/55R17 | 101Y | XL | 124
225/60R17 | 99Y | | 143
235/45R17 | 97Y | XL | 105
235/55R17 | 103Y | XL | 138
245/40R17 | 95Y | XL | 166
245/45R17 | 99Y | XL | 196
215/50R18 | 92W | | 129
215/60R18 | 102W | XL | 148
225/35R18 | 87W | XL | 194
225/40R18 | 92Y | XL | 86
225/45R18 | 95Y | XL | 125
225/50R18 | 99W | XL * (BMW, Mini) | 137
225/55R18 | 102Y | XL | 147
225/60R18 | 104Y | XL | 181
235/40R18 | 95Y | XL | 118
235/45R18 | 98Y | XL | 133
235/50R18 | 101Y | XL | 148
235/55R18 | 104W | XL | 128
235/60R18 | 107W | XL | 139
245/35R18 | 92Y | XL | 145
245/40R18 | 97Y | XL | 118
245/45R18 | 100Y | XL | 135
245/50R18 | 104Y | XL | 165
255/35R18 | 94Y | XL | 173
255/40R18 | 99W | XL | 176
255/45R18 | 103Y | XL | 177
255/55R18 | 109Y | XL | 136
265/35R18 | 97Y | XL | 213
225/35R19 | 88Y | XL | 146
225/40R19 | 93Y | XL * (BMW, Mini) | 150
225/45R19 | 96W | XL * (BMW, Mini) | 146
235/35R19 | 91Y | XL | 131
235/40R19 | 96Y | XL N0 (Porsche) | 157
235/45R19 | 99Y | XL | 152
235/50R19 | 103Y | XL MO (Mercedes-Benz) | 164
235/55R19 | 105Y | XL + (Seat, Skoda, Volkswagen) | 139
235/65R19 | 109V | XL | 155
245/35R19 | 93Y | XL | 165
245/40R19 | 98Y | XL | 154
245/45R19 | 102Y | XL * (BMW, Mini) | 171
245/50R19 | 105Y | XL | 182
255/35R19 | 96Y | XL * (BMW, Mini) | 145
255/40R19 | 100Y | XL | 155
255/45R19 | 104Y | XL MO (Mercedes-Benz) | 167
255/50R19 | 107Y | XL + (Seat, Skoda, Volkswagen) | 156
255/55R19 | 111W | XL | 155
255/60R19 | 113W | XL | 178
265/50R19 | 110Y | XL | 177
275/35R19 | 100Y | XL | 198
275/40R19 | 105Y | XL | 194
285/30R19 | 98Y | XL | 210
285/40R19 | 107Y | XL | 276
235/40R20 | 96Y | XL | 210
235/45R20 | 100W | XL MO (Mercedes-Benz) | 183
235/50R20 | 104V | XL MO (Mercedes-Benz) | 170
235/55R20 | 105Y | XL | 185
245/40R20 | 99Y | | 196
245/45R20 | 103Y | XL | 202
255/40R20 | 101W | XL MO (Mercedes-Benz) | 183
255/45R20 | 105Y | XL | 202
255/50R20 | 109Y | XL | 195
255/55R20 | 110Y | XL | 217
265/45R20 | 108Y | XL | 195
275/40R20 | 106Y | XL | 203
275/45R20 | 110Y | XL | 209
275/50R20 | 113W | XL MO-S (Mercedes-Benz) | 254
285/35R20 | 104V | XL | 247
285/40R20 | 108Y | XL I* (BMW) | 227
285/45R20 | 112Y | XL | 239
295/40R20 | 110Y | XL | 233
305/40R20 | 112Y | XL | 282
315/35R20 | 110Y | XL | 243
235/40R21 | 98H | XL | 216
235/45R21 | 104V | XL MO (Mercedes-Benz) | 203
235/50R21 | 101W | | 245
245/30R21 | 91Y | XL | 251
245/35R21 | 96Y | XL | 222
245/40R21 | 100Y | XL | 239
255/35R21 | 98Y | XL | 231
255/40R21 | 102Y | XL * (BMW, Mini) | 225
255/45R21 | 106Y | XL | 242
265/35R21 | 101Y | XL | 228
265/40R21 | 105Y | XL MO (Mercedes-Benz) | 236
265/45R21 | 108Y | XL | 245
275/35R21 | 103Y | XL | 283
275/40R21 | 107Y | XL | 228
275/45R21 | 110Y | XL MO-S (Mercedes-Benz) | 201
285/35R21 | 105Y | XL | 257
285/40R21 | 109Y | XL | 289
285/45R21 | 113Y | XL * (BMW, Mini) | 312
295/30R21 | 102Y | XL | 296
295/35R21 | 107Y | XL | 206
295/40R21 | 111Y | XL | 224
315/35R21 | 111Y | XL | 283
315/40R21 | 115Y | XL MO-S (Mercedes-Benz) | 310
255/40R22 | 103Y | XL | 289
255/45R22 | 107Y | | 308
265/35R22 | 102Y | XL | 246
265/40R22 | 106Y | XL | 226
275/35R22 | 104Y | XL | 283
285/30R22 | 101Y | XL | 284
285/35R22 | 106Y | XL LR (Land Rover) | 308
285/40R22 | 110Y | XL MO-S (Mercedes-Benz) | 297
285/45R22 | 114Y | XL | 297
295/35R22 | 108Y | XL | 315
295/40R22 | 112Y | XL | 311
315/30R22 | 107Y | XL | 304
315/35R22 | 111Y | XL | 323
325/35R22 | 114Y | XL MO-S (Mercedes-Benz) | 345
285/40R23 | 111Y | XL | 333
295/35R23 | 108Y | XL | 313
305/30R23 | 105Y | XL | 362
315/25R23 | 102Y | XL | 307
325/35R23 | 115Y | XL | 309
"""),
    ("BRIDGESTONE", "Turanza 6"): ("ete", """
195/45R16 | 84V | XL | 93
195/50R16 | 88V | XL | 128
195/55R16 | 87V | XL | 97
195/60R16 | 89H | | 108
205/45R16 | 87W | XL | 121
205/50R16 | 87W | | 114
205/55R16 | 91W | XL | 79
205/60R16 | 96V | XL | 106
205/65R16 | 95W | | 149
215/45R16 | 90V | XL | 133
215/55R16 | 97W | XL | 96
215/60R16 | 99V | XL | 135
215/65R16 | 102V | XL | 92
215/70R16 | 100H | | 125
225/55R16 | 95Y | XL | 136
225/60R16 | 102W | XL | 156
225/70R16 | 103H | | 142
235/60R16 | 104H | XL | 139
205/40R17 | 84Y | | 107
205/45R17 | 88W | XL | 110
205/50R17 | 93Y | | 105
205/55R17 | 95V | XL | 103
205/65R17 | 100Y | | 132
215/40R17 | 87W | XL | 116
215/45R17 | 91Y | | 95
215/50R17 | 95Y | XL | 101
215/55R17 | 98Y | XL | 114
215/60R17 | 100H | XL | 98
215/65R17 | 99V | | 105
225/45R17 | 94Y | XL AO (Audi) | 77
225/50R17 | 98Y | XL | 108
225/55R17 | 101W | XL | 116
225/60R17 | 99V | | 138
225/65R17 | 102H | | 113
235/45R17 | 97Y | XL | 100
235/55R17 | 103Y | XL | 118
235/60R17 | 102V | | 130
235/65R17 | 108V | XL | 119
245/40R17 | 95Y | XL | 123
245/45R17 | 99Y | XL | 130
245/65R17 | 111H | XL | 148
255/60R17 | 106V | | 131
265/65R17 | 112H | | 142
275/55R17 | 109V | | 162
215/50R18 | 92W | | 129
215/55R18 | 99V | XL | 128
225/40R18 | 92Y | XL | 85
225/45R18 | 95Y | XL | 126
225/50R18 | 99W | XL | 136
225/55R18 | 102Y | XL RE0 (Audi) | 119
225/60R18 | 100V | | 126
235/40R18 | 95Y | XL | 112
235/45R18 | 98Y | XL | 137
235/50R18 | 97V | | 126
235/55R18 | 104W | | 122
235/60R18 | 107W | XL | 121
235/65R18 | 106H | | 126
245/40R18 | 97Y | XL | 111
245/45R18 | 100Y | XL | 122
245/50R18 | 100Y | | 156
255/35R18 | 94Y | XL | 147
255/45R18 | 103Y | XL | 162
255/55R18 | 109V | XL | 128
255/60R18 | 112V | XL | 131
265/35R18 | 97Y | XL | 166
265/60R18 | 110V | | 135
285/60R18 | 116V | | 186
205/55R19 | 97V | XL | 120
225/35R19 | 88Y | XL | 146
225/40R19 | 93Y | XL | 141
225/45R19 | 96W | XL | 145
225/50R19 | 96V | | 142
225/55R19 | 99V | | 127
235/35R19 | 91Y | XL | 122
235/40R19 | 96Y | XL | 151
235/45R19 | 99V | XL | 177
235/50R19 | 103W | MO (Mercedes-Benz) | 126
235/55R19 | 105W | XL | 134
245/35R19 | 93Y | XL | 162
245/40R19 | 98Y | XL | 144
245/45R19 | 102Y | XL RE0 (Audi) | 163
245/50R19 | 105W | XL | 178
245/55R19 | 103H | | 154
255/35R19 | 96Y | XL | 137
255/40R19 | 100Y | XL * (BMW, Mini) | 151
255/45R19 | 104Y | XL MO (Mercedes-Benz) | 171
255/50R19 | 107Y | XL | 147
255/55R19 | 111V | XL | 147
265/50R19 | 110Y | XL | 169
275/35R19 | 100Y | | 210
275/40R19 | 105Y | XL | 148
275/45R19 | 108Y | XL | 125
275/55R19 | 111V | | 176
195/55R20 | 95H | XL | 106
215/45R20 | 95H | XL | 169
225/40R20 | | | 184
235/40R20 | 96V | XL | 187
235/45R20 | 100W | XL MO (Mercedes-Benz) | 158
235/50R20 | 100T | | 207
235/55R20 | 102V | VOL (Volvo) | 199
245/35R20 | 98Y | XL | 173
245/40R20 | 99Y | XL * (BMW, Mini) | 147
245/45R20 | 103Y | XL | 172
255/35R20 | 97Y | XL | 158
255/40R20 | 101Y | XL RE0 (Audi) | 177
255/45R20 | 105Y | XL | 180
255/50R20 | 109Y | XL VOL (Volvo) | 187
255/55R20 | 110W | XL | 204
265/45R20 | 108Y | XL | 207
265/50R20 | 111W | XL | 238
275/35R20 | 102Y | XL | 210
275/40R20 | 106Y | XL | 174
275/45R20 | 110Y | XL | 182
275/50R20 | 113W | XL | 211
275/60R20 | 115H | | 205
285/40R20 | 108Y | XL | 243
285/50R20 | 112H | | 281
315/35R20 | 110Y | XL | 240
235/45R21 | 101T | XL | 267
245/35R21 | 96Y | XL | 194
245/40R21 | 100Y | XL | 229
255/35R21 | 98Y | XL | 229
255/40R21 | 102Y | XL * (BMW, Mini) | 221
265/45R21 | 104W | | 217
275/30R21 | 98Y | XL | 223
275/40R21 | 107Y | XL | 225
275/45R21 | 110Y | XL | 197
285/35R21 | 105Y | XL | 288
285/40R21 | 109Y | XL | 231
285/45R21 | 113Y | XL | 267
295/35R21 | 107Y | XL | 191
295/40R21 | 111Y | XL | 227
315/30R21 | 105Y | XL | 200
315/40R21 | 111Y | | 249
255/35R22 | 102Y | XL | 300
265/35R22 | 102W | XL | 270
275/35R22 | 104Y | XL | 227
275/40R22 | 107Y | XL | 241
285/30R22 | 104Y | XL | 263
285/45R22 | 110H | | 272
315/30R22 | 107Y | XL | 275
"""),
    ("PIRELLI", "Cinturato All Season SF3"): ("4saisons", """
185/65R15 | 92V | XL | 75
185/55R16 | 87V | | 154
195/45R16 | 84V | | 116
195/50R16 | 88V | | 130
195/55R16 | 91V | XL | 106
195/60R16 | 93V | | 119
205/45R16 | 83H | | 167
205/55R16 | 94V | XL | 91
205/60R16 | 96V | XL | 114
215/45R16 | 90V | | 154
215/55R16 | 97V | XL | 124
215/60R16 | 99V | XL | 135
215/65R16 | 102V | XL | 113
225/55R16 | 99Y | | 153
235/60R16 | 100H | | 165
175/65R17 | 87H | | 120
205/40R17 | 84W | XL | 122
205/45R17 | 88W | XL | 120
205/50R17 | 93W | XL | 123
205/55R17 | 95V | XL | 117
215/45R17 | 91Y | | 123
215/50R17 | 95W | XL | 126
215/55R17 | 98W | XL | 132
215/60R17 | 100V | XL | 119
215/65R17 | 103V | XL | 116
225/45R17 | 94W | XL | 94
225/50R17 | 98Y | XL | 124
225/55R17 | 101Y | XL | 126
225/60R17 | 103V | XL | 129
225/65R17 | 106V | XL | 125
235/45R17 | 97Y | XL | 111
235/55R17 | 103V | XL | 134
175/60R18 | 85R | | 128
195/60R18 | 96H | XL | 121
215/45R18 | 93Y | | 143
215/50R18 | 92W | | 140
215/55R18 | 99V | XL | 118
225/40R18 | 92Y | XL | 100
225/45R18 | 95Y | XL | 143
225/50R18 | 99W | XL | 153
225/55R18 | 102V | XL | 119
225/60R18 | 104Y | XL | 129
235/40R18 | 95Y | | 127
235/45R18 | 98Y | XL | 145
235/50R18 | 101V | XL | 140
235/55R18 | 104V | XL | 126
245/40R18 | 97Y | XL | 130
245/45R18 | 100Y | XL | 136
255/35R18 | 94Y | XL | 152
155/70R19 | 88T | | 150
205/55R19 | 97V | XL | 132
215/50R19 | 93H | XL | 142
225/40R19 | 93Y | XL | 169
225/45R19 | 96W | XL | 160
225/55R19 | 103V | XL | 141
235/35R19 | 91Y | XL | 154
235/40R19 | 96Y | XL | 171
235/45R19 | 99Y | XL | 185
235/50R19 | 103W | XL | 149
245/35R19 | 93Y | XL | 192
245/40R19 | 98Y | XL | 160
255/35R19 | 96Y | XL | 165
255/40R19 | 100Y | XL | 170
255/45R19 | 104Y | | 200
195/55R20 | 95H | XL | 106
215/45R20 | 95T | XL | 182
255/40R20 | 101Y | | 233
"""),
    ("VREDESTEIN", "Quatrac"): ("4saisons", """
145/65R15 | 72T | | 72
155/60R15 | 74T | | 79
165/60R15 | 77H | | 78
165/65R15 | 81T | | 71
175/55R15 | 77T | | 82
175/65R15 | 84H | | 70
185/55R15 | 82H | | 89
185/65R15 | 88H | | 69
195/50R15 | 82V | | 72
195/55R15 | 85H | | 101
195/60R15 | 88V | | 76
195/65R15 | 91V | XL | 66
205/60R15 | 91V | | 84
205/65R15 | 94H | | 94
185/50R16 | 81H | | 101
195/55R16 | 91V | XL | 92
195/60R16 | 89H | | 98
205/45R16 | 83H | | 113
205/50R16 | | | 116
205/55R16 | 91V | | 71
205/60R16 | 92H | | 101
215/55R16 | 97V | | 112
215/65R16 | 102V | | 98
215/70R16 | 100H | | 109
225/55R16 | 95V | | 123
225/70R16 | 103H | | 110
235/60R16 | 100H | | 119
245/70R16 | 111H | | 134
215/55R17 | 98V | | 116
225/45R17 | 94Y | XL | 90
225/50R17 | 98V | XL | 112
225/55R17 | 101W | | 119
235/65R17 | 108W | | 118
215/45R18 | 93Y | | 125
225/40R18 | 92Y | | 93
225/55R18 | 102V | | 120
225/60R18 | 104W | | 119
235/45R18 | 98Y | | 130
235/55R18 | 104V | | 117
245/40R18 | 97Y | | 120
245/45R18 | 100Y | | 128
235/55R19 | 105W | | 134
255/45R19 | 104Y | | 170
255/40R20 | 101Y | | 192
285/45R20 | 112Y | | 197
"""),
    ("KLEBER", "Quadraxer 3"): ("4saisons", """
175/65R14 | 86H | XL | 63
185/65R14 | 86T | | 72
165/60R15 | 77H | XL | 75
165/65R15 | 81T | | 70
175/55R15 | 77H | | 77
175/60R15 | 81H | | 86
175/65R15 | 88H | | 72
185/55R15 | 82H | XL | 82
185/60R15 | 88V | XL | 75
185/65R15 | 88H | XL | 70
195/50R15 | 82V | | 68
195/55R15 | 89V | | 88
195/60R15 | 92V | XL | 75
195/65R15 | 95V | XL | 68
205/60R15 | 95H | | 87
205/65R15 | 99V | | 92
185/50R16 | 81H | | 98
185/55R16 | 83V | | 105
195/45R16 | 84V | XL | 89
195/50R16 | 88V | | 104
195/55R16 | 91V | XL | 89
195/60R16 | 89H | | 96
205/45R16 | 83H | | 106
205/55R16 | 91V | XL | 69
205/60R16 | 96V | XL | 94
215/45R16 | 90V | XL | 113
215/55R16 | 97V | XL | 104
215/60R16 | 99V | XL | 109
225/55R16 | 99W | XL | 112
225/60R16 | 102W | | 126
205/40R17 | 84W | | 93
205/45R17 | 88V | XL | 103
205/50R17 | 93V | XL | 97
205/55R17 | 95V | XL | 105
215/40R17 | 87V | XL | 107
215/45R17 | 91W | XL | 98
215/50R17 | 95W | XL | 108
215/55R17 | 98W | XL | 112
225/45R17 | 94Y | XL | 86
225/50R17 | 98W | XL | 108
225/55R17 | 101W | XL | 113
235/45R17 | 97Y | XL | 97
245/45R17 | 99W | XL | 122
195/60R18 | 96H | XL | 115
215/45R18 | 93Y | XL | 121
215/55R18 | 99V | XL | 107
225/40R18 | 92Y | XL | 87
225/45R18 | 95Y | XL | 119
225/50R18 | 99W | | 131
225/55R18 | 102V | XL | 114
235/40R18 | 95W | | 112
235/45R18 | 98Y | | 124
245/40R18 | 97Y | XL | 111
245/45R18 | 100Y | XL | 128
205/55R19 | 97V | | 118
225/40R19 | 93Y | | 140
225/45R19 | 96W | XL | 149
235/35R19 | 91Y | | 128
235/40R19 | 96Y | | 149
245/35R19 | 93Y | | 152
245/40R19 | 98Y | | 144
245/45R19 | 102Y | | 151
255/35R19 | 96Y | | 144
255/40R19 | 100Y | | 145
195/55R20 | 95H | | 100
255/40R20 | 101W | | 158
"""),
    ("SAILUN", "Atrezzo 4Seasons"): ("4saisons", """
155/65R13 | 73T | | 45
155/70R13 | 75T | | 39
155/80R13 | 79T | | 40
155/65R14 | 75T | | 39
165/65R14 | 79T | | 43
165/70R14 | 81T | | 45
175/65R14 | 82T | | 44
185/60R14 | 82H | | 47
185/65R14 | 86T | | 44
155/60R15 | 74T | | 52
165/65R15 | 81T | | 47
175/55R15 | 77T | | 53
175/65R15 | 88H | XL | 46
185/55R15 | 82H | | 49
185/60R15 | 88H | | 49
185/65R15 | | XL | 49
195/50R15 | 82V | | 53
195/55R15 | 85H | | 52
195/60R15 | 88H | | 52
195/65R15 | | XL | 50
205/65R15 | 99V | | 60
195/45R16 | 84V | XL | 55
195/50R16 | 88V | XL | 57
195/55R16 | | | 55
205/55R16 | | | 56
205/60R16 | 96V | | 58
215/55R16 | | XL | 58
215/60R16 | 99H | | 62
215/65R16 | 102V | XL | 60
225/55R16 | 99W | XL | 64
225/45R17 | 94Y | XL | 55
"""),
    ("LAUFENN", "G Fit 4S LH71"): ("4saisons", """
155/70R13 | 75T | | 48
165/65R15 | 81T | | 60
215/55R17 | 98W | XL | 93
"""),
}

from .prix_releves_2 import RELEVES_2  # noqa: E402
from .prix_releves_3 import RELEVES_3  # noqa: E402
from .prix_releves_4 import RELEVES_4  # noqa: E402
from .prix_releves_5 import RELEVES_5  # noqa: E402
from .prix_releves_6 import RELEVES_6  # noqa: E402
from .prix_releves_7 import RELEVES_7  # noqa: E402
from .prix_releves_8 import RELEVES_8  # noqa: E402

RELEVES.update(RELEVES_2)
RELEVES.update(RELEVES_3)
RELEVES.update(RELEVES_4)
RELEVES.update(RELEVES_5)
for _cle_g, (_saison, _bloc) in [*RELEVES_6.items(), *RELEVES_7.items(), *RELEVES_8.items()]:      # séries 6 à 8 : on complète les gammes existantes
    RELEVES[_cle_g] = (RELEVES[_cle_g][0], RELEVES[_cle_g][1] + _bloc) if _cle_g in RELEVES else (_saison, _bloc)

# Codes d'homologation du comparateur → libellé du référentiel « CODE (constructeurs) »
CODES_OE = {
    "*": "BMW, Mini", "I*": "BMW", "MO": "Mercedes-Benz", "MO1": "AMG, Mercedes-Benz", "MO1A": "AMG, Mercedes-Benz", "MO-S": "Mercedes-Benz",
    "MOE": "Mercedes-Benz", "MO-V": "Mercedes-Benz", "AO": "Audi", "AO1": "Audi", "AOE": "Audi", "R0": "Audi RS",
    "RO1": "Audi", "RE0": "Audi", "VOL": "Volvo", "N0": "Porsche", "N1": "Porsche", "N2": "Porsche", "ND0": "Porsche",
    "NA0": "Porsche", "NB0": "Porsche", "NF0": "Porsche", "NG0": "Porsche", "NA6": "Porsche", "T0": "Tesla", "T1": "Tesla", "T2": "Tesla", "J": "Jaguar", "LR": "Land Rover",
    "MGT": "Maserati", "K1": "Ferrari", "K2": "Ferrari", "K3": "Ferrari", "POL": "Polestar", "BG": "Bugatti", "L1": "Lamborghini", "F01": "Ferrari", "F02": "Ferrari", "F03": "Ferrari", "F04": "Ferrari", "MC": "McLaren", "MC1": "McLaren", "ALP": "Alpina", "AR": "Alfa Romeo", "A6A": "Audi", "A8A": "Audi", "TPC": "General Motors", "FP": "Ford", "+": "Seat, Skoda, Volkswagen",
}
MARQUAGES_VALIDES = {"XL", "FR", "EV", "EVc", "M+S", "3PMSF", "C", "RG"}


def nettoyer_marquages(texte):
    """Marquages du comparateur → format du référentiel : XL, EVc, C…, homologations « CODE (constructeurs) »,
    RFT → R-F (version Run Flat). Les mentions inconnues (4PR, SBL, BSW, schwarz…) sont ignorées."""
    garde = [f"{c} ({q})" for c, q in re.findall(r"(\S+)\s*\(([^)]*)\)", texte or "")]
    reste = re.sub(r"\S+\s*\([^)]*\)", " ", texte or "").replace(",", " ")
    for jeton in reste.split():
        morceaux = [jeton]
        if jeton.endswith("*") and len(jeton) > 1 and jeton[:-1] not in CODES_OE:
            morceaux = [jeton[:-1], "*"]                    # « XL* » → XL + homologation BMW
        for m in morceaux:
            if m in ("RFT", "R-F", "ZP"):
                garde.append("R-F")
            elif m in MARQUAGES_VALIDES:
                garde.append(m)
            elif m in CODES_OE:
                garde.append(f"{m} ({CODES_OE[m]})")
    return " ".join(dict.fromkeys(garde))


RE_DIM = re.compile(r"^\s*(\d{3})/(\d{2})\s*Z?R\s*(\d{2})\s*$")
RE_CODE = re.compile(r"^(\d{2,3})([A-Z])$")


def categorie(manufacturier):
    m = (manufacturier or "").upper()
    for nom, marques in CATEGORIES.items():
        if m in marques:
            return nom
    return "economique"


def _lignes():
    """(marque, gamme, saison, largeur, hauteur, jante, charge, vitesse, marquages, prix) des relevés."""
    for (marque, gamme), (saison, bloc) in RELEVES.items():
        for ligne in bloc.strip().splitlines():
            champs = [c.strip() for c in ligne.split("|")]
            if len(champs) != 4:
                continue
            dim, code, marquages, prix = champs
            m = RE_DIM.match(dim)
            if not m or not m.group(1).endswith("5"):          # largeurs auto : 135, 145… (pas les motos)
                continue
            if not (prix.replace(".", "").isdigit() or prix == "-"):
                continue
            c = RE_CODE.match(code)
            yield (marque, gamme, saison, *m.groups(), *(c.groups() if c else ("", "")),
                   nettoyer_marquages(marquages), Decimal(prix) if prix != "-" else None)


def _cle(gamme):
    return re.sub(r"[^a-z0-9+]", "", (gamme or "").casefold())


def _construire():
    brut = {}
    for marque, gamme, _s, l, h, j, *_reste, prix in _lignes():
        if prix is None:
            continue
        brut.setdefault((marque, _cle(gamme)), {}).setdefault((l, h, j), []).append(prix)
    releves, par_categorie, par_dimension = {}, {}, {}
    for (marque, gamme), dims in brut.items():
        par_jante = {}
        for (l, h, j), prix in dims.items():
            par_jante.setdefault(j, []).append(min(prix))
        medianes = {j: statistics.median(v) for j, v in par_jante.items()}
        propres = {}
        for (l, h, j), prix in dims.items():
            p = min(prix)
            if p < 35 or p > Decimal("2.2") * medianes[j]:
                continue                      # prix aberrant (promo erronée, lot, autre article)
            propres[(l, h, j)] = p
            par_dimension.setdefault((categorie(marque), l, h, j), []).append(p)
            # ramené à une largeur de référence de 225 mm pour l'estimation
            par_categorie.setdefault((categorie(marque), j), []).append(
                p * (Decimal(225) / Decimal(l)) ** Decimal("0.6"))
        releves[(marque, gamme)] = propres
    # Prix de référence par catégorie et diamètre : 35e centile (les dimensions courantes sont les moins chères),
    # rendu croissant avec le diamètre
    medianes_cat = {}
    for (cat, j), v in par_categorie.items():
        if len(v) >= 3:
            v = sorted(v)
            medianes_cat[(cat, j)] = v[int(len(v) * 0.35)]
    for cat in {c for c, _j in medianes_cat}:
        precedent = Decimal(0)
        for j in sorted((int(jj) for c, jj in medianes_cat if c == cat)):
            precedent = medianes_cat[(cat, str(j))] = max(medianes_cat[(cat, str(j))], precedent)
    dimensions = {k: statistics.median(v) for k, v in par_dimension.items() if len(v) >= 2}
    return releves, medianes_cat, dimensions


_RELEVES, _MEDIANES, _DIMENSIONS = _construire()


def prix_indicatif(manufacturier, gamme, largeur, hauteur, jante):
    """
    Prix approximatif TVAC d'un pneu : {"prix": Decimal, "mode": "releve" | "estimation", "source": str}
    ou None si rien ne permet de l'estimer.
    """
    marque = (manufacturier or "").upper()
    l, h, j = str(largeur or ""), str(hauteur or ""), str(jante or "")
    p = _RELEVES.get((marque, _cle(gamme)), {}).get((l, h, j))
    if p is not None:
        return {"prix": p.quantize(Decimal("1")), "mode": "releve", "source": SOURCE}
    if not (l.isdigit() and j.isdigit()):
        return None
    if not 10 <= int(j) <= 30:
        # jante métrique en mm (125 R 400, TRX 390…) : pas d'estimation à partir des diamètres en pouces
        return None
    cat = categorie(marque)
    meme_dimension = _DIMENSIONS.get((cat, l, h, j))
    base = _MEDIANES.get((cat, j))
    if meme_dimension is not None:
        # médiane des autres gammes de la même catégorie relevées dans cette dimension
        base = meme_dimension * (Decimal(225) / Decimal(l)) ** Decimal("0.6")
    elif base is None:
        # diamètre non relevé dans la catégorie : plus proche diamètre relevé, +12 % par pouce
        diametres = sorted(int(x) for c, x in _MEDIANES if c == cat)
        if not diametres:
            return None
        proche = min(diametres, key=lambda d: abs(d - int(j)))
        base = _MEDIANES[(cat, str(proche))] * (Decimal("1.12") ** (int(j) - proche))
    prix = base * (Decimal(l) / Decimal(225)) ** Decimal("0.6")      # largeur : effet atténué
    nom = (gamme or "").casefold()
    if "cup 2" in nom or "trofeo" in nom or "sport s 5" in nom or "corsa" in nom:
        prix *= Decimal("1.5")                                         # semi-slick / pneu circuit
    if "run flat" in nom:
        prix *= Decimal("1.25")                                        # version runflat
    elif "seal inside" in nom:
        prix *= Decimal("1.2")                                         # version anti-crevaison
    return {"prix": prix.quantize(Decimal("1")), "mode": "estimation", "source": SOURCE}


def pneus_prix():
    """Tailles des relevés (indice lisible) au format du référentiel : complète les autres sources."""
    from .michelin import analyser
    res = []
    for marque, gamme, saison, l, h, j, charge, vitesse, marquages, _prix in _lignes():
        if not charge:
            continue
        d = analyser(f"{l}/{h}R{j} {charge}{vitesse} {marquages}")
        if d:
            jetons = d["marquages"].split()
            nom = f"{gamme} Run Flat" if ("R-F" in jetons or "ZP" in jetons) else gamme
            res.append({"manufacturier": marque, "nom_type": nom[:50], "type_pneus": saison, **d})
    return res
