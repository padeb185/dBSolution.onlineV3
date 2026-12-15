"""
Cotes constructeur des moteurs : alésage × course (mm).

Valeurs vérifiées sur les fiches techniques publiées (articles Wikipédia des familles de moteurs,
qui reprennent les données constructeur), puis contrôlées par le calcul :
    cylindrée = π/4 × alésage² × course × nombre de cylindres
Une règle ne s'applique à un moteur que si la cylindrée ainsi calculée correspond à la sienne
(± 2,5 %, ou ± 55 cm³ : les cylindrées du référentiel sont arrondies au dixième de litre).

REGLES : (groupe de marques, motif du code moteur, carburant, nombre de cylindres, alésage, course, famille)
  - motif : expression régulière cherchée dans le code moteur (majuscules, « _ » remplacé par « - ») ;
  - carburant : "ESS", "DSL" ou "" (indifférent) ; cylindres : nombre ou 0 (indifférent).
Plusieurs règles peuvent convenir : celle dont la cylindrée calculée est la plus proche l'emporte.

COTES : valeurs exactes par (motoriste, code_moteur), prioritaires sur les règles (taux de compression compris).
"""
import math
import re

VAG = {"volkswagen", "audi", "audi rs", "seat", "skoda", "cupra", "porsche", "bentley", "lamborghini"}
BMW = {"bmw", "bmw m", "mini", "alpina"}
PSA = {"peugeot", "citroën", "citroen", "citroën sport", "ds automobiles", "ds", "opel", "peugeot sport", "vauxhall"}
RENAULT = {"renault", "dacia", "alpine", "renault sport", "nissan"}
FORD = {"ford", "ford performance"}
FIAT = {"fiat", "abarth", "alfa romeo", "lancia", "jeep"}
MERCEDES = {"mercedes-benz", "mercedes", "mercedes-amg", "amg", "smart"}
TOYOTA = {"toyota", "lexus"}
OPEL = {"opel", "vauxhall"}
VOLVO = {"volvo", "polestar"}
HYUNDAI = {"hyundai", "kia", "genesis"}
HONDA = {"honda", "acura"}
MAZDA = {"mazda"}
NISSAN = {"nissan", "infiniti", "datsun"}
MINI = {"mini"}
SUZUKI = {"suzuki"}
SUBARU = {"subaru"}
MITSU = {"mitsubishi"}
JLR = {"jaguar", "land rover", "range rover"}
PORSCHE = {"porsche"}
GM_US = {"chevrolet", "cadillac", "gmc", "buick", "pontiac", "holden", "hummer", "oldsmobile", "chevrolet corvette"}
MOPAR = {"chrysler", "dodge", "dodge srt", "jeep", "ram"}
FERRARI = {"ferrari"}
MASERATI = {"maserati"}
LAMBO = {"lamborghini"}
MCLAREN = {"mclaren"}


class _ToutesMarques(frozenset):
    """Groupe qui accepte toutes les marques (cotes imposées par un règlement)."""
    def __contains__(self, item):
        return True


TOUTES_MARQUES = _ToutesMarques()
FORDX = {"ford", "ford performance", "lincoln", "mercury", "caterham"}
GMX = GM_US | {"general motors"}
ROVERG = {"rover", "mg", "morgan", "land rover", "range rover", "triumph"}
BENTLEY_RR = {"bentley", "rolls-royce"}
ASTON = {"aston martin"}
ISUZU = {"isuzu"}
PRVG = PSA | RENAULT | VOLVO | {"delorean", "prv"}
VMG = MOPAR | FIAT | {"vm motori"}
DAEWOO = {"daewoo", "chevrolet"}

R = [
    # --- Groupe Volkswagen (EA111 / EA211 / EA827 / EA113 / EA888 / TDI) ---
    (VAG, r"EA888", "ESS", 4, 82.5, 84.1, "EA888 1.8"),
    (VAG, r"EA888|EA113|EA827|TFSI|TSI|FSI|AEH", "ESS", 4, 82.5, 92.8, "EA827 / EA113 / EA888 2.0"),
    (VAG, r"EA827|EA113|^1\.8T|BDF-1\.8T", "ESS", 4, 81.0, 86.4, "EA827 / EA113 1.8"),
    (VAG, r"EA827|EA113", "ESS", 4, 81.0, 77.4, "EA827 / EA113 1.6"),
    (VAG, r"EA211|TSI|TFSI|MPI", "ESS", 3, 74.5, 76.4, "EA211 1.0"),
    (VAG, r"EA111", "ESS", 3, 76.5, 86.9, "EA111 1.2 (3 cyl.)"),
    (VAG, r"EA211|EA111|TSI|TFSI", "ESS", 4, 71.0, 75.6, "EA111 / EA211 1.2 TSI"),
    (VAG, r"EA211", "ESS", 4, 74.5, 80.0, "EA211 1.4"),
    (VAG, r"EA111", "ESS", 4, 76.5, 75.6, "EA111 1.4"),
    (VAG, r"EA211|TSI|TFSI|ETSI|EHYBRID", "ESS", 4, 74.5, 85.9, "EA211 evo 1.5"),
    (VAG, r"EA111|FSI", "ESS", 4, 76.5, 86.9, "EA111 1.6"),
    (VAG, r"EA837", "ESS", 6, 84.5, 89.0, "EA837 3.0 TFSI"),
    (VAG, r"EA837", "ESS", 6, 84.5, 82.4, "EA837 2.8 FSI"),
    (VAG, r"EA837", "ESS", 6, 84.5, 95.0, "EA837 3.2 FSI"),
    (VAG, r"EA839|V6TT|V6T", "ESS", 6, 84.5, 86.0, "EA839 2.9 TFSI"),
    (VAG, r"EA839", "ESS", 6, 84.5, 89.0, "EA839 3.0 TFSI"),
    (VAG, r"EA855", "ESS", 5, 82.5, 92.8, "EA855 2.5 TFSI"),
    (VAG, r"^KV$|R5-2\.2|5C-2\.2", "ESS", 5, 81.0, 86.4, "Audi 5 cyl. 2.2"),
    (VAG, r"V10", "ESS", 10, 84.5, 92.8, "V10 5.2 FSI"),
    (VAG, r"4\.0TFSI", "ESS", 8, 86.0, 86.0, "4.0 TFSI V8"),
    (VAG, r"VR6", "ESS", 6, 81.0, 90.3, "VR6 2.8"),
    (VAG, r"TDI|SDI|EA18|EA28|1Z|AHU|ALH|BKD|CAYC|CBBB|CJAA|CRKB|CUNA|DM-|DW-", "DSL", 4, 79.5, 95.5, "1.9 TDI / SDI"),
    (VAG, r"TDI|SDI|EA18|EA28|BKD|CAYC|CBBB|CJAA|CRKB|CUNA|DM-|DW-", "DSL", 4, 81.0, 95.5, "2.0 TDI"),
    (VAG, r"TDI|EA189|EA288", "DSL", 4, 79.5, 80.5, "1.6 TDI"),
    (VAG, r"TDI|EA188|EA288", "DSL", 3, 79.5, 95.5, "1.4 TDI (3 cyl.)"),
    (VAG, r"TDI|EA189", "DSL", 3, 79.5, 80.5, "1.2 TDI (3 cyl.)"),
    (VAG, r"TDI", "DSL", 6, 83.0, 91.4, "3.0 V6 TDI"),

    # --- BMW / MINI ---
    (BMW, r"^B38", "", 3, 82.0, 94.6, "B38"),
    (BMW, r"^B48", "", 4, 82.0, 94.6, "B48"),
    (BMW, r"^B58", "", 6, 82.0, 94.6, "B58"),
    (BMW, r"^B37", "", 3, 84.0, 90.0, "B37"),
    (BMW, r"^B47", "", 4, 84.0, 90.0, "B47"),
    (BMW, r"^B57", "", 6, 84.0, 90.0, "B57"),
    (BMW, r"^N47", "", 4, 84.0, 90.0, "N47"),
    (BMW, r"^N57", "", 6, 84.0, 90.0, "N57"),
    (BMW, r"^N20", "", 4, 84.0, 90.0, "N20"),
    (BMW, r"^N54|^N55|^S55", "", 6, 84.0, 89.6, "N54 / N55 / S55"),
    (BMW, r"^S58", "", 6, 84.0, 90.0, "S58"),
    (BMW, r"^S14", "", 4, 93.4, 84.0, "S14 2.3"),
    (BMW, r"^N52", "", 6, 85.0, 88.0, "N52 3.0"),
    (BMW, r"^N63|^S63", "", 8, 89.0, 88.3, "N63 / S63"),
    (BMW, r"^M54", "", 6, 84.0, 89.6, "M54 3.0"),
    (BMW, r"^M57", "", 6, 84.0, 90.0, "M57 3.0"),

    # --- Stellantis ex-PSA (aussi Opel / Vauxhall récents) ---
    (PSA, r"PURETECH|EB2", "ESS", 3, 75.0, 90.5, "EB2 PureTech 1.2"),
    (PSA, r"THP|VTI|EP6", "ESS", 4, 77.0, 85.8, "EP6 1.6 (Prince)"),
    (PSA, r"EW10", "ESS", 4, 85.0, 88.0, "EW10 2.0"),
    (PSA, r"TU5", "ESS", 4, 78.5, 82.0, "TU5 1.6"),
    (PSA, r"TU3", "ESS", 4, 75.0, 77.0, "TU3 1.4"),
    (PSA, r"BLUEHDI|DV5", "DSL", 4, 75.0, 84.8, "DV5 1.5 BlueHDi"),
    (PSA, r"HDI|DV6", "DSL", 4, 75.0, 88.3, "DV6 1.6 HDi"),
    (PSA, r"HDI|DW10", "DSL", 4, 85.0, 88.0, "DW10 2.0 HDi"),
    (PSA, r"HDI|DW12", "DSL", 4, 85.0, 96.0, "DW12 2.2 HDi"),

    # --- Renault / Dacia / Alpine / Nissan (alliance) ---
    (RENAULT, r"DCI|K9K", "DSL", 4, 76.0, 80.5, "K9K 1.5 dCi"),
    (RENAULT, r"DCI|R9M", "DSL", 4, 80.0, 79.5, "R9M 1.6 dCi"),
    (RENAULT, r"DCI|M9R", "DSL", 4, 84.0, 90.0, "M9R 2.0 dCi"),
    (RENAULT, r"TCE|H4B", "ESS", 3, 72.2, 73.1, "H4Bt 0.9 TCe"),
    (RENAULT, r"TCE|H4D", "ESS", 3, 72.2, 81.3, "H4Dt 1.0 TCe"),
    (RENAULT, r"TCE|H5F", "ESS", 4, 72.2, 73.1, "H5Ft 1.2 TCe"),
    (RENAULT, r"TCE|H5H", "ESS", 4, 72.2, 81.4, "H5Ht 1.3 TCe"),
    (RENAULT, r"K4M|K7M", "ESS", 4, 79.5, 80.5, "K4M / K7M 1.6"),
    (RENAULT, r"F4R", "ESS", 4, 82.7, 93.0, "F4R 2.0"),

    # --- Ford ---
    (FORD, r"ECOBOOST", "ESS", 3, 71.9, 82.0, "1.0 EcoBoost (Fox)"),
    (FORD, r"ECOBOOST", "ESS", 3, 84.0, 90.0, "1.5 EcoBoost (Dragon)"),
    (FORD, r"ECOBOOST|DURATEC-HE", "ESS", 4, 87.5, 83.1, "2.0 EcoBoost / Duratec HE"),
    (FORD, r"ECOBOOST|DURATEC-HE", "ESS", 4, 87.5, 94.0, "2.3 EcoBoost / Duratec HE"),
    (FORD, r"ECOBLUE|TDCI|DV6", "DSL", 4, 73.5, 88.3, "1.5 TDCi / EcoBlue"),
    (FORD, r"ECOBLUE", "DSL", 4, 84.0, 90.0, "2.0 EcoBlue (Panther)"),

    # --- Fiat / Abarth / Alfa Romeo / Lancia / Jeep ---
    (FIAT, r"FIRE(?!FLY)", "ESS", 4, 70.8, 78.86, "FIRE 1.2 8v"),
    (FIAT, r"FIRE(?!FLY)|T-?JET|MULTIAIR|^500AB|^595|^695|^124SPIDER", "ESS", 4, 72.0, 84.0, "FIRE / T-Jet / MultiAir 1.4"),
    (FIAT, r"MULTIJET|MJT|^MJ-", "DSL", 4, 69.6, 82.0, "1.3 MultiJet"),
    (FIAT, r"TWINAIR", "ESS", 2, 80.5, 86.0, "TwinAir 0.9"),
    (FIAT, r"FIREFLY", "ESS", 3, 70.0, 86.5, "FireFly 1.0"),
    (FIAT, r"FIREFLY", "ESS", 4, 70.0, 86.5, "FireFly 1.3"),

    # --- Mercedes-Benz / AMG ---
    (MERCEDES, r"OM651", "DSL", 4, 83.0, 99.0, "OM651"),
    (MERCEDES, r"OM654", "DSL", 4, 82.0, 92.3, "OM654"),
    (MERCEDES, r"M274|M264|M260|M139|M133|A45-AMG", "ESS", 4, 83.0, 92.0, "M274 / M264 / M133 / M139 2.0"),
    (MERCEDES, r"M256", "ESS", 6, 83.0, 92.0, "M256 3.0"),
    (MERCEDES, r"M177|M178|AMG-GT-R-4\.0|C63-AMG-4\.0", "ESS", 8, 83.0, 92.0, "M177 / M178 4.0 V8"),
    (MERCEDES, r"M276|M272", "ESS", 6, 92.9, 86.0, "M272 / M276 3.5 V6"),

    # --- Toyota / Lexus ---
    (TOYOTA, r"2ZR", "ESS", 4, 80.5, 88.3, "2ZR 1.8"),
    (TOYOTA, r"M20A", "ESS", 4, 80.5, 97.6, "M20A 2.0 Dynamic Force"),
    (TOYOTA, r"^1NZ", "ESS", 4, 75.0, 84.7, "1NZ 1.5"),
    (TOYOTA, r"^2NZ", "ESS", 4, 75.0, 73.5, "2NZ 1.3"),
    (TOYOTA, r"^1ZZ", "ESS", 4, 79.0, 91.5, "1ZZ 1.8"),
    (TOYOTA, r"^2ZZ", "ESS", 4, 82.0, 85.0, "2ZZ 1.8"),
    (TOYOTA, r"^1AZ|^3S-", "ESS", 4, 86.0, 86.0, "1AZ / 3S 2.0"),
    (TOYOTA, r"^2AZ", "ESS", 4, 88.5, 96.0, "2AZ 2.4"),
    (TOYOTA, r"^2AR", "ESS", 4, 90.0, 98.0, "2AR 2.5"),
    (TOYOTA, r"^A25A", "ESS", 4, 87.5, 103.4, "A25A 2.5 Dynamic Force"),
    (TOYOTA, r"^1KR", "ESS", 3, 71.0, 84.0, "1KR 1.0"),
    (TOYOTA, r"^1NR", "ESS", 4, 72.5, 80.5, "1NR 1.33"),
    (TOYOTA, r"^2NR", "ESS", 4, 72.5, 90.6, "2NR 1.5"),
    (TOYOTA, r"^8NR", "ESS", 4, 71.5, 74.5, "8NR 1.2 turbo"),
    (TOYOTA, r"^1ZR", "ESS", 4, 80.5, 78.5, "1ZR 1.6"),
    (TOYOTA, r"^3ZR", "ESS", 4, 80.5, 97.6, "3ZR 2.0"),
    (TOYOTA, r"^4A-", "ESS", 4, 81.0, 77.0, "4A 1.6"),
    (TOYOTA, r"^2GR", "ESS", 6, 94.0, 83.0, "2GR 3.5 V6"),
    (TOYOTA, r"^1GR", "ESS", 6, 94.0, 95.0, "1GR 4.0 V6"),
    (TOYOTA, r"^2JZ", "ESS", 6, 86.0, 86.0, "2JZ 3.0"),
    (TOYOTA, r"^2UZ", "ESS", 8, 94.0, 84.0, "2UZ 4.7 V8"),
    (TOYOTA, r"^1ND", "DSL", 4, 73.0, 81.5, "1ND-TV 1.4 D-4D"),
    (TOYOTA, r"^1AD", "DSL", 4, 86.0, 86.0, "1AD 2.0 D-4D"),
    (TOYOTA, r"^2AD", "DSL", 4, 86.0, 96.0, "2AD 2.2 D-4D"),
    (TOYOTA, r"^1CD", "DSL", 4, 82.2, 94.0, "1CD 2.0 D-4D"),
    (TOYOTA, r"^1KD|^1KZ", "DSL", 4, 96.0, 103.0, "1KD / 1KZ 3.0"),
    (TOYOTA, r"^2KD", "DSL", 4, 92.0, 93.8, "2KD 2.5 D-4D"),
    (TOYOTA, r"^1GD", "DSL", 4, 92.0, 103.6, "1GD 2.8 D-4D"),
    (TOYOTA, r"^2GD", "DSL", 4, 92.0, 90.0, "2GD 2.4 D-4D"),
    (TOYOTA, r"^1VD", "DSL", 8, 86.0, 96.0, "1VD 4.5 V8"),
    (TOYOTA, r"^1HD", "DSL", 6, 94.0, 100.0, "1HD 4.2"),

    # --- Opel / Vauxhall (GM) ---
    (OPEL, r"FAM1|A16XHT|A16LET|Z16LET|X16XEL|Z16XEP|Z16XER", "ESS", 4, 79.0, 81.5, "GM Family 1 1.6"),
    (OPEL, r"FAM1", "ESS", 4, 77.6, 73.4, "GM Family 1 1.4"),
    (OPEL, r"FAM1", "ESS", 4, 80.5, 88.2, "GM Family 1 1.8"),
    (OPEL, r"^B14XFT", "ESS", 4, 74.0, 81.3, "GM SGE 1.4 turbo"),
    (OPEL, r"^B10XFT", "ESS", 3, 74.0, 77.4, "GM SGE 1.0 turbo"),
    (OPEL, r"^A20NHT|^Z20LE", "ESS", 4, 86.0, 86.0, "GM 2.0 turbo"),
    (OPEL, r"^A20DTH", "DSL", 4, 83.0, 90.4, "A20DTH 2.0 CDTI"),
    (OPEL, r"^D12XHT", "ESS", 3, 75.0, 90.5, "EB2 PureTech 1.2"),

    # --- Volvo ---
    (VOLVO, r"^B4204T|^D4204T|^B3154T|^B5-2\.0|^T5-2\.0|^T6-2\.0|^T8-2\.0", "", 0, 82.0, 93.2, "VEA Drive-E 2.0 / 1.5"),
    (VOLVO, r"^B5254T", "ESS", 5, 83.0, 93.2, "Modular 2.5 T"),
    (VOLVO, r"^B5234T|^T5-2\.3", "ESS", 5, 81.0, 90.0, "Modular 2.3 T"),
    (VOLVO, r"^B5244S", "ESS", 5, 83.0, 90.0, "Modular 2.4"),
    (VOLVO, r"^B5204T", "ESS", 5, 81.0, 77.0, "Modular 2.0 T"),
    (VOLVO, r"^D5-2\.4|^D5244", "DSL", 5, 81.0, 93.2, "D5 2.4"),
    (VOLVO, r"^B6304T", "ESS", 6, 82.0, 93.2, "SI6 3.0 T"),
    (VOLVO, r"^B6324S", "ESS", 6, 84.0, 96.0, "SI6 3.2"),
    (VOLVO, r"^B8444S", "ESS", 8, 94.0, 79.5, "B8444S 4.4 V8"),
    (VOLVO, r"^B4164T", "ESS", 4, 79.0, 81.4, "1.6 T (EcoBoost)"),
    (VOLVO, r"^D4164T", "DSL", 4, 75.0, 88.3, "1.6 D (DV6)"),

    # --- Hyundai / Kia ---
    (HYUNDAI, r"KAPPA|G3LC", "ESS", 3, 71.0, 84.0, "Kappa 1.0"),
    (HYUNDAI, r"KAPPA", "ESS", 4, 71.0, 78.8, "Kappa 1.2"),
    (HYUNDAI, r"KAPPA", "ESS", 4, 71.6, 84.0, "Kappa 1.4 T-GDi"),
    (HYUNDAI, r"GAMMA|G4FA", "ESS", 4, 77.0, 75.0, "Gamma 1.4"),
    (HYUNDAI, r"GAMMA|G4FC|G4FJ|NU 1\.6", "ESS", 4, 77.0, 85.44, "Gamma 1.6"),
    (HYUNDAI, r"NU", "ESS", 4, 81.0, 97.0, "Nu 2.0"),
    (HYUNDAI, r"NU", "ESS", 4, 81.0, 87.2, "Nu 1.8"),
    (HYUNDAI, r"BETA", "ESS", 4, 82.0, 93.5, "Beta 2.0"),
    (HYUNDAI, r"BETA", "ESS", 4, 76.5, 87.0, "Beta 1.6"),
    (HYUNDAI, r"BETA", "ESS", 4, 82.0, 85.0, "Beta 1.8"),
    (HYUNDAI, r"U2|D4FB|D4FE", "DSL", 4, 77.2, 84.5, "U2 1.6 CRDi"),
    (HYUNDAI, r"^R 2\.2|^R-2\.2|D4HB", "DSL", 4, 85.4, 96.0, "R 2.2 CRDi"),
    (HYUNDAI, r"^D-2\.0|D4EA", "DSL", 4, 83.0, 92.0, "D 2.0 CRDi"),

    # --- Honda / Acura ---
    (HONDA, r"^K20", "ESS", 4, 86.0, 86.0, "K20 2.0"),
    (HONDA, r"^K24", "ESS", 4, 87.0, 99.0, "K24 2.4"),
    (HONDA, r"^L15", "ESS", 4, 73.0, 89.5, "L15B 1.5"),
    (HONDA, r"^R18", "ESS", 4, 81.0, 87.3, "R18 1.8"),
    (HONDA, r"^B16", "ESS", 4, 81.0, 77.4, "B16 1.6"),
    (HONDA, r"^B18C", "ESS", 4, 81.0, 87.2, "B18C 1.8"),
    (HONDA, r"^F20C", "ESS", 4, 87.0, 84.0, "F20C 2.0"),
    (HONDA, r"^H22", "ESS", 4, 87.0, 90.7, "H22 2.2"),
    (HONDA, r"^D16", "ESS", 4, 75.0, 90.0, "D16 1.6"),
    (HONDA, r"^J35", "ESS", 6, 89.0, 93.0, "J35 3.5 V6"),
    (HONDA, r"^J32", "ESS", 6, 89.0, 86.0, "J32 3.2 V6"),
    (HONDA, r"^J37", "ESS", 6, 90.0, 96.0, "J37 3.7 V6"),
    (HONDA, r"^P10", "ESS", 3, 73.0, 78.7, "P10 1.0 VTEC Turbo"),
    (HONDA, r"IDTEC|N16", "DSL", 4, 76.0, 88.0, "N16 1.6 i-DTEC"),
    (HONDA, r"IDTEC|ICTDI|N22", "DSL", 4, 85.0, 96.9, "N22 2.2 i-CTDi / i-DTEC"),

    # --- Mazda ---
    (MAZDA, r"SKY-?G|SKYACTIVG|SKYACTIVX", "ESS", 4, 74.5, 85.8, "Skyactiv-G 1.5"),
    (MAZDA, r"SKY-?G|SKYACTIVG|SKYACTIVX", "ESS", 4, 83.5, 91.2, "Skyactiv-G / X 2.0"),
    (MAZDA, r"SKY-?G|MZR", "ESS", 4, 89.0, 100.0, "Skyactiv-G / MZR 2.5"),
    (MAZDA, r"SKY-D", "DSL", 4, 76.0, 82.6, "Skyactiv-D 1.5"),
    (MAZDA, r"SKY-D", "DSL", 4, 79.0, 89.6, "Skyactiv-D 1.8"),
    (MAZDA, r"SKY-D", "DSL", 4, 86.0, 94.2, "Skyactiv-D 2.2"),
    (MAZDA, r"^MZR-[0-9]", "ESS", 4, 87.5, 83.1, "MZR 2.0"),
    (MAZDA, r"^MZR-[0-9]|MAZDA6-2\.3", "ESS", 4, 87.5, 94.0, "MZR 2.3"),
    (MAZDA, r"^MZR-[0-9]", "ESS", 4, 83.0, 83.1, "MZR 1.8"),
    (MAZDA, r"^MZR-[0-9]|MZ-B6|MX5-1\.6", "ESS", 4, 78.0, 83.6, "MZR / B6 1.6"),
    (MAZDA, r"MZ-BP", "ESS", 4, 83.0, 85.0, "BP 1.8"),
    (MAZDA, r"MZR-CD", "DSL", 4, 86.0, 86.0, "MZR-CD 2.0"),
    (MAZDA, r"MZR-CD", "DSL", 4, 86.0, 94.0, "MZR-CD 2.2"),

    # --- Nissan / Infiniti ---
    (NISSAN, r"^HR16DE|^H4M", "ESS", 4, 78.0, 83.6, "HR16DE / H4M 1.6"),
    (NISSAN, r"^HR12DE", "ESS", 3, 78.0, 83.6, "HR12DE 1.2"),
    (NISSAN, r"^HR13DDT", "ESS", 4, 72.2, 81.4, "HR13DDT 1.3 (H5Ht)"),
    (NISSAN, r"^HR10DET", "ESS", 3, 72.2, 81.3, "HR10DET 1.0 (H4Dt)"),
    (NISSAN, r"^MR16DDT", "ESS", 4, 79.7, 81.1, "MR16DDT 1.6"),
    (NISSAN, r"^MR20D", "ESS", 4, 84.0, 90.1, "MR20 2.0"),
    (NISSAN, r"^QR25|^QR-?25", "ESS", 4, 89.0, 100.0, "QR25 2.5"),
    (NISSAN, r"^QR20", "ESS", 4, 89.0, 80.3, "QR20 2.0"),
    (NISSAN, r"^SR20", "ESS", 4, 86.0, 86.0, "SR20 2.0"),
    (NISSAN, r"^VQ35", "ESS", 6, 95.5, 81.4, "VQ35 3.5 V6"),
    (NISSAN, r"^VQ37", "ESS", 6, 95.5, 86.0, "VQ37 3.7 V6"),
    (NISSAN, r"^VQ40", "ESS", 6, 95.5, 92.0, "VQ40 4.0 V6"),
    (NISSAN, r"^VR38", "ESS", 6, 95.5, 88.4, "VR38DETT 3.8 V6"),
    (NISSAN, r"^QG16|^GA16", "ESS", 4, 76.0, 88.0, "QG16 / GA16 1.6"),
    (NISSAN, r"^QG18", "ESS", 4, 80.0, 88.0, "QG18 1.8"),
    (NISSAN, r"^CR14", "ESS", 4, 73.0, 82.8, "CR14 1.4"),
    (NISSAN, r"^CR12", "ESS", 4, 71.0, 78.4, "CR12 1.2"),
    (NISSAN, r"^YD25", "DSL", 4, 89.0, 100.0, "YD25 2.5 dCi"),
    (NISSAN, r"^YD22", "DSL", 4, 86.0, 94.0, "YD22 2.2 dCi"),
    (NISSAN, r"^YS23", "DSL", 4, 85.0, 101.2, "YS23 2.3 dCi"),
    (NISSAN, r"^V9X", "DSL", 6, 84.0, 90.0, "V9X 3.0 dCi V6"),
    (NISSAN, r"^F9Q", "DSL", 4, 80.0, 93.0, "F9Q 1.9 dCi"),
    (NISSAN, r"^R9N", "DSL", 4, 80.0, 87.0, "R9N 1.7 dCi"),

    # --- MINI (avant BMW B38/B48) ---
    (MINI, r"^N14|^N18|TRITEC", "ESS", 4, 77.0, 85.8, "Prince N14 / N18, Tritec 1.6"),

    # --- Suzuki ---
    (SUZUKI, r"K10B", "ESS", 3, 73.0, 79.4, "K10B 1.0"),
    (SUZUKI, r"K10C", "ESS", 3, 73.0, 79.5, "K10C 1.0 Boosterjet"),
    (SUZUKI, r"K12B|K12C|K12-", "ESS", 4, 73.0, 74.2, "K12 1.2"),
    (SUZUKI, r"K14B|K14C|K14D", "ESS", 4, 73.0, 82.0, "K14 1.4"),
    (SUZUKI, r"^M13", "ESS", 4, 78.0, 69.5, "M13 1.3"),
    (SUZUKI, r"^M15", "ESS", 4, 78.0, 78.0, "M15 1.5"),
    (SUZUKI, r"^M16", "ESS", 4, 78.0, 83.0, "M16 1.6"),
    (SUZUKI, r"G13B", "ESS", 4, 74.0, 75.5, "G13B 1.3"),
    (SUZUKI, r"^G16|SUZUKI-G16", "ESS", 4, 75.0, 90.0, "G16 1.6"),
    (SUZUKI, r"^J20", "ESS", 4, 84.0, 90.0, "J20 2.0"),
    (SUZUKI, r"^J24", "ESS", 4, 92.0, 90.0, "J24 2.4"),

    # --- Subaru ---
    (SUBARU, r"EJ-?20", "ESS", 4, 92.0, 75.0, "EJ20 2.0"),
    (SUBARU, r"EJ-?25", "ESS", 4, 99.5, 79.0, "EJ25 2.5"),
    (SUBARU, r"EJ-?22", "ESS", 4, 96.9, 75.0, "EJ22 2.2"),
    (SUBARU, r"EJ-?16", "ESS", 4, 87.9, 65.8, "EJ16 1.6"),
    (SUBARU, r"EJ-?18", "ESS", 4, 87.9, 75.0, "EJ18 1.8"),
    (SUBARU, r"FB-?20", "ESS", 4, 84.0, 90.0, "FB20 2.0"),
    (SUBARU, r"FB-?25", "ESS", 4, 94.0, 90.0, "FB25 2.5"),
    (SUBARU, r"FB-?16|FA-?16", "ESS", 4, 78.8, 82.0, "FB16 / FA16 1.6"),
    (SUBARU, r"FA-?20|EE20", "", 4, 86.0, 86.0, "FA20 / EE20 2.0"),
    (SUBARU, r"FA-?24", "ESS", 4, 94.0, 86.0, "FA24 2.4"),
    (SUBARU, r"EZ-?30", "ESS", 6, 89.2, 80.0, "EZ30 3.0"),
    (SUBARU, r"EZ-?36", "ESS", 6, 92.0, 91.0, "EZ36 3.6"),

    # --- Mitsubishi ---
    (MITSU, r"^4G63", "ESS", 4, 85.0, 88.0, "4G63 2.0"),
    (MITSU, r"^4G64", "ESS", 4, 86.5, 100.0, "4G64 2.4"),
    (MITSU, r"^4B11", "ESS", 4, 86.0, 86.0, "4B11 2.0"),
    (MITSU, r"^4B12|^PHEV-2\.4", "ESS", 4, 88.0, 97.0, "4B12 2.4"),
    (MITSU, r"^4B10", "ESS", 4, 86.0, 77.4, "4B10 1.8"),
    (MITSU, r"^4G15", "ESS", 4, 75.5, 82.0, "4G15 1.5"),
    (MITSU, r"^4G13", "ESS", 4, 71.0, 82.0, "4G13 1.3"),
    (MITSU, r"^4G92", "ESS", 4, 81.0, 77.5, "4G92 1.6"),
    (MITSU, r"^4G93", "ESS", 4, 81.0, 89.0, "4G93 1.8"),
    (MITSU, r"^3A92", "ESS", 3, 75.0, 90.0, "3A92 1.2"),
    (MITSU, r"^4A91", "ESS", 4, 75.0, 84.8, "4A91 1.5"),
    (MITSU, r"^4A92", "ESS", 4, 75.0, 90.0, "4A92 1.6"),
    (MITSU, r"^6G72", "ESS", 6, 91.1, 76.0, "6G72 3.0 V6"),
    (MITSU, r"^4N15", "DSL", 4, 86.0, 105.1, "4N15 2.4 DI-D"),
    (MITSU, r"^4N14", "DSL", 4, 86.0, 97.6, "4N14 2.2 DI-D"),
    (MITSU, r"^4N13", "DSL", 4, 83.0, 83.1, "4N13 1.8 DI-D"),
    (MITSU, r"^4D56", "DSL", 4, 91.1, 95.0, "4D56 2.5"),
    (MITSU, r"^4M41", "DSL", 4, 98.5, 105.0, "4M41 3.2"),

    # --- Jaguar / Land Rover ---
    (JLR, r"INGENIUM|AJ200|AJ300|-P300|-P400", "", 0, 83.0, 92.29, "Ingenium (1.5 / 2.0 / 3.0)"),
    (JLR, r"^AJ133", "ESS", 8, 92.5, 93.0, "AJ133 5.0 V8"),
    (JLR, r"^AJ126", "ESS", 6, 84.5, 89.0, "AJ126 3.0 V6 compresseur"),
    (JLR, r"^AJ-V8", "ESS", 8, 86.0, 90.3, "AJ-V8 4.2"),
    (JLR, r"^AJ-V6", "ESS", 6, 89.0, 79.5, "AJ-V6 3.0"),
    (JLR, r"^AJV6D|DISCOVERY-3\.0-TDI", "DSL", 6, 84.0, 90.0, "AJ-V6D 3.0"),
    (JLR, r"^TDV8", "DSL", 8, 81.0, 88.0, "TDV8 3.6"),
    (JLR, r"^SDV8", "DSL", 8, 84.0, 98.5, "SDV8 4.4"),
    (JLR, r"TD5", "DSL", 5, 84.45, 89.0, "Td5 2.5"),

    # --- Porsche (moteurs à plat 9A1 / 9A2 / 9R1) ---
    (PORSCHE, r"^9A1", "ESS", 6, 102.0, 77.5, "9A1 3.8"),
    (PORSCHE, r"^9A1", "ESS", 6, 97.0, 77.5, "9A1 3.4"),
    (PORSCHE, r"^9A1", "ESS", 6, 89.0, 72.5, "9A1 2.7"),
    (PORSCHE, r"^9A1", "ESS", 6, 89.0, 77.5, "9A1 2.9"),
    (PORSCHE, r"^9A1-4\.0|^9R", "ESS", 6, 102.0, 81.5, "9A1 / 9R1 4.0 (GT3, GT4)"),
    (PORSCHE, r"^9A2", "ESS", 6, 91.0, 76.4, "9A2 3.0 biturbo"),
    (PORSCHE, r"^9A2", "ESS", 6, 102.0, 76.4, "9A2 3.8 Turbo"),
    (PORSCHE, r"^9A2", "ESS", 4, 91.0, 76.4, "9A2 718 2.0"),
    (PORSCHE, r"^9A2", "ESS", 4, 102.0, 76.4, "9A2 718 2.5"),
    # Lot décembre 2026 – sources : fiches techniques Porsche (newsroom / configurateur), Wikipédia
    (PORSCHE, r"^9A1", "ESS", 6, 97.0, 81.5, "9A1 3.6 (997.2 Carrera)"),                 # 3 614 cm³
    (PORSCHE, r"^9A[23]", "ESS", 6, 97.0, 81.0, "9A3 3.6 T-Hybrid (992.2 GTS / Turbo S)"),  # 3 591 cm³
    (PORSCHE, r"^9A3", "ESS", 6, 91.0, 76.4, "9A2 3.0 biturbo (992.2 Carrera)"),          # 2 981 cm³
    (PORSCHE, r"^V6-3\.6-\d", "ESS", 6, 89.0, 96.4, "V6 3.6 atmosphérique (Cayenne)"),   # 3 598 cm³
    (PORSCHE, r"^V6-3\.6TT", "ESS", 6, 96.0, 83.0, "V6 3.6 biturbo (Macan Turbo)"),       # 3 604 cm³
    (PORSCHE, r"^V8-PHEV", "ESS", 8, 86.0, 86.0, "V8 4.0 biturbo hybride (Cayenne / Panamera Turbo E-Hybrid)"),
    (PORSCHE, r"^PANAMERA-EH", "ESS", 6, 84.5, 86.0, "EA839 2.9 V6 biturbo (Panamera E-Hybrid)"),
    (MCLAREN, r"M838T|^V8-P1$", "ESS", 8, 93.0, 69.9, "M838T / M838TQ 3.8"),               # 3 799 cm³
    (MCLAREN, r"M840T|^V8-SENNA$", "ESS", 8, 93.0, 73.5, "M840T 4.0"),                      # 3 994 cm³
    (ASTON, r"^V8-4\.0-TWINTURBO$", "ESS", 8, 83.0, 92.0, "Mercedes-AMG M177 4.0 V8"),    # 3 982 cm³
    (RENAULT, r"^A110-1\.8", "ESS", 4, 79.7, 90.1, "M5P 1.8 TCe (Alpine A110)"),          # 1 798 cm³
    (FIAT, r"FIREFLY", "ESS", 4, 71.2, 92.2, "FireFly T4 1.5"),                              # 1 469 cm³

    # --- GM (Chevrolet, Cadillac, GMC, Buick, Pontiac, Holden) ---
    (GM_US, r"^LS1|^LS6", "ESS", 8, 99.0, 92.0, "LS1 / LS6 5.7"),
    (GM_US, r"^LS2|VORTEC-6\.0|V8-6\.0L-OHV", "ESS", 8, 101.6, 92.0, "LS2 / Vortec 6.0"),
    (GM_US, r"^LS3|^L92|^L99|^LS9|^LSA|^LT1-6\.2|^LT2|^LT4|^L86|^L87|^LT5-6\.2|V8-6\.2L", "ESS", 8, 103.25, 92.0, "LS3 / LT 6.2"),
    (GM_US, r"^LS7|V8-7\.0L-OHV", "ESS", 8, 104.8, 101.6, "LS7 7.0"),
    (GM_US, r"^LT6|^LT7", "ESS", 8, 104.25, 80.0, "LT6 / LT7 5.5 vilebrequin plat"),
    (GM_US, r"^L84|VORTEC-5\.3", "ESS", 8, 96.0, 92.0, "5.3 V8 (L84 / Vortec)"),
    (GM_US, r"^LT1-5\.7|^L98", "ESS", 8, 101.6, 88.4, "Small Block Gen II 5.7"),
    (GM_US, r"GM-3\.6-V6|GM-V6-3\.6|V6-3\.6L-DOHC", "ESS", 6, 94.0, 85.6, "High Feature 3.6 V6"),
    (GM_US, r"GM-2\.0T", "ESS", 4, 86.0, 86.0, "LTG 2.0 turbo"),
    (GM_US, r"GM-1\.5T|VOLT-PHEV-1\.5", "ESS", 4, 74.0, 86.6, "1.5 turbo (LYX)"),
    (GM_US, r"GM-2\.5-", "ESS", 4, 88.0, 101.0, "LCV 2.5"),
    (GM_US, r"GM-2\.7T", "ESS", 4, 92.25, 102.0, "L3B 2.7 turbo"),
    (GM_US, r"DURAMAX-3\.0", "DSL", 6, 84.0, 90.0, "Duramax 3.0 (LM2)"),
    (GM_US, r"DURAMAX-2\.8", "DSL", 4, 94.0, 100.0, "Duramax 2.8 (LWN)"),
    (GM_US, r"ECOTEC-1\.4T", "ESS", 4, 72.5, 82.6, "Ecotec 1.4 turbo"),
    (GM_US, r"ECOTEC-1\.6", "ESS", 4, 79.0, 81.5, "Ecotec 1.6"),
    (GM_US, r"ECOTEC-1\.8", "ESS", 4, 80.5, 88.2, "Ecotec 1.8"),
    (GM_US, r"NORTHSTAR-4\.6", "ESS", 8, 93.0, 84.0, "Northstar 4.6"),

    # --- Chrysler / Dodge / Jeep / RAM ---
    (MOPAR, r"HEMI-5\.7|5\.7-HEMI", "ESS", 8, 99.5, 90.9, "HEMI 5.7"),
    (MOPAR, r"HEMI-6\.1", "ESS", 8, 103.0, 90.9, "HEMI 6.1"),
    (MOPAR, r"HEMI-6\.4|6\.4-HEMI|6\.4 HEMI|V8-6\.4L-HEMI", "ESS", 8, 103.9, 94.6, "HEMI 6.4"),
    (MOPAR, r"HELLCAT|HEMI-6\.2SC|6\.2-HEMI", "ESS", 8, 103.9, 90.9, "HEMI 6.2 compresseur"),
    (MOPAR, r"PENTASTAR|3\.6-PENTASTAR|V6-3\.6L-PENTASTAR|PACIFICA-PHEV-3\.6", "ESS", 6, 96.0, 83.0, "Pentastar 3.6"),
    (MOPAR, r"VIPER", "ESS", 10, 101.6, 98.6, "Viper 8.0"),
    (MOPAR, r"VIPER", "ESS", 10, 102.4, 100.6, "Viper 8.3"),
    (MOPAR, r"VIPER", "ESS", 10, 103.0, 100.6, "Viper 8.4"),
    (MOPAR, r"POWERTECH-4\.7", "ESS", 8, 93.0, 86.5, "PowerTech 4.7"),
    (MOPAR, r"AMC-4\.0|4\.0L POWERTECH", "ESS", 6, 98.4, 86.7, "AMC 4.0"),
    (MOPAR, r"AMC-2\.5", "ESS", 4, 98.4, 81.0, "AMC 2.5"),
    (MOPAR, r"MAGNUM-5\.9|V8 5\.9 MAGNUM|V8-5\.9L-OHV", "ESS", 8, 101.6, 90.9, "Magnum 5.9"),
    (MOPAR, r"MAGNUM-5\.2|V8-5\.2L-OHV", "ESS", 8, 99.3, 84.0, "Magnum 5.2"),
    (MOPAR, r"WORLD|TIGERSHARK", "ESS", 4, 88.0, 97.0, "World / Tigershark 2.4"),
    (MOPAR, r"WORLD", "ESS", 4, 86.0, 86.0, "World 2.0"),
    (MOPAR, r"WORLD", "ESS", 4, 86.0, 77.6, "World 1.8"),
    (MOPAR, r"GME|2\.0 TURBO GME", "ESS", 4, 84.0, 90.0, "GME 2.0 turbo"),
    (MOPAR, r"HURRICANE-3\.0", "ESS", 6, 84.0, 90.0, "Hurricane 3.0"),
    (MOPAR, r"^EGJ", "ESS", 6, 96.0, 81.0, "EGJ 3.5 V6"),
    (MOPAR, r"^EGH", "ESS", 6, 96.0, 87.0, "EGH 3.8 V6"),
    (MOPAR, r"^EGA", "ESS", 6, 93.0, 81.0, "EGA 3.3 V6"),
    (MOPAR, r"^EER", "ESS", 6, 86.0, 78.5, "EER 2.7 V6"),
    (MOPAR, r"^EKG", "ESS", 6, 93.0, 90.8, "EKG 3.7 V6"),
    (MOPAR, r"VM-2\.8|2\.8 CRD|2\.8-CRDI", "DSL", 4, 94.0, 100.0, "VM 2.8 CRD"),

    # --- Ford (suite) ---
    (FORD, r"COYOTE|5\.0-COYOTE", "ESS", 8, 92.2, 92.7, "Coyote 5.0"),
    (FORD, r"2\.7-ECOBOOST|ECOBOOST-2\.7", "ESS", 6, 83.0, 83.0, "2.7 EcoBoost V6"),
    (FORD, r"3\.0-ECOBOOST|ECOBOOST-3\.0", "ESS", 6, 85.3, 86.0, "3.0 EcoBoost V6"),
    (FORD, r"GODZILLA", "ESS", 8, 107.2, 101.1, "Godzilla 7.3"),
    (FORD, r"DURATEC-1\.25", "ESS", 4, 71.9, 76.5, "Duratec (Sigma) 1.25"),
    (FORD, r"DURATEC-HE", "ESS", 4, 83.0, 83.1, "Duratec HE 1.8"),
    (FORD, r"DURATEC-ST", "ESS", 5, 83.0, 93.2, "Duratec ST 2.5 T (5 cyl.)"),
    (FORD, r"DURATEC-V6", "ESS", 6, 81.7, 79.5, "Duratec V6 2.5"),
    (FORD, r"DURATEC-V6", "ESS", 6, 89.0, 79.5, "Duratec V6 3.0"),
    (FORD, r"DURATORQ|PUMA", "DSL", 4, 86.0, 86.0, "Duratorq 2.0"),
    (FORD, r"DURATORQ|PUMA", "DSL", 4, 86.0, 94.6, "Duratorq / Puma 2.2"),
    (FORD, r"DURATORQ|PUMA", "DSL", 4, 89.9, 94.6, "Duratorq / Puma 2.4"),
    (FORD, r"DURATORQ", "DSL", 4, 82.5, 82.0, "Duratorq 1.8"),
    (FORD, r"COSWORTH-YB", "ESS", 4, 90.82, 76.95, "Cosworth YB 2.0"),
    (FORD, r"LION-3\.0", "DSL", 6, 84.0, 90.0, "Lion 3.0 V6"),

    # --- Mercedes-Benz (suite) ---
    (MERCEDES, r"M271", "ESS", 4, 82.0, 85.0, "M271 1.8"),
    (MERCEDES, r"M272", "ESS", 6, 88.0, 68.4, "M272 2.5"),
    (MERCEDES, r"M272", "ESS", 6, 88.0, 82.1, "M272 3.0"),
    (MERCEDES, r"M273|M157", "ESS", 8, 98.0, 90.5, "M273 / M157 5.5"),
    (MERCEDES, r"M156", "ESS", 8, 102.2, 94.6, "M156 6.2"),
    (MERCEDES, r"M278", "ESS", 8, 92.9, 86.0, "M278 4.7"),
    (MERCEDES, r"M113", "ESS", 8, 97.0, 84.0, "M113 5.0"),
    (MERCEDES, r"M112", "ESS", 6, 89.9, 84.0, "M112 3.2"),
    (MERCEDES, r"M270", "ESS", 4, 83.0, 73.7, "M270 1.6"),
    (MERCEDES, r"M270", "ESS", 4, 83.0, 92.0, "M270 2.0"),
    (MERCEDES, r"M282", "ESS", 4, 72.2, 81.4, "M282 1.3"),
    (MERCEDES, r"OM642", "DSL", 6, 83.0, 92.0, "OM642 3.0 V6"),
    (MERCEDES, r"OM656", "DSL", 6, 82.0, 92.3, "OM656 2.9"),
    (MERCEDES, r"OM646", "DSL", 4, 88.0, 88.3, "OM646 2.1"),
    (MERCEDES, r"OM640", "DSL", 4, 83.0, 92.0, "OM640 2.0"),
    (MERCEDES, r"OM608", "DSL", 4, 76.0, 80.5, "OM608 1.5 (K9K)"),

    # --- BMW (suite) ---
    (BMW, r"^N13", "", 4, 77.0, 85.8, "N13 1.6"),
    (BMW, r"^N4[236]", "ESS", 4, 84.0, 90.0, "N42 / N43 / N46 2.0"),
    (BMW, r"^N45", "ESS", 4, 84.0, 72.0, "N45 1.6"),
    (BMW, r"^M43", "ESS", 4, 85.0, 83.5, "M43 1.9"),
    (BMW, r"^N5[13]", "ESS", 6, 85.0, 88.0, "N51 / N53 3.0"),
    (BMW, r"^M5[02]|^M54|^M20", "ESS", 6, 84.0, 75.0, "M50 / M52 / M54 / M20 2.5"),
    (BMW, r"^M5[02]", "ESS", 6, 84.0, 84.0, "M52 2.8"),
    (BMW, r"^S54", "ESS", 6, 87.0, 91.0, "S54 3.2"),
    (BMW, r"^S50", "ESS", 6, 86.4, 91.0, "S50 3.2"),
    (BMW, r"^S65", "ESS", 8, 92.0, 75.2, "S65 4.0 V8"),
    (BMW, r"^S85", "ESS", 10, 92.0, 75.2, "S85 5.0 V10"),
    (BMW, r"^[MN]62", "ESS", 8, 92.0, 82.7, "M62 / N62 4.4"),
    (BMW, r"^S62", "ESS", 8, 94.0, 89.0, "S62 4.9"),
    (BMW, r"^S68", "ESS", 8, 89.0, 88.3, "S68 4.4"),
    (BMW, r"^N74", "ESS", 12, 89.0, 80.0, "N74 6.0 V12"),
    (BMW, r"^M47", "DSL", 4, 84.0, 88.0, "M47 2.0d"),

    # --- Renault (suite) ---
    (RENAULT, r"^F[89]Q|DCI", "DSL", 4, 80.0, 93.0, "F8Q / F9Q 1.9"),
    (RENAULT, r"^G9T", "DSL", 4, 87.0, 92.0, "G9T 2.2 dCi"),
    (RENAULT, r"^G9U", "DSL", 4, 89.0, 99.0, "G9U 2.5 dCi"),
    (RENAULT, r"^M9T", "DSL", 4, 85.0, 101.2, "M9T 2.3 dCi"),
    (RENAULT, r"^R9N", "DSL", 4, 80.0, 87.0, "R9N 1.7 dCi"),
    (RENAULT, r"^M5MT", "ESS", 4, 79.7, 81.1, "M5Mt 1.6 TCe"),
    (RENAULT, r"^M5P", "ESS", 4, 79.7, 90.1, "M5P 1.8 TCe"),
    (RENAULT, r"^H4JT", "ESS", 4, 72.2, 85.1, "H4Jt 1.4 TCe"),
    (RENAULT, r"^L7X", "ESS", 6, 87.0, 82.6, "L7X 3.0 V6"),
    (RENAULT, r"^F4P", "ESS", 4, 82.7, 83.0, "F4P 1.8"),
    (RENAULT, r"^F[37]R", "ESS", 4, 82.7, 93.0, "F3R / F7R 2.0"),
    (RENAULT, r"^K[47]J", "ESS", 4, 79.5, 70.0, "K4J / K7J 1.4"),
    (RENAULT, r"^D[47]F", "ESS", 4, 69.0, 76.8, "D4F / D7F 1.2"),
    (RENAULT, r"^HR16|E-TECH-1\.6", "ESS", 4, 78.0, 83.6, "HR16 / H4M 1.6 E-Tech"),
    (RENAULT, r"^M4R", "ESS", 4, 84.0, 90.1, "M4R 2.0"),

    # --- Stellantis ex-PSA (suite) ---
    (PSA, r"^XU10", "ESS", 4, 86.0, 86.0, "XU10 2.0"),
    (PSA, r"^XU9|^XUD9", "", 4, 83.0, 88.0, "XU9 / XUD9 1.9"),
    (PSA, r"^XU5", "ESS", 4, 83.0, 73.0, "XU5 1.6"),
    (PSA, r"^DW8", "DSL", 4, 82.2, 88.0, "DW8 1.9 D"),
    (PSA, r"^DV4", "DSL", 4, 73.7, 82.0, "DV4 1.4 HDi"),
    (PSA, r"^EP3", "ESS", 4, 77.0, 75.0, "EP3 1.4 VTi"),
    (PSA, r"^EB0", "ESS", 3, 71.0, 84.1, "EB0 1.0"),
    (PSA, r"^EW7", "ESS", 4, 82.7, 81.4, "EW7 1.8"),
    (PSA, r"^EW12", "ESS", 4, 86.0, 96.0, "EW12 2.2"),
    (PSA, r"^ES9", "ESS", 6, 87.0, 82.6, "ES9 3.0 V6"),
    (PSA, r"^TU1", "ESS", 4, 72.0, 69.0, "TU1 1.1"),
    (PSA, r"^TU9", "ESS", 4, 70.0, 62.0, "TU9 1.0"),
    (PSA, r"^DT17", "DSL", 6, 81.0, 88.0, "DT17 2.7 V6 HDi"),
    (PSA, r"^DT20", "DSL", 6, 84.0, 90.0, "DT20 3.0 V6 HDi"),

    # --- Fiat / Alfa Romeo / Lancia (suite) ---
    (FIAT, r"^JTD-1\.9|JTDM-1\.9|JTDM 1\.9|1\.9-TURBODSL", "DSL", 4, 82.0, 90.4, "JTD 1.9"),
    (FIAT, r"^MJ-1\.6|MULTIJET-120|1\.6-MULTIJET", "DSL", 4, 79.5, 80.5, "MultiJet 1.6"),
    (FIAT, r"^MJ-2\.0", "DSL", 4, 83.0, 90.4, "MultiJet 2.0"),
    (FIAT, r"^MJ-2\.4|^JTD-2\.4", "DSL", 5, 82.0, 90.4, "MultiJet / JTD 2.4 (5 cyl.)"),
    (FIAT, r"^JTDM-2\.2", "DSL", 4, 83.0, 99.0, "JTDM 2.2 (Giorgio)"),
    (FIAT, r"^GME", "ESS", 4, 84.0, 90.0, "GME 2.0 turbo"),
    (FIAT, r"^PRATOLA", "ESS", 5, 82.0, 75.65, "Pratola Serra 2.0 (5 cyl.)"),
    (FIAT, r"^BUSSO", "ESS", 6, 93.0, 72.6, "Busso 3.0"),
    (FIAT, r"^BUSSO|V6-BUSSO", "ESS", 6, 88.0, 68.3, "Busso 2.5"),
    (FIAT, r"^BUSSO|V6-3\.2-24V", "ESS", 6, 93.0, 78.0, "Busso 3.2"),
    (FIAT, r"^AR-TS|^JTS-2\.0|^JTS-2\.0", "ESS", 4, 83.0, 91.0, "Twin Spark / JTS 2.0"),
    (FIAT, r"^AR-TS", "ESS", 4, 82.0, 82.7, "Twin Spark 1.8"),
    (FIAT, r"^F136", "ESS", 8, 94.0, 84.5, "F136 4.7 V8"),

    # --- Ferrari / Maserati / Lamborghini ---
    (FERRARI, r"F154", "ESS", 8, 86.5, 82.0, "F154 3.9 V8"),
    (FERRARI, r"F163", "ESS", 6, 88.0, 82.0, "F163 3.0 V6"),
    (FERRARI, r"F140", "ESS", 12, 94.0, 78.0, "F140 6.5 V12"),
    (FERRARI, r"F140", "ESS", 12, 94.0, 75.2, "F140 6.3 V12"),
    (FERRARI, r"F140", "ESS", 12, 92.0, 75.2, "F140 6.0 V12"),
    (FERRARI, r"F131", "ESS", 8, 85.0, 79.0, "F131 3.6 V8"),
    (FERRARI, r"F133", "ESS", 12, 89.0, 77.0, "F133 5.7 V12"),
    (FERRARI, r"F136", "ESS", 8, 92.0, 81.0, "F136 4.3 V8"),
    (FERRARI, r"F136", "ESS", 8, 94.0, 81.0, "F136 4.5 V8"),
    (MASERATI, r"F136", "ESS", 8, 92.0, 79.8, "F136 4.2 V8"),
    (MASERATI, r"F136|4\.7-V8", "ESS", 8, 94.0, 84.5, "F136 4.7 V8"),
    (MASERATI, r"NETTUNO|MC20", "ESS", 6, 88.0, 82.0, "Nettuno 3.0 V6"),
    (MASERATI, r"3\.0-V6-TWINTURBO", "ESS", 6, 86.5, 84.5, "3.0 V6 biturbo (Ghibli, Levante)"),
    (LAMBO, r"V10", "ESS", 10, 84.5, 92.8, "V10 5.2"),
    (LAMBO, r"V10", "ESS", 10, 82.5, 92.8, "V10 5.0 (Gallardo)"),
    (LAMBO, r"V12-6\.5|AVENTADOR|REVUELTO", "ESS", 12, 95.0, 76.4, "V12 6.5"),
    (LAMBO, r"V8-URUS", "ESS", 8, 86.0, 86.0, "4.0 V8 biturbo (Urus)"),

    # --- Hyundai / Kia (suite) ---
    (HYUNDAI, r"LAMBDA", "ESS", 6, 92.0, 83.8, "Lambda 3.3 V6"),
    (HYUNDAI, r"LAMBDA", "ESS", 6, 96.0, 87.0, "Lambda 3.8 V6"),
    (HYUNDAI, r"THETA", "ESS", 4, 88.0, 97.0, "Theta 2.4"),
    (HYUNDAI, r"THETA", "ESS", 4, 86.0, 86.0, "Theta 2.0"),
    (HYUNDAI, r"ALPHA", "ESS", 4, 76.5, 87.0, "Alpha 1.6"),
    (HYUNDAI, r"ALPHA", "ESS", 4, 71.5, 83.5, "Alpha 1.3"),
    (HYUNDAI, r"EPSILON", "ESS", 4, 67.0, 77.0, "Epsilon 1.1"),
    (HYUNDAI, r"DELTA", "ESS", 6, 86.7, 75.0, "Delta 2.7 V6"),

    # --- Honda (suite) ---
    (HONDA, r"^L13", "ESS", 4, 73.0, 80.0, "L13 1.3"),
    (HONDA, r"^L12", "ESS", 4, 73.0, 71.6, "L12 1.2"),
    (HONDA, r"^D15", "ESS", 4, 75.0, 84.5, "D15 1.5"),
    (HONDA, r"^D13", "ESS", 4, 75.0, 76.0, "D13 1.3"),
    (HONDA, r"^D14", "ESS", 4, 75.0, 79.0, "D14 1.4"),
    (HONDA, r"^D17", "ESS", 4, 75.0, 94.4, "D17 1.7"),
    (HONDA, r"^F20B|^F20-", "ESS", 4, 85.0, 88.0, "F20B 2.0"),
    (HONDA, r"^F23", "ESS", 4, 86.0, 97.0, "F23 2.3"),
    (HONDA, r"^B20B", "ESS", 4, 84.0, 89.0, "B20B 2.0"),
    (HONDA, r"^C30", "ESS", 6, 90.0, 78.0, "C30 3.0 V6 (NSX)"),
    (HONDA, r"^C32", "ESS", 6, 93.0, 78.0, "C32 3.2 V6"),
    (HONDA, r"^J30", "ESS", 6, 86.0, 86.0, "J30 3.0 V6"),

    # --- Volvo (suite) ---
    (VOLVO, r"^B5244T", "ESS", 5, 83.0, 90.0, "Modular 2.4 T"),
    (VOLVO, r"^B230", "ESS", 4, 96.0, 80.0, "B230 2.3"),
    (VOLVO, r"^B21", "ESS", 4, 92.0, 80.0, "B21 2.1"),
    (VOLVO, r"^B6294T", "ESS", 6, 83.0, 90.0, "B6294T 2.9 T"),

    # --- Opel / Vauxhall (suite) ---
    (OPEL, r"^Z18XE|^A18XER", "ESS", 4, 80.5, 88.2, "Family 1 1.8"),
    (OPEL, r"^C20NE|^X20XE|^C20XE|^C20LET", "ESS", 4, 86.0, 86.0, "Family 2 2.0"),
    (OPEL, r"^A14XE|^A14NET|^Z14XEP", "ESS", 4, 73.4, 82.6, "Family 0 1.4"),
    (OPEL, r"^Z22SE|^Z22YH", "ESS", 4, 86.0, 94.6, "Ecotec 2.2"),
    (OPEL, r"^Y17DT|CDTI-1\.7|^Z17DT|^A17DT", "DSL", 4, 79.0, 86.0, "1.7 CDTI (Isuzu)"),
    (OPEL, r"^Z19DT|CDTI-1\.9", "DSL", 4, 82.0, 90.4, "1.9 CDTI (Fiat JTD)"),
    (OPEL, r"^Z13DT|^A13DT|CDTI-1\.3", "DSL", 4, 69.6, 82.0, "1.3 CDTI (MultiJet)"),

    # --- Série 3 : Ford ---
    (FORDX, r"^MODULAR", "ESS", 8, 90.2, 90.0, "Modular 4.6"),
    (FORDX, r"^MODULAR", "ESS", 8, 90.2, 105.8, "Modular 5.4"),
    (FORDX, r"ECOBOOST", "ESS", 3, 71.9, 82.0, "EcoBoost 1.0 (Fox)"),
    (FORDX, r"ECOBOOST", "ESS", 4, 79.0, 76.4, "EcoBoost 1.5"),
    (FORDX, r"ECOBOOST", "ESS", 4, 79.0, 81.4, "EcoBoost 1.6"),
    (FORDX, r"ECOBOOST", "ESS", 4, 87.5, 83.1, "EcoBoost 2.0"),
    (FORDX, r"ECOBOOST", "ESS", 4, 87.5, 94.0, "EcoBoost 2.3"),
    (FORDX, r"ECOBOOST", "ESS", 6, 83.0, 83.0, "2.7 EcoBoost V6"),
    (FORDX, r"ECOBOOST", "ESS", 6, 85.3, 86.0, "3.0 EcoBoost V6"),
    (FORDX, r"ECOBOOST", "ESS", 6, 92.5, 86.7, "3.5 EcoBoost V6"),
    (FORDX, r"^SIGMA", "ESS", 4, 71.9, 76.5, "Sigma 1.25"),
    (FORDX, r"^SIGMA", "ESS", 4, 76.0, 76.5, "Sigma 1.4"),
    (FORDX, r"^SIGMA", "ESS", 4, 79.0, 81.4, "Sigma 1.6"),
    (FORDX, r"^CYCLONE", "ESS", 6, 92.5, 86.7, "Cyclone 3.5"),
    (FORDX, r"^CYCLONE", "ESS", 6, 95.5, 86.7, "Cyclone 3.7"),
    (FORDX, r"^CVH", "ESS", 4, 79.96, 64.52, "CVH 1.3"),
    (FORDX, r"^CVH", "ESS", 4, 77.24, 74.3, "CVH 1.4"),
    (FORDX, r"^CVH", "ESS", 4, 79.96, 79.52, "CVH 1.6"),
    (FORDX, r"^CVH", "ESS", 4, 82.0, 88.0, "CVH 1.9"),
    (FORDX, r"^DW10", "DSL", 4, 85.0, 88.0, "DW10 2.0 TDCi"),

    # --- Série 3 : BMW ---
    (BMW, r"^M10", "ESS", 4, 82.0, 71.0, "M10 1.5"),
    (BMW, r"^M10", "ESS", 4, 84.0, 71.0, "M10 1.6"),
    (BMW, r"^M10", "ESS", 4, 89.0, 71.0, "M10 1.8"),
    (BMW, r"^M10", "ESS", 4, 89.0, 80.0, "M10 2.0"),
    (BMW, r"^M30", "ESS", 6, 86.0, 71.6, "M30 2.5"),
    (BMW, r"^M30", "ESS", 6, 86.0, 80.0, "M30 2.8"),
    (BMW, r"^M30", "ESS", 6, 89.0, 80.0, "M30 3.0"),
    (BMW, r"^M30", "ESS", 6, 89.0, 86.0, "M30 3.2"),
    (BMW, r"^M30", "ESS", 6, 92.0, 86.0, "M30 3.4"),
    (BMW, r"^M20", "ESS", 6, 80.0, 66.0, "M20 2.0"),
    (BMW, r"^M20", "ESS", 6, 80.0, 76.8, "M20 2.3"),
    (BMW, r"^N52", "ESS", 6, 82.0, 78.8, "N52 2.5"),
    (BMW, r"^N52", "ESS", 6, 85.0, 88.0, "N52 3.0"),
    (BMW, r"^N1[68]", "ESS", 4, 77.0, 85.8, "N16 / N18 1.6"),
    (BMW, r"^M44", "ESS", 4, 85.0, 83.5, "M44 1.9"),

    # --- Série 3 : GM ---
    (GMX, r"^SBC", "ESS", 8, 94.9, 76.2, "Small Block 265 (4.3)"),
    (GMX, r"^SBC", "ESS", 8, 98.4, 76.2, "Small Block 283 (4.6)"),
    (GMX, r"^SBC", "ESS", 8, 95.0, 88.4, "Small Block 305 (5.0)"),
    (GMX, r"^SBC", "ESS", 8, 101.6, 82.6, "Small Block 327 (5.4)"),
    (GMX, r"^SBC", "ESS", 8, 101.6, 88.4, "Small Block 350 (5.7)"),
    (GMX, r"^SBC", "ESS", 8, 104.8, 95.25, "Small Block 400 (6.6)"),
    (GMX, r"^BBC", "ESS", 8, 107.95, 95.25, "Big Block 427 (7.0)"),
    (GMX, r"^BBC", "ESS", 8, 107.95, 101.6, "Big Block 454 (7.4)"),
    (GMX, r"^LMG|^GM-5\.3-V8", "ESS", 8, 96.0, 92.0, "Vortec 5.3"),
    (GMX, r"^VCDI", "DSL", 4, 69.6, 82.0, "VCDi 1.3 (MultiJet)"),
    (GMX, r"^VCDI", "DSL", 4, 79.0, 86.0, "VCDi 1.7 (Isuzu)"),
    (GMX, r"^VCDI", "DSL", 4, 83.0, 92.0, "VCDi 2.0 (Z20S)"),
    (GMX, r"^VCDI", "DSL", 4, 86.0, 96.0, "VCDi 2.2 (Z22D1)"),
    (GMX, r"^GM-3800|^BUICK-(V6-)?3\.8|^GM-3\.8", "ESS", 6, 96.5, 86.4, "Buick 3800 / 231 (3.8 V6)"),
    (GMX, r"^BUICK-V6-4\.1", "ESS", 6, 98.0, 86.4, "Buick 252 (4.1 V6)"),
    (GMX, r"^BUICK-V6-3\.7", "ESS", 6, 95.25, 86.4, "Buick 225 (3.7 V6)"),
    (GMX, r"^BUICK-215", "ESS", 8, 88.9, 71.1, "Buick 215 (3.5 V8)"),
    (GMX, r"^GM-3\.[1459]-", "ESS", 6, 89.0, 84.0, "60° V6 3.1"),
    (GMX, r"^GM-3\.[1459]-", "ESS", 6, 92.0, 84.0, "60° V6 3.4"),
    (GMX, r"^GM-3\.[1459]-", "ESS", 6, 94.0, 84.0, "60° V6 3.5"),
    (GMX, r"^GM-3\.[1459]-", "ESS", 6, 99.0, 84.0, "60° V6 3.9"),
    (GMX, r"^GM-3\.6-", "ESS", 6, 94.0, 85.6, "High Feature 3.6 V6"),
    (GMX, r"QUAD4", "ESS", 4, 92.0, 85.0, "Quad 4 2.3"),
    (GMX, r"^GM-2\.4-", "ESS", 4, 88.0, 98.0, "Ecotec 2.4 (LAF)"),
    (GMX, r"^GM-4\.2-I6", "ESS", 6, 93.0, 102.0, "Atlas 4.2 (LL8)"),
    (GMX, r"^GM-4\.6-V8", "ESS", 8, 93.0, 84.0, "Northstar 4.6"),
    (GMX, r"^GM-1\.4T", "ESS", 4, 72.5, 82.6, "Ecotec 1.4 turbo"),
    (GMX, r"^GM-1\.6T", "ESS", 4, 79.0, 81.5, "Ecotec 1.6 turbo"),

    # --- Série 3 : Porsche ---
    (PORSCHE, r"^MEZGER", "ESS", 6, 100.0, 76.4, "Mezger 3.6"),
    (PORSCHE, r"^MEZGER", "ESS", 6, 102.7, 76.4, "Mezger 3.8"),
    (PORSCHE, r"^MEZGER", "ESS", 6, 102.7, 80.4, "Mezger 4.0"),
    (PORSCHE, r"^M48", "ESS", 8, 93.0, 83.0, "M48 4.5"),
    (PORSCHE, r"^M48", "ESS", 8, 96.0, 83.0, "M48 4.8"),
    (PORSCHE, r"^M64", "ESS", 6, 100.0, 76.4, "M64 3.6"),
    (PORSCHE, r"^M64", "ESS", 6, 102.0, 76.4, "M64 3.8"),
    (PORSCHE, r"^M44", "ESS", 4, 100.0, 78.9, "M44 2.5 (944)"),
    (PORSCHE, r"^M44", "ESS", 4, 104.0, 78.9, "M44 2.7 (944)"),
    (PORSCHE, r"^M44", "ESS", 4, 104.0, 88.0, "M44 3.0 (944 S2)"),

    # --- Série 3 : VW / Audi / Bentley ---
    (VAG, r"^R5", "DSL", 5, 81.0, 95.5, "R5 2.5 TDI"),
    (VAG, r"^R5", "DSL", 5, 79.5, 95.5, "R5 2.4 D"),
    (VAG, r"^R5", "ESS", 5, 81.0, 95.5, "R5 2.5 (AAF)"),
    (VAG, r"^R5", "ESS", 5, 79.5, 77.4, "R5 1.9"),
    (VAG | MERCEDES, r"^VR6", "ESS", 6, 81.0, 90.3, "VR6 2.8"),
    (VAG, r"^VR6", "ESS", 6, 84.0, 95.9, "VR6 3.2"),
    (VAG, r"^VR6", "ESS", 6, 89.0, 96.4, "VR6 3.6"),
    (VAG, r"^EA827", "DSL", 4, 76.5, 80.0, "EA827 1.5 D"),
    (VAG, r"^EA827", "DSL", 4, 76.5, 86.4, "EA827 1.6 D / TD"),
    (VAG, r"^EA827", "DSL", 4, 79.5, 86.4, "EA827 1.7 D"),
    (VAG, r"^EA827", "DSL", 4, 79.5, 95.5, "EA827 1.9 D / TD"),
    (VAG, r"^EA827", "ESS", 4, 75.0, 72.0, "EA827 1.3"),
    (VAG, r"^EA827", "ESS", 4, 79.5, 73.4, "EA827 1.5"),
    (VAG, r"^W12", "ESS", 12, 84.0, 90.2, "W12 6.0"),
    (VAG, r"^W12", "ESS", 12, 86.0, 90.2, "W12 6.3"),
    ({"audi", "audi rs"}, r"^V8-", "ESS", 8, 81.0, 86.4, "Audi V8 3.6"),
    ({"audi", "audi rs"}, r"^V8-", "ESS", 8, 84.5, 82.4, "Audi V8 3.7"),
    ({"audi", "audi rs"}, r"^V8-4\.2(?!FSI)", "ESS", 8, 84.5, 93.0, "Audi V8 4.2 40V"),
    ({"audi", "audi rs"}, r"^V8-4\.2FSI", "ESS", 8, 84.5, 92.8, "Audi V8 4.2 FSI"),
    (VAG, r"^V8-", "DSL", 8, 83.0, 91.4, "V8 4.0 TDI"),
    (VAG, r"^V8-", "DSL", 8, 83.0, 95.5, "V8 4.2 TDI"),
    ({"bentley", "audi", "audi rs"}, r"^V8-4\.0", "ESS", 8, 86.0, 86.0, "V8 4.0 TFSI (EA825)"),
    ({"audi", "audi rs"}, r"^AUDI-2\.[123]|5C-2\.1", "ESS", 5, 79.5, 86.4, "Audi 5 cyl. 2.1"),
    ({"audi", "audi rs"}, r"^AUDI-2\.[123]", "ESS", 5, 82.5, 86.4, "Audi 5 cyl. 2.3"),
    (BENTLEY_RR, r"^L410", "ESS", 8, 104.14, 91.44, "L410 6.2"),
    (BENTLEY_RR, r"^L410", "ESS", 8, 104.14, 99.06, "L410 6.75"),

    # --- Série 3 : Mercedes ---
    (MERCEDES | ASTON, r"M176|M177", "ESS", 8, 83.0, 92.0, "M176 / M177 4.0"),
    (MERCEDES, r"^M254", "ESS", 4, 80.4, 73.7, "M254 1.5"),
    (MERCEDES, r"^M254", "ESS", 4, 83.0, 92.0, "M254 2.0"),
    (MERCEDES, r"^M111", "ESS", 4, 85.3, 78.7, "M111 1.8"),
    (MERCEDES, r"^M111", "ESS", 4, 89.9, 78.7, "M111 2.0"),
    (MERCEDES, r"^M111", "ESS", 4, 90.9, 84.0, "M111 2.2"),
    (MERCEDES, r"^M111", "ESS", 4, 90.9, 88.4, "M111 2.3"),
    (MERCEDES, r"^M102", "ESS", 4, 89.0, 72.8, "M102 1.8"),
    (MERCEDES, r"^M102", "ESS", 4, 89.0, 80.25, "M102 2.0"),
    (MERCEDES, r"^M102", "ESS", 4, 95.5, 80.25, "M102 2.3"),
    (MERCEDES, r"^M102", "ESS", 4, 95.5, 87.2, "M102 2.5-16"),
    (MERCEDES, r"^M104", "ESS", 6, 89.9, 73.5, "M104 2.8"),
    (MERCEDES, r"^M104", "ESS", 6, 88.5, 80.2, "M104 3.0"),
    (MERCEDES, r"^M104", "ESS", 6, 89.9, 84.0, "M104 3.2"),
    (MERCEDES, r"^M104", "ESS", 6, 91.0, 92.4, "M104 3.6 AMG"),
    (MERCEDES, r"^M276", "ESS", 6, 88.0, 82.1, "M276 3.0"),
    (MERCEDES, r"^M276", "ESS", 6, 93.0, 86.0, "M276 3.5"),
    (MERCEDES, r"^M103", "ESS", 6, 82.9, 80.25, "M103 2.6"),
    (MERCEDES, r"^M103", "ESS", 6, 88.5, 80.25, "M103 3.0"),
    (MERCEDES, r"^M110", "ESS", 6, 86.0, 78.8, "M110 2.8"),
    (MERCEDES, r"^OM611", "DSL", 4, 88.0, 88.4, "OM611 2.2"),
    (MERCEDES, r"^OM602", "DSL", 5, 87.0, 84.0, "OM602 2.5"),
    (MERCEDES, r"^OM602", "DSL", 5, 89.0, 92.4, "OM602 2.9"),
    (MERCEDES, r"^OM617", "DSL", 5, 90.9, 92.4, "OM617 3.0"),

    # --- Série 3 : Toyota / Lexus ---
    (TOYOTA, r"^1MZ", "ESS", 6, 87.5, 83.0, "1MZ 3.0 V6"),
    (TOYOTA, r"^3MZ", "ESS", 6, 92.0, 83.0, "3MZ 3.3 V6"),
    (TOYOTA, r"^5VZ", "ESS", 6, 93.5, 82.0, "5VZ 3.4 V6"),
    (TOYOTA, r"^2UR", "ESS", 8, 94.0, 89.5, "2UR 5.0 V8"),
    (TOYOTA, r"^1UR", "ESS", 8, 94.0, 83.0, "1UR 4.6 V8"),
    (TOYOTA, r"^1UZ", "ESS", 8, 87.5, 82.5, "1UZ 4.0 V8"),
    (TOYOTA, r"^3UZ", "ESS", 8, 91.0, 82.5, "3UZ 4.3 V8"),
    (TOYOTA, r"^V35A", "ESS", 6, 85.5, 100.0, "V35A 3.4 V6 biturbo"),
    (TOYOTA, r"^T24A", "ESS", 4, 87.5, 99.5, "T24A 2.4 turbo"),
    (TOYOTA, r"^M15A", "ESS", 3, 80.5, 97.6, "M15A 1.5"),
    (TOYOTA, r"^1AR", "ESS", 4, 89.9, 104.9, "1AR 2.7"),

    # --- Série 3 : Hyundai / Kia ---
    (HYUNDAI, r"^SMARTSTREAM-1\.6T", "ESS", 4, 75.6, 89.0, "Smartstream G1.6 T-GDi"),
    (HYUNDAI, r"^SMARTSTREAM-2\.5T", "ESS", 4, 88.5, 101.5, "Smartstream G2.5 T-GDi"),
    (HYUNDAI, r"^SMARTSTREAM-3\.5TT", "ESS", 6, 92.0, 87.0, "Smartstream G3.5 T-GDi"),
    (HYUNDAI, r"^KAPPA", "ESS", 4, 72.0, 97.0, "Kappa 1.6 GDi"),
    (HYUNDAI, r"^U3?-", "DSL", 3, 75.0, 84.5, "U 1.1 CRDi"),
    (HYUNDAI, r"^U3?-", "DSL", 4, 75.0, 79.0, "U 1.4 CRDi"),
    (HYUNDAI, r"^U3?-", "DSL", 4, 75.0, 84.5, "U 1.5 CRDi"),
    (HYUNDAI, r"^U3?-", "DSL", 4, 77.2, 84.5, "U 1.6 CRDi"),
    (HYUNDAI, r"^U3?-", "DSL", 4, 77.2, 90.0, "U 1.7 CRDi"),
    (HYUNDAI, r"^R-2\.0CRDI", "DSL", 4, 84.0, 90.0, "R 2.0 CRDi"),
    (HYUNDAI, r"^EPSILON", "ESS", 4, 66.0, 73.0, "Epsilon 1.0"),
    (HYUNDAI, r"^DELTA", "ESS", 6, 84.0, 75.0, "Delta 2.5 V6"),

    # --- Série 3 : Isuzu ---
    (ISUZU, r"^4JJ1", "DSL", 4, 95.4, 104.9, "4JJ1 3.0"),
    (ISUZU, r"^4JB1", "DSL", 4, 93.0, 102.0, "4JB1 2.8"),
    (ISUZU, r"^4JA1", "DSL", 4, 93.0, 92.0, "4JA1 2.5"),
    (ISUZU, r"^4JK1", "DSL", 4, 95.4, 87.4, "4JK1 2.5"),
    (ISUZU, r"^RZ4E", "DSL", 4, 80.0, 94.4, "RZ4E 1.9"),
    (ISUZU, r"^6VD1", "ESS", 6, 93.4, 77.0, "6VD1 3.2 V6"),
    (ISUZU, r"^6VE1", "ESS", 6, 93.4, 85.0, "6VE1 3.5 V6"),

    # --- Série 3 : Nissan ---
    (NISSAN, r"^RB26", "ESS", 6, 86.0, 73.7, "RB26DETT 2.6"),
    (NISSAN, r"^VK56", "ESS", 8, 98.0, 92.0, "VK56 5.6 V8"),

    # --- Série 3 : Aston Martin ---
    (ASTON, r"^AM-V12|^V12", "ESS", 12, 89.0, 79.0, "AM V12 5.9"),
    (ASTON, r"^AM-V12|^V12", "ESS", 12, 89.0, 69.7, "AM V12 5.2 biturbo"),
    (ASTON, r"^AM-V8|^V8-4\.3", "ESS", 8, 89.0, 86.0, "AM V8 4.3"),
    (ASTON, r"^AM-V8", "ESS", 8, 91.0, 91.0, "AM V8 4.7"),
    (ASTON, r"^AM-V8", "ESS", 8, 100.0, 85.0, "Marek V8 5.3"),
    (ASTON, r"^MAREK|^DB4", "ESS", 6, 92.0, 92.0, "Marek 6 cyl. 3.7"),
    (ASTON, r"^MAREK|^DB5", "ESS", 6, 96.0, 92.0, "Marek 6 cyl. 4.0"),

    # --- Série 3 : Jaguar ---
    (JLR, r"^AJ26", "ESS", 8, 86.0, 70.0, "AJ26 3.2"),
    (JLR, r"^AJ26", "ESS", 8, 86.0, 86.0, "AJ26 4.0"),
    (JLR, r"^AJ-V8", "ESS", 8, 86.0, 90.3, "AJ-V8 4.2"),
    (JLR, r"^AJ-V8", "ESS", 8, 88.0, 90.3, "AJ-V8 4.4"),
    (JLR, r"^AJ-V8", "ESS", 8, 92.5, 93.0, "AJ-V8 5.0"),
    (JLR, r"^AJ-V6", "ESS", 6, 81.6, 79.5, "AJ-V6 2.5"),
    (JLR, r"^AJ16|^AJ6", "ESS", 6, 91.0, 74.8, "AJ6 2.9"),
    (JLR, r"^AJ16|^AJ6", "ESS", 6, 91.0, 83.0, "AJ6 / AJ16 3.2"),
    (JLR, r"^AJ16|^AJ6", "ESS", 6, 91.0, 92.0, "AJ6 3.6"),
    (JLR, r"^AJ16|^AJ6", "ESS", 6, 91.0, 102.0, "AJ6 / AJ16 4.0"),
    (JLR, r"^XK", "ESS", 6, 83.0, 76.5, "XK 2.4"),
    (JLR, r"^XK", "ESS", 6, 83.0, 86.0, "XK 2.8"),
    (JLR, r"^XK", "ESS", 6, 83.0, 106.0, "XK 3.4"),
    (JLR, r"^XK", "ESS", 6, 87.0, 106.0, "XK 3.8"),
    (JLR, r"^XK", "ESS", 6, 92.07, 106.0, "XK 4.2"),
    (JLR, r"^V12", "ESS", 12, 90.0, 70.0, "Jaguar V12 5.3"),
    (JLR, r"^V12", "ESS", 12, 90.0, 78.5, "Jaguar V12 6.0"),

    # --- Série 3 : Opel / Daewoo ---
    (OPEL, r"^FAM2", "ESS", 4, 79.0, 81.5, "Family 2 1.6"),
    (OPEL, r"^FAM2", "ESS", 4, 84.8, 79.5, "Family 2 1.8"),
    (OPEL | DAEWOO, r"^FAM2", "ESS", 4, 86.0, 86.0, "Family 2 2.0"),
    (OPEL | DAEWOO, r"^FAM2", "ESS", 4, 86.0, 94.6, "Family 2 2.2"),
    (OPEL, r"^FAM0", "ESS", 3, 72.5, 78.6, "Family 0 1.0"),
    (OPEL, r"^FAM0", "ESS", 4, 72.5, 72.6, "Family 0 1.2"),
    (OPEL, r"^FAM0", "ESS", 4, 77.6, 73.4, "Family 0 1.4"),
    (OPEL, r"^Z28NET", "ESS", 6, 89.0, 74.8, "Z28NET 2.8 V6 turbo"),

    # --- Série 3 : Fiat / Lancia / Alfa ---
    (FIAT, r"^FTC", "ESS", 4, 80.0, 71.5, "Bialbero 1.4"),
    (FIAT, r"^FTC", "ESS", 4, 84.0, 71.5, "Bialbero 1.6"),
    (FIAT, r"^FTC", "ESS", 4, 84.0, 79.2, "Bialbero 1.8"),
    (FIAT, r"^FTC", "ESS", 4, 84.0, 90.0, "Bialbero 2.0"),
    (FIAT, r"^FIRE", "ESS", 4, 70.0, 64.9, "FIRE 1.0"),
    (FIAT, r"^FIRE", "ESS", 4, 70.0, 72.0, "FIRE 1.1"),
    (FIAT, r"^EB2", "ESS", 3, 75.0, 90.5, "PureTech EB2 1.2"),
    (FIAT, r"^TBI", "ESS", 4, 83.0, 80.5, "1750 TBi"),

    # --- Série 3 : PSA / Renault / PRV ---
    (PSA, r"^XUD7", "DSL", 4, 80.0, 88.0, "XUD7 1.8 D"),
    (PSA, r"^XU7", "ESS", 4, 83.0, 81.4, "XU7 1.8"),
    (PRVG, r"^PRV", "ESS", 6, 91.0, 63.0, "PRV 2.5 turbo"),
    (PRVG, r"^PRV", "ESS", 6, 88.0, 73.0, "PRV 2.7"),
    (PRVG, r"^PRV", "ESS", 6, 91.0, 73.0, "PRV 2.85"),
    (PRVG, r"^PRV", "ESS", 6, 93.0, 73.0, "PRV 3.0"),
    (RENAULT, r"^J7T", "ESS", 4, 88.0, 89.0, "J7T 2.2"),
    (RENAULT, r"^HR12", "", 3, 78.0, 83.6, "HR12 1.2"),

    # --- Série 3 : Chrysler / Dodge / VM ---
    (MOPAR, r"^K-", "ESS", 4, 87.5, 92.0, "K 2.2"),
    (MOPAR, r"^K-", "ESS", 4, 87.5, 104.0, "K 2.5"),
    (MOPAR, r"^NEON", "ESS", 4, 77.0, 85.8, "Tritec 1.6"),
    (MOPAR, r"^NEON", "ESS", 4, 87.5, 83.0, "Neon 2.0"),
    (MOPAR, r"^NEON", "ESS", 4, 87.5, 101.0, "Neon 2.4"),
    (MOPAR | {"plymouth"}, r"^LA-", "ESS", 8, 92.2, 84.1, "LA 273 (4.5)"),
    (MOPAR | {"plymouth"}, r"^LA-", "ESS", 8, 99.3, 84.1, "LA 318 (5.2)"),
    (MOPAR | {"plymouth"}, r"^LA-", "ESS", 8, 102.6, 84.1, "LA 340 (5.6)"),
    (MOPAR | {"plymouth"}, r"^LA-", "ESS", 8, 101.6, 90.9, "LA 360 (5.9)"),
    (MOPAR | {"plymouth"}, r"^RB-", "ESS", 8, 106.2, 95.3, "RB 413 (6.8)"),
    (MOPAR | {"plymouth"}, r"^RB-", "ESS", 8, 109.7, 95.3, "RB 440 (7.2)"),
    (MOPAR | {"plymouth"}, r"^B-6", "ESS", 8, 108.0, 85.9, "B 383 (6.3)"),
    (MOPAR | {"plymouth"}, r"^B-6", "ESS", 8, 110.3, 85.9, "B 400 (6.6)"),
    (VMG, r"^VM-", "DSL", 6, 83.0, 92.0, "VM A630 3.0 V6"),
    (VMG, r"^VM-", "DSL", 4, 92.0, 94.0, "VM 2.5"),
    (VMG, r"^VM-", "DSL", 4, 92.0, 90.0, "VM 2.4"),

    # --- Série 3 : Rover / MG / Land Rover ---
    (ROVERG, r"V8", "ESS", 8, 88.9, 71.1, "Rover V8 3.5"),
    (ROVERG, r"V8", "ESS", 8, 94.0, 71.1, "Rover V8 3.9 / 4.0"),
    (ROVERG, r"V8", "ESS", 8, 94.0, 77.0, "Rover V8 4.2"),
    (ROVERG, r"V8(?!.*TUSCAN)", "ESS", 8, 94.0, 82.0, "Rover V8 4.6"),
    (ROVERG, r"-K-|^K-SERI", "ESS", 4, 75.0, 79.0, "K-Series 1.4"),
    (ROVERG, r"-K-|^K-SERI", "ESS", 4, 80.0, 79.0, "K-Series 1.6"),
    (ROVERG, r"-K-|^K-SERI", "ESS", 4, 80.0, 89.3, "K-Series 1.8"),
    (ROVERG, r"KV6", "ESS", 6, 80.0, 82.8, "KV6 2.5"),
    (ROVERG, r"-[TM]16-", "ESS", 4, 84.5, 89.0, "M16 / T16 2.0"),
    (ROVERG | HONDA, r"ROVER-L-", "DSL", 4, 84.5, 88.9, "L-Series 2.0 D"),

    # --- Série 3 : Volvo / Honda / Mazda ---
    (VOLVO, r"^B5252S", "ESS", 5, 83.0, 90.0, "B5252S 2.5"),
    (VOLVO, r"^B5202S", "ESS", 5, 81.0, 77.0, "B5202S 2.0"),
    (VOLVO, r"^D5204T", "DSL", 5, 81.0, 77.0, "D5204T 2.0"),
    (VOLVO, r"^B4164S", "ESS", 4, 79.0, 81.4, "B4164S 1.6 (Sigma)"),
    (VOLVO, r"^B16", "ESS", 4, 79.37, 80.0, "B16 1.6"),
    (VOLVO, r"^B18", "ESS", 4, 84.14, 80.0, "B18 1.8"),
    (VOLVO, r"^B19|^B20", "ESS", 4, 88.9, 80.0, "B19 / B20 2.0"),
    (VOLVO, r"^B30", "ESS", 6, 88.9, 80.0, "B30 3.0"),
    (HONDA, r"^C35", "ESS", 6, 89.0, 93.0, "C35 3.5 V6"),
    (MAZDA, r"^SKY-X", "ESS", 4, 83.5, 91.2, "Skyactiv-X 2.0"),
    (MAZDA, r"^SKY-PHEV-2\.5", "ESS", 4, 89.0, 100.0, "Skyactiv-G 2.5"),

    # --- Série 4 : Alfa / Fiat / Lancia ---
    (FIAT, r"BOXER", "ESS", 4, 80.0, 59.0, "Alfa boxer 1.2"),
    (FIAT, r"BOXER", "ESS", 4, 80.0, 64.0, "Alfa boxer 1.3"),
    (FIAT, r"BOXER", "ESS", 4, 84.0, 67.2, "Alfa boxer 1.5"),
    (FIAT, r"BOXER", "ESS", 4, 87.0, 72.0, "Alfa boxer 1.7"),
    (FIAT, r"^TS16", "ESS", 4, 82.0, 67.4, "Twin Spark 16V 1.4"),
    (FIAT, r"^TS16", "ESS", 4, 82.0, 75.65, "Twin Spark 16V 1.6"),
    (FIAT, r"^TS16", "ESS", 4, 82.0, 82.7, "Twin Spark 16V 1.8"),
    (FIAT, r"^TS16", "ESS", 4, 83.0, 91.0, "Twin Spark 16V 2.0"),
    (FIAT, r"^V6-2\.9BT|^V6-2\.9-BITURBO|^V6-3\.0TT", "ESS", 6, 86.5, 82.0, "690T 2.9 V6 biturbo"),
    (FIAT, r"^F128", "ESS", 4, 80.0, 55.5, "Fiat 128 1.1"),
    (FIAT, r"^F128", "ESS", 4, 86.4, 55.5, "Fiat 128 1.3"),
    (FIAT, r"^F100", "ESS", 4, 65.0, 68.0, "Fiat 100 0.9"),
    (FIAT, r"^F100", "ESS", 4, 76.0, 57.8, "Fiat 100 1.05"),
    (FIAT, r"^F2-", "ESS", 2, 67.4, 70.0, "Fiat 500 0.5"),
    (FIAT, r"^F2-", "ESS", 2, 73.5, 71.0, "Fiat 500 0.6"),
    (FIAT, r"^TD-", "DSL", 4, 82.0, 90.0, "Fiat 1.9 TD"),
    (FIAT, r"^TD-", "DSL", 4, 93.0, 92.0, "Fiat 2.5 TD (Sofim)"),
    (FIAT, r"^TWINCAM|^FIATTC", "ESS", 4, 84.0, 71.5, "Bialbero 1.6"),
    (FIAT, r"^TWINCAM|^FIATTC", "ESS", 4, 84.0, 79.2, "Bialbero 1.8"),
    (FIAT, r"^TWINCAM|^FIATTC", "ESS", 4, 84.0, 90.0, "Bialbero 2.0"),

    # --- Série 4 : Ferrari (historiques et récents) ---
    (FERRARI, r"F154", "ESS", 8, 88.0, 82.0, "F154 4.0 V8"),
    (FERRARI, r"F136", "ESS", 8, 92.0, 79.8, "F136 4.2 V8"),
    (FERRARI, r"F136", "ESS", 8, 94.0, 84.5, "F136 4.7 V8"),
    (FERRARI, r"^V12|COLOMBO", "ESS", 12, 60.0, 58.8, "Colombo 2.0 (166)"),
    (FERRARI, r"^V12|COLOMBO", "ESS", 12, 68.0, 58.8, "Colombo 2.6 (212)"),
    (FERRARI, r"^V12|COLOMBO", "ESS", 12, 73.0, 58.8, "Colombo 3.0 (250)"),
    (FERRARI, r"^V12|COLOMBO", "ESS", 12, 77.0, 58.8, "Colombo 3.3 (275)"),
    (FERRARI, r"^V12|COLOMBO", "ESS", 12, 77.0, 71.0, "Colombo 4.0 (330)"),
    (FERRARI, r"^V12|COLOMBO|^B12", "ESS", 12, 81.0, 71.0, "Colombo 4.4 (365)"),
    (FERRARI, r"^B12|^V12", "ESS", 12, 82.0, 78.0, "Boxer 4.9 (Testarossa / 412)"),
    (FERRARI, r"^LAMPREDI", "ESS", 12, 80.0, 68.0, "Lampredi 4.1"),
    (FERRARI, r"^LAMPREDI", "ESS", 12, 80.0, 74.5, "Lampredi 4.5"),
    (FERRARI, r"^DINO", "ESS", 6, 92.5, 60.0, "Dino 2.4 V6"),
    (FERRARI, r"^V8-", "ESS", 8, 66.8, 71.0, "V8 2.0 (208)"),
    (FERRARI, r"^V8-", "ESS", 8, 81.0, 71.0, "V8 3.0 (308)"),
    (FERRARI, r"^V8-", "ESS", 8, 83.0, 73.6, "V8 3.2 (328)"),
    (FERRARI, r"^V8-", "ESS", 8, 85.0, 75.0, "V8 3.4 (348)"),
    (FERRARI, r"^V8T", "ESS", 8, 66.8, 71.0, "V8 2.0 turbo (208)"),
    (FERRARI, r"^V8T", "ESS", 8, 82.0, 69.5, "V8 2.9 biturbo (288 GTO / F40)"),

    # --- Série 4 : Porsche ---
    (PORSCHE, r"^V6-", "ESS", 6, 84.5, 86.0, "EA839 2.9 V6 biturbo"),
    (PORSCHE, r"^V6-", "ESS", 6, 84.5, 89.0, "EA839 3.0 V6 turbo"),
    (PORSCHE, r"^V8-4\.0", "ESS", 8, 86.0, 86.0, "EA825 4.0 V8 biturbo"),
    (PORSCHE, r"^901|^911-", "ESS", 6, 80.0, 66.0, "901 2.0"),
    (PORSCHE, r"^911-", "ESS", 6, 84.0, 66.0, "911 2.2"),
    (PORSCHE, r"^911-", "ESS", 6, 84.0, 70.4, "911 2.4"),
    (PORSCHE, r"^911-", "ESS", 6, 90.0, 70.4, "911 2.7"),
    (PORSCHE, r"^911-", "ESS", 6, 95.0, 70.4, "911 3.0"),
    (PORSCHE, r"^911-", "ESS", 6, 95.0, 74.4, "911 3.2"),
    (PORSCHE, r"^911-", "ESS", 6, 97.0, 74.4, "911 Turbo 3.3"),
    (PORSCHE, r"^M96", "ESS", 6, 85.5, 72.0, "M96 2.5"),
    (PORSCHE, r"^M96", "ESS", 6, 85.5, 78.0, "M96 2.7"),
    (PORSCHE, r"^M96", "ESS", 6, 93.0, 78.0, "M96 3.2"),
    (PORSCHE, r"^M96", "ESS", 6, 96.0, 78.0, "M96 3.4"),
    (PORSCHE, r"^M9[67]", "ESS", 6, 96.0, 82.8, "M96 / M97 3.6"),
    (PORSCHE, r"^M97", "ESS", 6, 89.0, 72.0, "M97 2.7"),
    (PORSCHE, r"^M97", "ESS", 6, 96.0, 78.0, "M97 3.4"),
    (PORSCHE, r"^M97", "ESS", 6, 99.0, 82.8, "M97 3.8"),
    (PORSCHE, r"^M28", "ESS", 8, 95.0, 78.9, "M28 4.5 (928)"),
    (PORSCHE, r"^M28", "ESS", 8, 97.0, 78.9, "M28 4.7 (928)"),
    (PORSCHE, r"^M28", "ESS", 8, 100.0, 78.9, "M28 5.0 (928)"),
    (PORSCHE, r"^M28", "ESS", 8, 100.0, 85.9, "M28 5.4 (928 GTS)"),
    (PORSCHE, r"^356", "ESS", 4, 73.5, 64.0, "356 1.1"),
    (PORSCHE, r"^356", "ESS", 4, 80.0, 64.0, "356 1.3"),
    (PORSCHE, r"^356", "ESS", 4, 80.0, 74.0, "356 1.5"),

    # --- Série 4 : Mercedes / AMG / Pagani ---
    (MERCEDES, r"^M113", "ESS", 8, 89.9, 84.0, "M113 4.3"),
    (MERCEDES, r"^M113", "ESS", 8, 97.0, 92.0, "M113 5.4"),
    (MERCEDES, r"^M158", "ESS", 12, 82.0, 94.5, "M158 / M275 6.0 V12"),
    (MERCEDES | {"pagani"}, r"^M120|^AMG-V12", "ESS", 12, 89.0, 80.2, "M120 6.0 V12"),
    (MERCEDES | {"pagani"}, r"^M120|^AMG-V12", "ESS", 12, 91.5, 92.4, "M120 / M297 7.3 V12"),
    (MERCEDES, r"^M180", "ESS", 6, 80.0, 72.8, "M180 2.2"),
    (MERCEDES, r"^M180", "ESS", 6, 82.0, 72.8, "M180 2.3"),
    (MERCEDES, r"^M112", "ESS", 6, 83.2, 73.5, "M112 2.4"),
    (MERCEDES, r"^M112", "ESS", 6, 89.9, 68.2, "M112 2.6"),
    (MERCEDES, r"^M112", "ESS", 6, 89.9, 73.5, "M112 2.8"),
    (MERCEDES, r"^M112", "ESS", 6, 97.0, 84.0, "M112 3.7"),
    (MERCEDES, r"^M121", "ESS", 4, 85.0, 83.6, "M121 1.9"),
    (MERCEDES, r"^M115", "ESS", 4, 87.0, 83.6, "M115 2.0"),
    (MERCEDES, r"^M115", "ESS", 4, 87.0, 92.4, "M115 2.2"),
    (MERCEDES, r"^M115", "ESS", 4, 93.75, 83.6, "M115 2.3"),
    (MERCEDES, r"^OM603", "DSL", 6, 87.0, 84.0, "OM603 3.0"),
    (MERCEDES, r"^OM603", "DSL", 6, 89.0, 92.4, "OM603 3.5"),
    (MERCEDES, r"^M117", "ESS", 8, 92.0, 85.0, "M117 4.5"),
    (MERCEDES, r"^M117", "ESS", 8, 96.5, 85.0, "M117 5.0"),
    (MERCEDES, r"^M117", "ESS", 8, 96.5, 94.8, "M117 5.6"),
    (MERCEDES, r"^M160", "ESS", 3, 63.5, 63.0, "M160 0.6"),
    (MERCEDES, r"^M160", "ESS", 3, 66.5, 67.0, "M160 0.7"),

    # --- Série 4 : BMW ---
    (BMW, r"^N62", "ESS", 8, 84.0, 82.0, "N62 3.6"),
    (BMW, r"^N62", "ESS", 8, 87.0, 82.7, "N62 4.0"),
    (BMW, r"^N62", "ESS", 8, 93.0, 88.3, "N62 4.8"),
    (BMW, r"^M62", "ESS", 8, 84.0, 78.9, "M62 3.5"),
    (BMW, r"^M62", "ESS", 8, 93.0, 85.0, "M62 4.6"),

    # --- Série 4 : VW / Audi ---
    (VAG, r"^TYPE4", "ESS", 4, 90.0, 66.0, "Type 4 1.7"),
    (VAG, r"^TYPE4", "ESS", 4, 93.0, 66.0, "Type 4 1.8"),
    (VAG, r"^TYPE4", "ESS", 4, 94.0, 71.0, "Type 4 2.0"),
    (VAG, r"^BOXER", "ESS", 4, 75.0, 64.0, "Boxer VW 1.1"),
    (VAG, r"^BOXER", "ESS", 4, 77.0, 64.0, "Boxer VW 1.2"),
    (VAG, r"^BOXER", "ESS", 4, 77.0, 69.0, "Boxer VW 1.3"),
    (VAG, r"^BOXER", "ESS", 4, 83.0, 69.0, "Boxer VW 1.5"),
    (VAG, r"^BOXER", "ESS", 4, 85.5, 69.0, "Boxer VW 1.6"),
    (VAG, r"^(VW-)?EA111", "ESS", 4, 75.0, 59.0, "EA111 1.05"),
    (VAG, r"^(VW-)?EA111", "ESS", 4, 69.5, 72.0, "EA111 1.1"),
    (VAG, r"^(VW-)?EA111", "ESS", 4, 75.0, 72.0, "EA111 1.3"),
    (VAG, r"^VW-D24", "DSL", 6, 76.5, 86.4, "D24 2.4 (6 cyl.)"),
    (VAG, r"^VW-AP", "ESS", 4, 81.0, 86.4, "AP 1.8"),
    ({"audi", "audi rs"}, r"^V6-", "ESS", 6, 81.0, 77.4, "Audi V6 2.4 30V"),
    ({"audi", "audi rs"}, r"^V6-", "ESS", 6, 82.5, 81.0, "Audi V6 2.6"),
    ({"audi", "audi rs"}, r"^V6-", "ESS", 6, 82.5, 86.4, "Audi V6 2.8"),
    ({"audi", "audi rs"}, r"^V6-2\.7T", "ESS", 6, 81.0, 86.4, "Audi V6 2.7 biturbo"),
    ({"audi", "audi rs"}, r"^V6-", "DSL", 6, 78.3, 86.4, "V6 2.5 TDI"),

    # --- Série 4 : Ford / Lincoln / De Tomaso ---
    (FORDX, r"^DURATEC", "ESS", 3, 71.9, 82.0, "Fox 1.0"),
    (FORDX, r"^DURATEC", "ESS", 4, 89.0, 100.0, "Duratec 2.5 (hybride)"),
    (FORDX | {"morgan"}, r"DURATEC", "ESS", 4, 87.5, 83.1, "Duratec 2.0"),
    (FORDX, r"^DURATEC", "ESS", 4, 87.5, 94.0, "Duratec 2.3"),
    (FORDX | {"morgan"}, r"^(FF-)?KENT|-KENT$", "ESS", 4, 80.96, 48.41, "Kent 1.0"),
    (FORDX | {"morgan"}, r"^(FF-)?KENT|-KENT$", "ESS", 4, 80.96, 53.29, "Kent 1.1"),
    (FORDX | {"morgan"}, r"^(FF-)?KENT|-KENT$", "ESS", 4, 80.98, 62.99, "Kent 1.3"),
    (FORDX | {"morgan"}, r"^(FF-)?KENT|-KENT$", "ESS", 4, 80.98, 77.62, "Kent 1.6"),
    (FORDX, r"ZETEC", "ESS", 4, 76.0, 88.0, "Zetec 1.6"),
    (FORDX, r"ZETEC", "ESS", 4, 80.6, 88.0, "Zetec 1.8"),
    (FORDX, r"ZETEC", "ESS", 4, 84.8, 88.0, "Zetec 2.0"),
    (FORDX, r"PINTO", "ESS", 4, 87.67, 66.0, "Pinto 1.6"),
    (FORDX, r"PINTO", "ESS", 4, 90.82, 76.95, "Pinto 2.0"),
    (FORDX, r"^COLOGNE", "ESS", 6, 90.0, 60.1, "Cologne 2.3"),
    (FORDX, r"^COLOGNE", "ESS", 6, 93.0, 68.5, "Cologne 2.8"),
    (FORDX, r"^COLOGNE", "ESS", 6, 93.0, 72.0, "Cologne 2.9"),
    (FORDX, r"^BDA-1\.6", "ESS", 4, 80.97, 77.62, "BDA 1.6"),
    (FORDX, r"^DV6", "DSL", 4, 75.0, 88.3, "DV6 1.6 TDCi"),
    (FORDX | {"de tomaso"}, r"WINDSOR|302", "ESS", 8, 101.6, 76.2, "Windsor 302 (5.0)"),
    (FORDX | {"de tomaso"}, r"351", "ESS", 8, 101.6, 88.9, "351 Cleveland / Windsor (5.8)"),
    (FORDX, r"FORD-385", "ESS", 8, 110.7, 97.8, "385 460 (7.5)"),
    (FORDX, r"FORD-335", "ESS", 8, 101.6, 101.1, "335 400 (6.6)"),
    (FORDX, r"FORD-MEL", "ESS", 8, 109.2, 93.98, "MEL 430 (7.0)"),
    (FORDX, r"FLATHEAD", "ESS", 8, 77.8, 95.25, "Flathead V8 3.6 (221)"),
    (FORDX, r"FLATHEAD", "ESS", 8, 80.96, 95.25, "Flathead V8 3.9 (239)"),
    (FORDX, r"FLATHEAD", "ESS", 8, 80.96, 101.6, "Flathead V8 4.2 (255)"),

    # --- Série 4 : GM ---
    (GMX, r"CORVAIR", "ESS", 6, 87.3, 66.0, "Corvair 2.4"),
    (GMX, r"CORVAIR", "ESS", 6, 87.3, 74.7, "Corvair 2.7"),
    (GMX, r"BBC", "ESS", 8, 104.8, 95.25, "Big Block 396 (6.5)"),
    (GMX, r"^GM-V6-2\.8", "ESS", 6, 89.0, 74.8, "High Feature 2.8 V6"),
    (GMX, r"^GM-V6-3\.0", "ESS", 6, 86.0, 85.6, "High Feature 3.0 V6"),
    (GMX, r"^GM-V6-3\.6", "ESS", 6, 94.0, 85.6, "High Feature 3.6 V6"),
    (GMX, r"^CHEVY-I6", "ESS", 6, 98.4, 82.6, "Chevrolet 230 (3.8 L6)"),
    (GMX, r"^CHEVY-I6", "ESS", 6, 98.4, 89.7, "Chevrolet 250 (4.1 L6)"),

    # --- Série 4 : Opel / Daewoo ---
    (OPEL, r"^CIH-", "ESS", 4, 82.0, 69.8, "CIH 1.5"),
    (OPEL, r"^CIH-", "ESS", 4, 88.0, 69.8, "CIH 1.7"),
    (OPEL, r"^CIH-", "ESS", 4, 93.0, 69.8, "CIH 1.9"),
    (OPEL, r"^CIH-", "ESS", 4, 95.0, 69.8, "CIH 2.0"),
    (OPEL, r"^CIH6", "ESS", 6, 87.0, 69.8, "CIH 2.5 (6 cyl.)"),
    (OPEL, r"^CIH6", "ESS", 6, 92.0, 69.8, "CIH 2.8 (6 cyl.)"),
    (OPEL, r"^CIH6", "ESS", 6, 95.0, 69.8, "CIH 3.0 (6 cyl.)"),
    (OPEL, r"^OHV", "ESS", 4, 72.0, 61.0, "OHV 1.0"),
    (OPEL, r"^OHV", "ESS", 4, 75.0, 61.0, "OHV 1.1"),
    (OPEL, r"^OHV", "ESS", 4, 79.0, 61.0, "OHV 1.2"),
    (OPEL, r"^ECOTEC-2\.0DTI", "DSL", 4, 84.0, 90.0, "Y20DTH 2.0 DTI"),
    (OPEL, r"^ECOTEC-2\.2DTI", "DSL", 4, 84.0, 98.0, "Y22DTR 2.2 DTI"),
    (OPEL, r"^ECOTEC-1\.4T", "ESS", 4, 72.5, 82.6, "Ecotec 1.4 turbo"),
    (OPEL, r"^ECOTEC-1\.6", "ESS", 4, 79.0, 81.5, "Ecotec 1.6"),
    (OPEL, r"^ECOTEC-1\.8", "ESS", 4, 80.5, 88.2, "Ecotec 1.8"),
    ({"daewoo"}, r"^ETEC", "ESS", 4, 77.9, 73.4, "E-TEC 1.4"),
    ({"daewoo"}, r"^ETEC", "ESS", 4, 79.0, 81.5, "E-TEC 1.6"),

    # --- Série 4 : Renault / Alpine / Lada ---
    (RENAULT, r"CLEON", "ESS", 4, 65.0, 72.0, "Cléon-Fonte 0.95"),
    (RENAULT, r"CLEON", "ESS", 4, 70.0, 72.0, "Cléon-Fonte 1.1"),
    (RENAULT, r"CLEON", "ESS", 4, 73.0, 77.0, "Cléon-Fonte 1.3"),
    (RENAULT, r"CLEON", "ESS", 4, 76.0, 77.0, "Cléon-Fonte 1.4"),
    (RENAULT, r"CLEON-ALU", "ESS", 4, 77.0, 84.0, "Cléon-Alu 1.6"),
    (RENAULT, r"^BILL", "ESS", 4, 54.5, 80.0, "Billancourt 0.75"),
    (RENAULT, r"^BILL", "ESS", 4, 58.0, 80.0, "Billancourt 0.85"),
    ({"lada"}, r"^VAZ-2101|^VAZ-1\.2", "ESS", 4, 76.0, 66.0, "VAZ-2101 1.2"),
    ({"lada"}, r"^VAZ-1\.3|^VAZ-21011", "ESS", 4, 79.0, 66.0, "VAZ-21011 1.3"),
    ({"lada"}, r"^VAZ-2106|^VAZ-21213", "ESS", 4, 79.0, 80.0, "VAZ-2106 1.6"),
    ({"lada"}, r"^VAZ-1112|^VAZ-11186|^VAZ-21126", "ESS", 4, 82.0, 75.6, "VAZ-21126 1.6 16V"),
    ({"lada"}, r"^VAZ-21179", "ESS", 4, 82.5, 84.0, "VAZ-21179 1.8"),

    # --- Série 4 : Citroën / Peugeot / Simca historiques ---
    (PSA, r"^CIT-11|^CIT-M-1\.9", "ESS", 4, 78.0, 100.0, "Traction / DS 1.9"),
    (PSA, r"^CIT-7C", "ESS", 4, 72.0, 100.0, "Traction 7C 1.6"),
    (PSA, r"^CIT-15SIX", "ESS", 6, 78.0, 100.0, "Traction 15-Six 2.9"),
    (PSA, r"^CIT-M-2\.[0-3]", "ESS", 4, 86.0, 85.5, "DS 2.0"),
    (PSA, r"^CIT-M-2\.[0-3]", "ESS", 4, 90.0, 85.5, "DS 2.2"),
    (PSA, r"^CIT-M-2\.[0-3]", "ESS", 4, 93.5, 85.5, "DS 2.3"),
    (PSA, r"^2CV-375", "ESS", 2, 62.0, 62.0, "2CV 375"),
    (PSA, r"^2CV-425", "ESS", 2, 66.0, 62.0, "2CV 425"),
    (PSA, r"^2CV-435", "ESS", 2, 68.5, 59.0, "2CV 435"),
    (PSA, r"^2CV-602", "ESS", 2, 74.0, 70.0, "2CV 602"),
    (PSA, r"^GS-", "ESS", 4, 74.0, 59.0, "GS 1.0"),
    (PSA, r"^GS-", "ESS", 4, 79.4, 57.0, "GS 1.1"),
    (PSA, r"^GS-", "ESS", 4, 77.0, 64.0, "GS 1.2"),
    (PSA, r"^GS-", "ESS", 4, 79.4, 66.0, "GS 1.3"),
    ({"simca", "talbot", "chrysler europe"}, r"^POISSY", "ESS", 4, 68.0, 65.0, "Poissy 0.94"),
    ({"simca", "talbot", "chrysler europe"}, r"^POISSY", "ESS", 4, 74.0, 65.0, "Poissy 1.1"),
    ({"simca", "talbot", "chrysler europe"}, r"^POISSY", "ESS", 4, 76.7, 70.0, "Poissy 1.3"),

    # --- Série 4 : Royaume-Uni (BMC, Land Rover, TVR, Caterham) ---
    ({"austin", "morris", "mg", "mini", "wolseley", "riley", "hindustan motors", "innocenti", "rover"}, r"BMC-A|BMC A", "ESS", 4, 62.94, 68.26, "BMC A 0.85"),
    ({"austin", "morris", "mg", "mini", "wolseley", "riley", "hindustan motors", "innocenti", "rover"}, r"BMC-A|BMC A", "ESS", 4, 62.94, 76.2, "BMC A 0.95"),
    ({"austin", "morris", "mg", "mini", "wolseley", "riley", "hindustan motors", "innocenti", "rover"}, r"BMC-A|BMC A", "ESS", 4, 64.58, 76.2, "BMC A 1.0"),
    ({"austin", "morris", "mg", "mini", "wolseley", "riley", "hindustan motors", "innocenti", "rover"}, r"BMC-A|BMC A", "ESS", 4, 64.58, 83.72, "BMC A 1.1"),
    ({"austin", "morris", "mg", "mini", "wolseley", "riley", "hindustan motors", "innocenti", "rover"}, r"BMC-A|BMC A", "ESS", 4, 70.6, 81.28, "BMC A 1.3"),
    ({"austin", "morris", "mg", "wolseley", "riley", "hindustan motors"}, r"BMC-B|BMC B|B-SERIES", "ESS", 4, 73.025, 88.9, "BMC B 1.5"),
    ({"austin", "morris", "mg", "wolseley", "riley", "hindustan motors"}, r"BMC-B|BMC B|B-SERIES", "ESS", 4, 80.26, 88.9, "BMC B 1.8"),
    (JLR, r"^LR-2\.25", "", 4, 90.47, 88.9, "Land Rover 2.25"),
    (JLR, r"^LR-2\.0D", "DSL", 4, 85.7, 88.9, "Land Rover 2.0 D"),
    (JLR, r"^LR-2\.5D", "DSL", 4, 90.47, 97.0, "Land Rover 2.5 D"),
    (JLR, r"^LR-1\.6P", "ESS", 4, 69.5, 105.0, "Land Rover 1.6"),
    (JLR, r"^LR-2\.0P", "ESS", 4, 77.8, 105.0, "Land Rover 2.0"),
    ({"tvr"}, r"^SPEED6", "ESS", 6, 96.0, 83.0, "Speed Six 3.6"),
    ({"tvr"}, r"^SPEED6", "ESS", 6, 96.0, 92.0, "Speed Six 4.0"),
    ({"caterham", "lotus"}, r"ROVER-K", "ESS", 4, 75.0, 79.0, "K-Series 1.4"),
    ({"caterham", "lotus"}, r"ROVER-K", "ESS", 4, 80.0, 79.0, "K-Series 1.6"),
    ({"caterham", "lotus"}, r"ROVER-K", "ESS", 4, 80.0, 89.3, "K-Series 1.8"),

    # --- Série 4 : Mopar / AMC ---
    (MOPAR | {"plymouth", "desoto"}, r"SLANT6", "ESS", 6, 86.4, 79.4, "Slant Six 170 (2.8)"),
    (MOPAR | {"plymouth", "desoto"}, r"SLANT6", "ESS", 6, 86.4, 104.8, "Slant Six 225 (3.7)"),
    (MOPAR | {"amc"}, r"^AMC[- ]4\.2", "ESS", 6, 95.25, 98.9, "AMC 258 (4.2)"),
    (MOPAR | {"amc"}, r"^AMC-5\.0", "ESS", 8, 95.25, 87.4, "AMC 304 (5.0)"),
    (MOPAR | {"amc"}, r"^AMC-5\.9", "ESS", 8, 103.6, 87.4, "AMC 360 (5.9)"),

    # --- Série 4 : Japon / divers ---
    (MAZDA, r"^MZ-B3", "ESS", 4, 71.0, 83.6, "B3 1.3"),
    (MAZDA, r"^MZ-E", "ESS", 4, 77.0, 69.6, "E3 1.3"),
    (MAZDA, r"^MZ-E", "ESS", 4, 77.0, 80.0, "E5 1.5"),
    (MAZDA, r"^MZ-FP", "ESS", 4, 83.0, 85.0, "FP 1.8"),
    (MAZDA, r"^MZ-FS", "ESS", 4, 83.0, 92.0, "FS 2.0"),
    (HONDA, r"^IMA|^EHEV", "ESS", 4, 73.0, 80.0, "L13 1.3 (hybride)"),
    (HONDA, r"^IMA|^EHEV", "ESS", 4, 73.0, 89.4, "L15 1.5 (hybride)"),
    (HONDA, r"^EHEV", "ESS", 4, 81.0, 96.7, "LFA 2.0 (e:HEV)"),
    ({"daihatsu"}, r"^HC-", "ESS", 4, 76.0, 71.4, "HC 1.3"),
    ({"daihatsu"}, r"^HD-", "ESS", 4, 76.0, 87.6, "HD 1.6"),
    ({"daihatsu"}, r"^K3", "ESS", 4, 72.0, 79.7, "K3 1.3"),
    ({"mclaren"}, r"^M838T", "ESS", 8, 93.0, 69.9, "M838T 3.8"),
    ({"mclaren"}, r"^M840T|^M838T", "ESS", 8, 93.0, 73.5, "M840T 4.0"),
    ({"bugatti"}, r"^W16", "ESS", 16, 86.0, 86.0, "W16 8.0"),
    ({"wartburg"}, r"^353", "ESS", 3, 73.5, 78.0, "Wartburg 353 1.0"),
    ({"moskvitch"}, r"^UZAM", "ESS", 4, 82.0, 70.0, "UZAM 1.5"),
    ({"moskvitch"}, r"^UZAM", "ESS", 4, 82.0, 80.0, "UZAM 1.7"),

    # --- Série 5 : Pontiac / Oldsmobile / Holden / AMC / Studebaker ---
    ({"pontiac"}, r"^PONT", "ESS", 8, 95.25, 82.55, "Pontiac 287 (4.7)"),
    ({"pontiac"}, r"^PONT", "ESS", 8, 101.6, 76.2, "Pontiac 301 (4.9)"),
    ({"pontiac"}, r"^PONT", "ESS", 8, 98.04, 95.25, "Pontiac 350 (5.7)"),
    ({"pontiac"}, r"^PONT", "ESS", 8, 103.2, 95.25, "Pontiac 389 (6.4)"),
    ({"pontiac"}, r"^PONT", "ESS", 8, 104.8, 95.25, "Pontiac 400 (6.6)"),
    ({"pontiac"}, r"^PONT", "ESS", 8, 103.1, 104.8, "Pontiac 421 (6.9)"),
    ({"pontiac"}, r"^PONT", "ESS", 8, 105.4, 106.9, "Pontiac 455 (7.5)"),
    ({"oldsmobile"}, r"^OLDS-(260|307|330|350|403|425|455)|^OLDS-[4-7]", "ESS", 8, 88.6, 85.9, "Olds 260 (4.3)"),
    ({"oldsmobile"}, r"^OLDS-(260|307|330|350|403|425|455)|^OLDS-[4-7]", "ESS", 8, 96.5, 86.0, "Olds 307 (5.0)"),
    ({"oldsmobile"}, r"^OLDS-(260|307|330|350|403|425|455)|^OLDS-[4-7]", "ESS", 8, 100.0, 85.9, "Olds 330 (5.4)"),
    ({"oldsmobile"}, r"^OLDS-(260|307|330|350|403|425|455)|^OLDS-[4-7]", "ESS", 8, 103.0, 85.9, "Olds 350 (5.7)"),
    ({"oldsmobile"}, r"^OLDS-(260|307|330|350|403|425|455)|^OLDS-[4-7]", "ESS", 8, 107.0, 85.9, "Olds 403 (6.6)"),
    ({"oldsmobile"}, r"^OLDS-(260|307|330|350|403|425|455)|^OLDS-[4-7]", "ESS", 8, 104.8, 98.6, "Olds 425 (7.0)"),
    ({"oldsmobile"}, r"^OLDS-(260|307|330|350|403|425|455)|^OLDS-[4-7]", "ESS", 8, 104.8, 107.95, "Olds 455 (7.5)"),
    ({"oldsmobile"}, r"^OLDS-ROCKET", "ESS", 8, 95.25, 87.3, "Rocket 303 (5.0)"),
    ({"oldsmobile"}, r"^OLDS-ROCKET", "ESS", 8, 98.4, 87.3, "Rocket 324 (5.3)"),
    ({"oldsmobile"}, r"^OLDS-ROCKET", "ESS", 8, 101.6, 93.7, "Rocket 371 (6.1)"),
    ({"oldsmobile"}, r"^OLDS-ROCKET", "ESS", 8, 104.8, 95.25, "Rocket 394 (6.5)"),
    ({"holden"}, r"^HOLDEN-V8", "ESS", 8, 92.1, 77.8, "Holden V8 253 (4.2)"),
    ({"holden"}, r"^HOLDEN-V8", "ESS", 8, 101.6, 77.8, "Holden V8 308 (5.0)"),
    ({"holden"}, r"^HOLDEN-(RED|6)", "ESS", 6, 92.1, 70.0, "Holden Red 173 (2.8)"),
    ({"holden"}, r"^HOLDEN-(RED|6)", "ESS", 6, 92.1, 82.5, "Holden Red 202 (3.3)"),
    ({"amc", "jeep", "nash", "hudson", "rambler"}, r"^AMC-", "ESS", 6, 95.25, 76.2, "AMC 199 (3.3)"),
    ({"amc", "jeep", "nash", "hudson", "rambler"}, r"^AMC-", "ESS", 6, 95.25, 88.9, "AMC 232 (3.8)"),
    ({"amc", "jeep", "nash", "hudson", "rambler"}, r"^AMC-", "ESS", 8, 95.25, 82.55, "AMC 290 (4.7)"),
    ({"amc", "jeep", "nash", "hudson", "rambler"}, r"^AMC-", "ESS", 8, 103.6, 82.55, "AMC 343 (5.6)"),
    ({"amc", "jeep", "nash", "hudson", "rambler"}, r"^AMC-", "ESS", 8, 105.8, 90.8, "AMC 390 (6.4)"),
    ({"amc", "jeep", "nash", "hudson", "rambler"}, r"^AMC-", "ESS", 8, 105.8, 95.25, "AMC 401 (6.6)"),
    ({"studebaker"}, r"^STUDE-V8", "ESS", 8, 90.5, 92.1, "Studebaker 289 (4.7)"),

    # --- Série 5 : Ford (anciens) ---
    (FORDX, r"FORD-I6", "ESS", 6, 88.9, 63.5, "Ford 144 (2.4 L6)"),
    (FORDX, r"FORD-I6", "ESS", 6, 88.9, 74.7, "Ford 170 (2.8 L6)"),
    (FORDX, r"FORD-I6", "ESS", 6, 93.5, 79.4, "Ford 200 (3.3 L6)"),
    (FORDX, r"FORD-I6", "ESS", 6, 92.2, 91.4, "Ford 223 (3.7 L6)"),
    (FORDX, r"FORD-I6", "ESS", 6, 93.5, 99.4, "Ford 250 (4.1 L6)"),
    (FORDX, r"FORD-I6", "ESS", 6, 101.6, 101.1, "Ford 300 (4.9 L6)"),
    (FORDX, r"FORD-FE(?!.*428)", "ESS", 8, 101.6, 83.8, "FE 332 (5.4)"),
    (FORDX, r"FORD-FE(?!.*428)", "ESS", 8, 101.6, 88.9, "FE 352 (5.8)"),
    (FORDX, r"FORD-FE(?!.*428)", "ESS", 8, 102.9, 88.9, "FE 361 (5.9)"),
    (FORDX, r"FORD-FE(?!.*428)", "ESS", 8, 101.2, 101.1, "FE 390 (6.4)"),
    (FORDX, r"FORD-FE(?!.*428)", "ESS", 8, 107.7, 96.1, "FE 427 (7.0)"),
    (FORDX, r"FORD-FE.*428", "ESS", 8, 104.9, 101.1, "FE 428 (7.0)"),
    (FORDX, r"FORD-ESSEX", "ESS", 6, 93.7, 60.1, "Essex V6 2.5"),
    (FORDX, r"FORD-ESSEX", "ESS", 6, 93.7, 72.4, "Essex V6 3.0"),
    (FORDX, r"FORD-ESSEX", "ESS", 6, 96.8, 86.0, "Essex V6 3.8"),
    (FORDX, r"WINDSOR|FORD-V8-4\.[37]", "ESS", 8, 96.5, 73.2, "Windsor 260 (4.3)"),
    (FORDX, r"WINDSOR|FORD-V8-4\.[37]", "ESS", 8, 101.6, 72.9, "Windsor 289 (4.7)"),
    (FORDX, r"WINDSOR", "ESS", 8, 101.6, 88.9, "Windsor 351 (5.8)"),
    (FORDX, r"FORD-Y", "ESS", 8, 92.1, 83.8, "Y-block 272 (4.5)"),
    (FORDX, r"FORD-Y", "ESS", 8, 95.25, 83.8, "Y-block 292 (4.8)"),
    (FORDX, r"FORD-Y", "ESS", 8, 96.5, 87.4, "Y-block 312 (5.1)"),
    (FORDX, r"FORD-LIMA", "ESS", 4, 96.0, 79.4, "Lima 2.3"),
    (FORDX, r"FORD-LIMA", "ESS", 4, 90.8, 76.95, "Lima 2.0"),
    (FORDX, r"FORD-COLOGNE", "ESS", 6, 93.0, 68.5, "Cologne 2.8"),
    (FORDX, r"FORD-COLOGNE", "ESS", 6, 93.0, 72.0, "Cologne 2.9"),
    (FORDX, r"FORD-COLOGNE", "ESS", 6, 100.0, 84.4, "Cologne 4.0"),
    (FORDX, r"FORD-385", "ESS", 8, 110.7, 88.9, "385 429 (7.0)"),
    (FORDX, r"FORD-335", "ESS", 8, 101.6, 88.9, "335 351M (5.8)"),
    (FORDX, r"^DURATEC-[23]\.[05]V6", "ESS", 6, 81.7, 79.5, "Duratec V6 2.5"),
    (FORDX, r"^DURATEC-[23]\.[05]V6", "ESS", 6, 89.0, 79.5, "Duratec V6 3.0"),
    (FORDX, r"^DURATEC-3\.5", "ESS", 6, 92.5, 86.7, "Duratec 35 (3.5)"),

    # --- Série 5 : Alfa / Fiat / Lancia / Maserati / Lamborghini ---
    (FIAT, r"^AR-1900", "ESS", 4, 82.55, 88.0, "Alfa 1900"),
    (FIAT, r"^AR-2000", "ESS", 4, 84.5, 88.0, "Alfa 2000 (102)"),
    (FIAT, r"^AR-2600", "ESS", 6, 83.0, 79.6, "Alfa 2600 (6 cyl.)"),
    (FIAT, r"^AR-T[CZ]", "ESS", 4, 74.0, 75.0, "Alfa bialbero 1.3"),
    (FIAT, r"^AR-T[CZ]", "ESS", 4, 78.0, 82.0, "Alfa bialbero 1.6"),
    (FIAT, r"^AR-T[CZ]", "ESS", 4, 80.0, 88.5, "Alfa bialbero 1.75"),
    (FIAT, r"^AR-T[CZ]", "ESS", 4, 84.0, 88.5, "Alfa bialbero 2.0"),
    (FIAT, r"^FIAT-1\.3CDTI", "DSL", 4, 69.6, 82.0, "MultiJet 1.3"),
    (FIAT, r"^FIAT-1\.9TID", "DSL", 4, 82.0, 90.4, "JTD 1.9"),
    (FIAT, r"FULVIA-V4", "ESS", 4, 76.0, 67.0, "Fulvia V4 1.2"),
    (FIAT, r"FULVIA-V4", "ESS", 4, 77.0, 69.7, "Fulvia V4 1.3"),
    (FIAT, r"FULVIA-V4", "ESS", 4, 82.0, 75.0, "Fulvia V4 1.6"),
    (MASERATI, r"^MASERATI-V8", "ESS", 8, 80.0, 80.0, "V8 3.2 biturbo"),
    (MASERATI, r"^MASERATI-V8", "ESS", 8, 88.0, 85.0, "V8 4.2 (Quattroporte I)"),
    (MASERATI, r"^MASERATI-V8", "ESS", 8, 93.9, 85.0, "V8 4.7"),
    (MASERATI, r"^MASERATI-V8", "ESS", 8, 93.9, 89.0, "V8 4.9"),
    (MASERATI, r"^MASERATI-V6", "ESS", 6, 82.0, 63.5, "V6 2.0 biturbo"),
    (MASERATI, r"^MASERATI-V6", "ESS", 6, 91.6, 63.5, "V6 2.5 biturbo"),
    (MASERATI, r"^MASERATI-V6", "ESS", 6, 94.0, 67.4, "V6 2.8 biturbo"),
    (MASERATI, r"^MASERATI-I6", "ESS", 6, 86.0, 100.0, "6 cyl. 3.5 (3500 GT)"),
    (LAMBO, r"^LAMBO-V12", "ESS", 12, 77.0, 62.0, "Bizzarrini V12 3.5"),
    (LAMBO, r"^LAMBO-V12", "ESS", 12, 82.0, 62.0, "Bizzarrini V12 3.9"),
    (LAMBO, r"^LAMBO-V12", "ESS", 12, 85.5, 69.0, "V12 4.8 (Countach LP500)"),
    (LAMBO, r"^LAMBO-V12", "ESS", 12, 85.5, 75.0, "V12 5.2 (Countach QV)"),
    (LAMBO, r"^LAMBO-V12", "ESS", 12, 87.0, 80.0, "V12 5.7 (Diablo)"),
    (LAMBO, r"^LAMBO-V12", "ESS", 12, 87.0, 84.0, "V12 6.0 (Diablo VT 6.0)"),
    (LAMBO, r"^LAMBO-V12", "ESS", 12, 87.0, 86.8, "V12 6.2 (Murciélago)"),

    # --- Série 5 : Royaume-Uni / Suède ---
    ({"austin", "morris", "mg", "mini", "wolseley", "riley", "bmc", "innocenti"}, r"A-SERIES|^BMC-A", "ESS", 4, 62.94, 68.26, "BMC A 0.85"),
    ({"austin", "morris", "mg", "mini", "wolseley", "riley", "bmc", "innocenti"}, r"A-SERIES|^BMC-A", "ESS", 4, 62.94, 76.2, "BMC A 0.95"),
    ({"austin", "morris", "mg", "mini", "wolseley", "riley", "bmc", "innocenti"}, r"A-SERIES|^BMC-A", "ESS", 4, 64.58, 76.2, "BMC A 1.0"),
    ({"austin", "morris", "mg", "mini", "wolseley", "riley", "bmc", "innocenti"}, r"A-SERIES|^BMC-A", "ESS", 4, 64.58, 83.72, "BMC A 1.1"),
    ({"austin", "morris", "mg", "mini", "wolseley", "riley", "bmc", "innocenti"}, r"A-SERIES|^BMC-A", "ESS", 4, 70.6, 81.28, "BMC A 1.3"),
    ({"bmc"}, r"^BMC-B", "ESS", 4, 73.025, 88.9, "BMC B 1.5"),
    ({"bmc"}, r"^BMC-B", "ESS", 4, 76.2, 88.9, "BMC B 1.6"),
    ({"bmc"}, r"^BMC-B", "ESS", 4, 80.26, 88.9, "BMC B 1.8"),
    ({"triumph"}, r"^TRIUMPH-SC|^TRIUMPH-1\.[35]", "ESS", 4, 63.0, 76.0, "Triumph SC 0.95"),
    ({"triumph"}, r"^TRIUMPH-SC|^TRIUMPH-1\.[35]", "ESS", 4, 69.3, 76.0, "Triumph SC 1.15"),
    ({"triumph"}, r"^TRIUMPH-SC|^TRIUMPH-1\.[35]", "ESS", 4, 73.7, 76.0, "Triumph SC 1.3"),
    ({"triumph"}, r"^TRIUMPH-SC|^TRIUMPH-1\.[35]", "ESS", 4, 73.7, 87.5, "Triumph SC 1.5"),
    ({"triumph"}, r"^TRIUMPH-L6", "ESS", 6, 66.75, 76.0, "Triumph 6 cyl. 1.6"),
    ({"triumph"}, r"^TRIUMPH-L6", "ESS", 6, 74.7, 76.0, "Triumph 6 cyl. 2.0"),
    ({"triumph"}, r"^TRIUMPH-L6", "ESS", 6, 74.7, 95.0, "Triumph 6 cyl. 2.5"),
    (JLR, r"^LR-[23]00TDI|^LR-2\.5TD", "DSL", 4, 90.47, 97.0, "Land Rover 2.5 TD / 200-300 Tdi"),
    ({"saab"}, r"^SAAB-H", "ESS", 4, 90.0, 78.0, "Saab H 2.0"),
    ({"saab"}, r"^SAAB-H", "ESS", 4, 90.0, 90.0, "Saab H 2.3"),
    ({"saab"}, r"^SAAB-B", "ESS", 4, 83.3, 78.0, "Saab B 1.7"),
    ({"saab"}, r"^SAAB-B", "ESS", 4, 87.0, 78.0, "Saab B 1.85"),
    ({"saab"}, r"^SAAB-B", "ESS", 4, 90.0, 78.0, "Saab B 2.0"),
    (BENTLEY_RR, r"^RR-V12", "ESS", 12, 92.0, 84.6, "N74B68 6.75 V12"),
    (BENTLEY_RR, r"^RR-V12", "ESS", 12, 89.0, 88.3, "N74B66 6.6 V12"),

    # --- Série 5 : Allemagne / Europe de l'Est ---
    ({"alpina"}, r"^ALPINA-M30", "ESS", 6, 92.0, 86.0, "Alpina M30 3.5"),
    ({"alpina"}, r"^ALPINA-N63", "ESS", 8, 89.0, 88.3, "N63 4.4 biturbo"),
    ({"audi", "audi rs"}, r"^V6-", "DSL", 6, 83.0, 83.1, "V6 2.7 TDI"),
    ({"audi", "audi rs"}, r"^V6-3\.0-", "ESS", 6, 84.5, 89.0, "V6 3.0 TFSI"),
    ({"škoda", "skoda"}, r"^SK-OHV|^SKODA-1[023]0", "ESS", 4, 68.0, 68.0, "Škoda OHV 1.0"),
    ({"škoda", "skoda"}, r"^SK-OHV|^SKODA-1[023]0", "ESS", 4, 68.0, 72.0, "Škoda OHV 1.05"),
    ({"škoda", "skoda"}, r"^SK-OHV|^SKODA-1[023]0", "ESS", 4, 72.0, 72.0, "Škoda OHV 1.2"),
    ({"škoda", "skoda"}, r"^SK-OHV|^SKODA-1[023]0", "ESS", 4, 75.5, 72.0, "Škoda OHV 1.3"),
    ({"lada"}, r"^VAZ-FWD", "ESS", 4, 76.0, 60.6, "VAZ-2108 1.1"),
    ({"lada"}, r"^VAZ-FWD", "ESS", 4, 76.0, 71.0, "VAZ-2108 1.3"),
    ({"lada"}, r"^VAZ-FWD", "ESS", 4, 82.0, 71.0, "VAZ-21083 1.5"),
    ({"lada"}, r"^VAZ-FWD|^VAZ-1\.6", "ESS", 4, 82.0, 75.6, "VAZ-21114 1.6"),
    ({"zmz", "gaz", "uaz"}, r"^ZMZ-2[14]|^ZMZ-402", "ESS", 4, 92.0, 92.0, "ZMZ-402 2.4"),
    ({"zmz", "gaz", "uaz"}, r"^ZMZ-406", "ESS", 4, 92.0, 86.0, "ZMZ-406 2.3"),
    ({"zmz", "gaz", "uaz"}, r"^ZMZ-409", "ESS", 4, 95.5, 94.0, "ZMZ-409 2.7"),

    # --- Série 5 : divers ---
    (MOPAR | {"cummins"}, r"CUMMINS", "DSL", 6, 107.0, 124.0, "Cummins 6.7"),
    ({"am general", "hummer", "chevrolet", "gmc"}, r"^GM-6\.5", "DSL", 8, 103.0, 97.0, "GM 6.5 diesel"),
    ({"facel vega"}, r"^CHRYSLER-6\.3", "ESS", 8, 108.0, 85.9, "Chrysler B 383 (6.3)"),
    ({"facel vega"}, r"^CHRYSLER-5\.[89]", "ESS", 8, 101.6, 90.9, "Chrysler 361 / 360 (5.9)"),
    ({"mahindra"}, r"MHAWK", "DSL", 4, 85.0, 96.0, "mHawk 2.2"),
    (MAZDA, r"^MZ-FE", "ESS", 4, 86.0, 86.0, "FE 2.0"),
    ({"daewoo"}, r"^SOHC-1\.5", "ESS", 4, 76.5, 81.5, "Daewoo 1.5 SOHC"),
    (ISUZU | OPEL, r"4XE1", "ESS", 4, 80.0, 79.0, "4XE1 1.6"),
    (ISUZU, r"1\.7CDTI", "DSL", 4, 79.0, 86.0, "4EE1 1.7"),

    # --- Série 6 : Mercedes ---
    (MERCEDES, r"^M119", "ESS", 8, 92.0, 78.9, "M119 4.2"),
    (MERCEDES, r"^M119", "ESS", 8, 96.5, 85.0, "M119 5.0"),
    (MERCEDES, r"^M137", "ESS", 12, 84.0, 87.0, "M137 5.8 V12"),
    (MERCEDES, r"^M166", "ESS", 4, 80.0, 69.5, "M166 1.4"),
    (MERCEDES, r"^M166", "ESS", 4, 84.0, 72.2, "M166 1.6"),
    (MERCEDES, r"^M166", "ESS", 4, 84.0, 85.6, "M166 1.9"),
    (MERCEDES, r"^M166", "ESS", 4, 84.0, 94.6, "M166 2.1"),
    (MERCEDES, r"^M2[56][24]", "ESS", 4, 80.4, 73.7, "M252 / M264 1.5"),
    (MERCEDES, r"^M266", "ESS", 4, 83.0, 69.2, "M266 1.5"),
    (MERCEDES, r"^M266", "ESS", 4, 83.0, 78.6, "M266 1.7"),
    (MERCEDES, r"^M266", "ESS", 4, 83.0, 92.0, "M266 2.0"),
    (MERCEDES, r"^M273", "ESS", 8, 92.9, 86.3, "M273 4.7"),
    (MERCEDES, r"^M274", "ESS", 4, 83.0, 73.7, "M274 1.6"),
    (MERCEDES, r"^M274", "ESS", 4, 83.0, 92.0, "M274 2.0"),
    (MERCEDES, r"^M275|^M279", "ESS", 12, 82.0, 87.0, "M275 5.5 V12"),
    (MERCEDES, r"^M275|^M279", "ESS", 12, 82.0, 94.5, "M275 / M279 6.0 V12"),
    (MERCEDES, r"^M127", "ESS", 6, 80.0, 72.8, "M127 2.2"),
    (MERCEDES | {"ssangyong", "kgm"}, r"^OM60[156]|^MB-2\.9", "DSL", 0, 87.0, 84.0, "OM601 / OM605 / OM606 (87 × 84)"),
    (MERCEDES | {"ssangyong", "kgm"}, r"^OM60[12]|^MB-2\.9|^OM661|KORANDO-DIESEL", "DSL", 0, 89.0, 92.4, "OM601 2.3 / OM602 2.9 / OM662"),
    (MERCEDES, r"^OM604", "DSL", 4, 89.0, 86.6, "OM604 2.2"),
    (MERCEDES, r"^OM607", "DSL", 4, 76.0, 80.5, "OM607 1.5 (K9K)"),
    (MERCEDES, r"^OM612", "DSL", 5, 88.0, 88.3, "OM612 2.7"),
    (MERCEDES, r"^OM613", "DSL", 6, 88.0, 88.4, "OM613 3.2"),
    (MERCEDES, r"^OM615", "DSL", 4, 87.0, 83.6, "OM615 2.0"),
    (MERCEDES, r"^OM616", "DSL", 4, 90.9, 92.4, "OM616 2.4"),
    (MERCEDES, r"^OM626", "DSL", 4, 80.0, 79.5, "OM626 1.6 (R9M)"),
    (MERCEDES, r"^OM628", "DSL", 8, 86.0, 86.0, "OM628 4.0 V8"),

    # --- Série 6 : BMW ---
    (BMW, r"^B38", "ESS", 3, 78.0, 83.6, "B38 1.2"),
    (BMW, r"^N12|^N14", "ESS", 4, 77.0, 75.0, "N12 1.4"),
    (BMW, r"^N12|^N14", "ESS", 4, 77.0, 85.8, "N12 / N14 1.6"),
    (BMW, r"^N47C16|^N47-1\.6", "DSL", 4, 78.0, 83.6, "N47C16 1.6d"),
    (BMW, r"^M20-2\.7", "ESS", 6, 84.0, 81.0, "M20 2.7 eta"),
    (BMW, r"^M21", "DSL", 6, 80.0, 81.0, "M21 2.4d"),
    (BMW, r"^M4[023]", "ESS", 4, 84.0, 72.0, "M40 / M43 1.6"),
    (BMW, r"^M4[023]|^N42", "ESS", 4, 84.0, 81.0, "M40 / M42 / M43 / N42 1.8"),
    (BMW, r"^M41", "DSL", 4, 82.0, 82.8, "M41 1.7d"),
    (BMW, r"^M5[02]-2\.0", "ESS", 6, 80.0, 66.0, "M50 / M52 2.0"),
    (BMW, r"^M5[17]", "DSL", 6, 80.0, 82.8, "M51 / M57 2.5d"),
    (BMW, r"^M54-2\.2", "ESS", 6, 80.0, 72.0, "M54 2.2"),
    (BMW, r"^M60", "ESS", 8, 84.0, 67.6, "M60 3.0"),
    (BMW, r"^M60", "ESS", 8, 89.0, 80.0, "M60 4.0"),
    (BMW, r"^M70", "ESS", 12, 84.0, 75.0, "M70 5.0 V12"),
    (BMW, r"^M73", "ESS", 12, 85.0, 79.0, "M73 5.4 V12"),
    (BMW, r"^N73", "ESS", 12, 89.0, 80.0, "N73 6.0 V12"),
    (BMW | {"mclaren"}, r"^N74|^S70|BMW-S70", "ESS", 12, 89.0, 88.3, "N74 6.6 V12"),
    (BMW | {"mclaren"}, r"S70", "ESS", 12, 86.0, 87.0, "S70/2 6.1 V12"),

    # --- Série 6 : Ford ---
    (FORDX, r"POWERSTROKE", "DSL", 8, 99.0, 108.0, "Power Stroke 6.7"),
    (FORDX, r"^DURATORQ-3\.2", "DSL", 5, 89.9, 100.8, "Duratorq 3.2 (5 cyl.)"),
    (FORDX, r"^DV4", "DSL", 4, 73.7, 82.0, "DV4 1.4"),
    (FORDX, r"^ENDURA", "DSL", 4, 82.5, 82.0, "Endura-D 1.8"),
    (FORDX, r"^DRAGON", "ESS", 3, 84.0, 90.0, "Dragon 1.5"),
    (FORDX, r"^DURATEC30", "ESS", 6, 89.0, 79.5, "Duratec 30 (3.0)"),
    (FORDX, r"VULCAN", "ESS", 6, 89.0, 80.0, "Vulcan 3.0"),
    (FORDX, r"FORD-HSC", "ESS", 4, 93.5, 83.9, "HSC 2.3"),
    (FORDX, r"FORD-SPI", "ESS", 4, 84.8, 88.0, "Split Port 2.0"),
    (FORDX, r"^VOODOO|^PREDATOR", "ESS", 8, 94.0, 93.0, "Voodoo / Predator 5.2"),
    (FORDX, r"^TRINITY", "ESS", 8, 93.5, 105.8, "Trinity 5.8"),
    (FORDX, r"FORD-HO-5\.0", "ESS", 8, 101.6, 76.2, "Windsor 302 HO (5.0)"),
    (FORDX, r"^KENT-1\.5", "ESS", 4, 80.98, 72.75, "Kent 1.5"),

    # --- Série 6 : Porsche ---
    (PORSCHE | {"seat"}, r"^547|PORSCHE-547", "ESS", 4, 85.0, 66.0, "547 1.5 (4 ACT)"),
    (PORSCHE, r"^616", "ESS", 4, 82.5, 74.0, "616 1.6"),
    (PORSCHE, r"^930|^M30-3\.3", "ESS", 6, 97.0, 74.4, "930 Turbo 3.3"),
    (PORSCHE, r"^930", "ESS", 6, 95.0, 70.4, "930 Turbo 3.0"),
    (PORSCHE, r"^911SC", "ESS", 6, 95.0, 70.4, "911 SC 3.0"),
    (PORSCHE, r"^931|^EA831", "ESS", 4, 86.5, 84.4, "EA831 / 931 2.0 (924)"),
    (PORSCHE, r"^959", "ESS", 6, 95.0, 67.0, "959 2.85 biturbo"),
    (PORSCHE, r"^918", "ESS", 8, 95.0, 81.0, "918 4.6 V8"),
    (PORSCHE, r"^980", "ESS", 10, 98.0, 76.0, "980 5.7 V10 (Carrera GT)"),
    (PORSCHE, r"^T4-", "ESS", 4, 90.0, 66.0, "Type 4 1.7"),
    (PORSCHE, r"^T4-", "ESS", 4, 93.0, 66.0, "Type 4 1.8"),
    (PORSCHE, r"^T4-", "ESS", 4, 94.0, 71.0, "Type 4 2.0"),
    (PORSCHE, r"^TDI-", "DSL", 8, 83.0, 91.4, "V8 4.0 TDI"),
    (PORSCHE, r"^TDI-", "DSL", 8, 83.0, 95.5, "V8 4.2 TDI"),

    # --- Série 6 : GM ---
    (GMX, r"^L5P", "DSL", 8, 103.0, 99.0, "Duramax L5P 6.6"),
    (GMX, r"^L83", "ESS", 8, 96.0, 92.0, "L83 5.3"),
    (GMX, r"^L96|^L76", "ESS", 8, 101.6, 92.0, "L96 / L76 6.0"),
    (GMX, r"^LB4|^LV3", "ESS", 6, 99.6, 92.0, "EcoTec3 4.3 V6"),
    (GMX, r"^LF1", "ESS", 6, 86.0, 85.6, "LF1 3.0 V6"),
    (GMX, r"^LL8", "ESS", 6, 93.0, 102.0, "Atlas LL8 4.2"),
    (GMX, r"^LLR", "ESS", 5, 95.5, 102.0, "Atlas LLR 3.7 (5 cyl.)"),
    (GMX, r"^LLV", "ESS", 4, 95.5, 102.0, "Atlas LLV 2.9"),
    (GMX, r"^LY2", "ESS", 8, 96.0, 83.0, "Vortec 4.8"),
    (GMX, r"^LT5-5\.7", "ESS", 8, 99.0, 93.0, "LT5 5.7 (ZR-1)"),
    (GMX, r"VORTEC-4\.3", "ESS", 6, 101.6, 88.4, "Vortec 4.3 V6"),
    (GMX, r"^VOLTEC-1\.4", "ESS", 4, 73.4, 82.6, "Voltec 1.4"),
    (GMX, r"^STOVEBOLT", "ESS", 6, 90.5, 101.6, "Stovebolt 235 (3.9)"),
    (GMX, r"^ECOTEC-2\.2", "ESS", 4, 86.0, 94.6, "Ecotec 2.2 (L61)"),
    (GMX, r"^B12D", "ESS", 4, 69.7, 78.6, "B12D 1.2"),
    (GMX, r"^NORTHSTAR-4\.4", "ESS", 8, 89.0, 88.0, "Northstar 4.4 compresseur"),

    # --- Série 6 : Toyota / Daihatsu ---
    (TOYOTA | {"bmw"}, r"^B58", "ESS", 6, 82.0, 94.6, "B58 3.0"),
    (TOYOTA, r"^B48", "ESS", 4, 82.0, 94.6, "B48 2.0"),
    (TOYOTA, r"^1FZ", "ESS", 6, 100.0, 95.0, "1FZ 4.5"),
    (TOYOTA | {"daihatsu"}, r"^1SZ", "ESS", 4, 69.0, 66.7, "1SZ 1.0"),
    (TOYOTA | {"daihatsu"}, r"^2SZ", "ESS", 4, 72.0, 80.5, "2SZ 1.3"),
    (TOYOTA | {"daihatsu"}, r"^3SZ", "ESS", 4, 72.0, 91.8, "3SZ 1.5"),
    (TOYOTA, r"^1WW", "DSL", 4, 78.0, 83.6, "1WW 1.6d"),
    (TOYOTA, r"^2WW", "DSL", 4, 84.0, 90.0, "2WW 2.0d"),
    (TOYOTA, r"^1WZ", "DSL", 4, 82.2, 88.0, "1WZ 1.9d (DW8)"),
    (TOYOTA, r"^DV4", "DSL", 4, 73.7, 82.0, "1ND-DV4 1.4d"),
    (TOYOTA, r"^2C", "DSL", 4, 86.0, 85.0, "2C 2.0d"),
    (TOYOTA, r"^2L", "DSL", 4, 92.0, 92.0, "2L 2.4d"),
    (TOYOTA, r"^3B", "DSL", 4, 102.0, 105.0, "3B 3.4d"),
    (TOYOTA, r"^2H|^12H", "DSL", 6, 91.0, 102.0, "2H / 12H-T 4.0d"),
    (TOYOTA, r"^2F", "ESS", 6, 94.0, 101.6, "2F 4.2"),
    (TOYOTA, r"^3ZZ", "ESS", 4, 79.0, 81.5, "3ZZ 1.6"),
    (TOYOTA, r"^4ZZ", "ESS", 4, 79.0, 71.3, "4ZZ 1.4"),
    (TOYOTA | {"lotus"}, r"^2ZZ", "ESS", 4, 82.0, 85.0, "2ZZ 1.8"),
    (TOYOTA, r"^2TZ", "ESS", 4, 95.0, 86.0, "2TZ 2.4"),
    (TOYOTA, r"^4E", "ESS", 4, 74.0, 77.4, "4E 1.3"),
    (TOYOTA, r"^5E|TOY-5E", "ESS", 4, 74.0, 87.0, "5E 1.5"),
    (TOYOTA, r"^7A|TOYOTA-7A", "ESS", 4, 81.0, 86.0, "7A 1.8"),
    (TOYOTA, r"TOYOTA-4A", "ESS", 4, 81.0, 77.0, "4A 1.6"),
    (TOYOTA, r"^5M", "ESS", 6, 83.0, 85.0, "5M 2.8"),
    (TOYOTA, r"^7M", "ESS", 6, 83.0, 91.0, "7M 3.0"),
    (TOYOTA, r"^1G", "ESS", 6, 75.0, 75.0, "1G 2.0"),
    (TOYOTA, r"^1LR", "ESS", 10, 88.0, 79.0, "1LR 4.8 V10 (LFA)"),
    (TOYOTA, r"^3GR", "ESS", 6, 87.5, 83.0, "3GR 3.0 V6"),
    (TOYOTA, r"^4GR", "ESS", 6, 83.0, 77.0, "4GR 2.5 V6"),
    (TOYOTA, r"^8AR", "ESS", 4, 86.0, 86.0, "8AR 2.0 turbo"),
    (TOYOTA | SUBARU, r"^FA20", "ESS", 4, 86.0, 86.0, "FA20 2.0"),
    (TOYOTA | SUBARU, r"^FA24", "ESS", 4, 94.0, 86.0, "FA24 2.4"),
    (TOYOTA, r"^G16E", "ESS", 3, 87.5, 89.7, "G16E 1.6 turbo"),
    (TOYOTA | {"daihatsu"}, r"^1KR", "ESS", 3, 71.0, 83.9, "1KR 1.0"),
    (TOYOTA | {"daihatsu", "aston martin"}, r"1NR", "ESS", 4, 72.5, 80.5, "1NR 1.33"),
    ({"daihatsu"}, r"^KF", "ESS", 3, 63.0, 70.4, "KF 0.66"),
    ({"daihatsu"}, r"^EF", "ESS", 3, 68.0, 60.5, "EF 0.66"),
    ({"daihatsu"}, r"^(DAIHATSU-)?CB", "ESS", 3, 76.0, 73.0, "CB 1.0"),
    ({"daihatsu"}, r"^EJ", "ESS", 3, 72.0, 81.0, "EJ 1.0"),

    # --- Série 6 : Nissan ---
    (NISSAN, r"^L16", "ESS", 4, 83.0, 73.7, "L16 1.6"),
    (NISSAN, r"^L20B", "ESS", 4, 85.0, 86.0, "L20B 2.0"),
    (NISSAN, r"^Z20", "ESS", 4, 84.0, 92.0, "Z20 2.0"),
    (NISSAN, r"^CA18", "ESS", 4, 83.0, 83.6, "CA18 1.8"),
    (NISSAN, r"^CD20", "DSL", 4, 84.5, 88.0, "CD20 2.0d"),
    (NISSAN, r"^CG13", "ESS", 4, 71.0, 84.0, "CG13 1.3"),
    (NISSAN, r"^CG10", "ESS", 4, 71.0, 63.0, "CG10 1.0"),
    (NISSAN, r"^GA14", "ESS", 4, 73.6, 81.8, "GA14 1.4"),
    (NISSAN, r"^KA24", "ESS", 4, 89.0, 96.0, "KA24 2.4"),
    (NISSAN, r"^QG15", "ESS", 4, 73.6, 88.0, "QG15 1.5"),
    (NISSAN, r"^RD28", "DSL", 6, 85.0, 83.0, "RD28 2.8d"),
    (NISSAN, r"^TD27", "DSL", 4, 96.0, 92.0, "TD27 2.7d"),
    (NISSAN, r"^TD42", "DSL", 6, 96.0, 96.0, "TD42 4.2d"),
    (NISSAN, r"^TB48", "ESS", 6, 100.0, 102.0, "TB48 4.8"),
    (NISSAN, r"^VG30|NISSAN-VG30", "ESS", 6, 87.0, 83.0, "VG30 3.0 V6"),
    (NISSAN, r"NISSAN-VG33", "ESS", 6, 91.5, 83.0, "VG33 3.3 V6"),
    (NISSAN, r"^ZD30", "DSL", 4, 96.0, 102.0, "ZD30 3.0d"),
    (NISSAN, r"^VQ25", "ESS", 6, 85.0, 73.3, "VQ25 2.5 V6"),
    (NISSAN, r"^VR30", "ESS", 6, 86.0, 86.0, "VR30 3.0 V6 biturbo"),
    (NISSAN, r"^RB30", "ESS", 6, 86.0, 86.0, "RB30 3.0"),
    (NISSAN, r"SD33", "DSL", 6, 83.0, 100.0, "SD33 3.3d"),
    (NISSAN | RENAULT, r"^HRA2|^H5H", "ESS", 4, 72.2, 73.1, "HRA2 / H5Ft 1.2 turbo"),

    # --- Série 6 : Honda ---
    (HONDA, r"^B17A", "ESS", 4, 81.0, 81.5, "B17A 1.7"),
    (HONDA, r"^(HONDA-)?C25", "ESS", 6, 84.0, 75.0, "C25 2.5 V6"),
    (HONDA, r"^(HONDA-)?C27", "ESS", 6, 87.0, 75.0, "C27 2.7 V6"),
    (HONDA, r"^G25", "ESS", 5, 85.0, 86.4, "G25 2.5 (5 cyl.)"),
    (HONDA, r"^R20", "ESS", 4, 81.0, 96.9, "R20 2.0"),
    (HONDA, r"H23", "ESS", 4, 87.0, 95.0, "H23 2.3"),
    (HONDA, r"^N22", "DSL", 4, 85.0, 96.9, "N22 2.2 i-CTDi"),

    # --- Série 6 : Opel ---
    (OPEL, r"^B16DTH", "DSL", 4, 79.7, 80.1, "B16DTH 1.6 CDTI"),
    (OPEL, r"^X25XE", "ESS", 6, 81.6, 79.6, "X25XE 2.5 V6"),
    (OPEL, r"^X30XE", "ESS", 6, 86.0, 85.0, "X30XE 3.0 V6"),
    (OPEL, r"^Y32SE", "ESS", 6, 87.5, 88.0, "Y32SE 3.2 V6"),
    (OPEL, r"CIH-2\.4", "ESS", 4, 95.0, 85.0, "CIH 2.4"),
    (OPEL, r"^OPEL-2\.3TD", "DSL", 4, 92.0, 85.0, "23D 2.3 (TD)"),

    # --- Série 6 : Mazda ---
    (MAZDA, r"^MZ-KF", "ESS", 6, 78.0, 69.6, "KF 2.0 V6"),
    (MAZDA, r"^MZ-K8", "ESS", 6, 75.0, 69.6, "K8 1.8 V6"),
    (MAZDA, r"KL-2\.5", "ESS", 6, 84.5, 74.2, "KL 2.5 V6"),
    (MAZDA, r"^MZ-KJ", "ESS", 6, 80.3, 74.2, "KJ 2.3 V6 Miller"),
    (MAZDA, r"^MZ-JE", "ESS", 6, 90.0, 77.0, "JE 3.0 V6"),
    (MAZDA, r"MAZDA-B6", "ESS", 4, 78.0, 83.6, "B6 1.6"),
    (MAZDA, r"MAZDA-BP", "ESS", 4, 83.0, 85.0, "BP 1.8"),
    (MAZDA, r"MAZDA-F2", "ESS", 4, 86.0, 94.0, "F2 2.2"),
    (MAZDA, r"MAZDA-FS", "ESS", 4, 83.0, 92.0, "FS 2.0"),
    (MAZDA, r"^MZ-RF", "DSL", 4, 86.0, 86.0, "RF 2.0d"),
    (MAZDA, r"^MZ-Z5", "ESS", 4, 78.0, 78.4, "Z5 1.5"),

    # --- Série 6 : VW / Audi ---
    (VAG, r"^EA390", "ESS", 5, 81.0, 90.2, "VR5 2.3"),
    (VAG, r"^V10-5\.0TDI", "DSL", 10, 81.0, 95.5, "V10 5.0 TDI"),
    ({"audi", "audi rs"}, r"^V10-5\.0TFSI", "ESS", 10, 84.5, 89.0, "V10 5.0 TFSI (RS6)"),
    ({"audi", "audi rs"}, r"^V12-6\.0TDI", "DSL", 12, 83.0, 91.4, "V12 6.0 TDI"),
    (VAG, r"^V6-2\.8", "ESS", 6, 82.5, 86.4, "V6 2.8 30V"),
    ({"volkswagen"}, r"^V6-2\.5TDI", "DSL", 6, 78.3, 86.4, "V6 2.5 TDI"),
    ({"volkswagen"}, r"^V8-4\.2", "ESS", 8, 84.5, 92.8, "V8 4.2 40V"),
    (VAG, r"^W8", "ESS", 8, 84.0, 90.2, "W8 4.0"),
    (VAG, r"^WBX", "ESS", 4, 94.0, 69.0, "Wasserboxer 1.9"),
    (VAG, r"^WBX", "ESS", 4, 94.0, 76.0, "Wasserboxer 2.1"),
    (VAG, r"^K70-1\.6", "ESS", 4, 82.0, 76.0, "K70 1.6"),
    (VAG, r"^EA180", "DSL", 4, 79.5, 86.4, "EA180 1.7 SDI"),
    (VAG, r"^EA113-2\.0", "", 4, 82.5, 92.8, "EA113 2.0"),
    ({"audi", "audi rs"}, r"^5C-2\.5TDI", "DSL", 5, 81.0, 95.5, "R5 2.5 TDI"),
    ({"audi", "audi rs"}, r"^3\.0TFSI", "ESS", 6, 84.5, 89.0, "V6 3.0 TFSI"),
    ({"audi", "audi rs"}, r"^NG$|^AUDI-5C-2\.3", "ESS", 5, 82.5, 86.4, "Audi 5 cyl. 2.3"),
    ({"audi", "audi rs"}, r"^EA831", "ESS", 4, 86.5, 84.4, "EA831 2.0"),
    ({"audi", "audi rs"}, r"^AUDI-5C-2\.0", "ESS", 5, 81.0, 77.4, "Audi 5 cyl. 2.0"),

    # --- Série 6 : PSA / Renault ---
    (PSA, r"^XUD11", "DSL", 4, 85.0, 92.0, "XUD11 2.1"),
    (PSA, r"^DK5|CIT-M-2\.5", "", 4, 93.0, 92.0, "CX 2.5 (DK5 / M25)"),
    (PSA, r"^TUD3", "DSL", 4, 75.0, 77.0, "TUD3 1.4d"),
    (PSA, r"^TUD5", "DSL", 4, 77.0, 82.0, "TUD5 1.5d"),
    (PSA, r"^XD3", "DSL", 4, 94.0, 90.0, "XD3 2.5d"),
    (PSA, r"^XW7", "ESS", 4, 72.0, 69.0, "XW7 1.1"),
    (PSA, r"^ET3", "ESS", 4, 75.0, 77.0, "ET3 / TU3 1.4"),
    (PSA, r"^EC5", "ESS", 4, 78.5, 82.0, "EC5 1.6"),
    (RENAULT | PSA, r"^J6R", "ESS", 4, 88.0, 82.0, "J6R 2.0"),
    (RENAULT, r"^J7R", "ESS", 4, 88.0, 82.0, "J7R 2.0"),
    (RENAULT, r"^J8S", "DSL", 4, 86.0, 89.0, "J8S 2.1d"),
    (RENAULT, r"^F2N|^FR-F2N", "ESS", 4, 81.0, 83.5, "F2N 1.7"),
    (RENAULT, r"^F3N", "ESS", 4, 81.0, 83.5, "F3N 1.7"),
    (RENAULT, r"^F[37]P", "ESS", 4, 82.0, 83.5, "F3P / F7P 1.8"),
    (RENAULT, r"^F2R", "ESS", 4, 82.7, 93.0, "F2R 2.0"),
    (RENAULT, r"^F8M", "DSL", 4, 78.0, 83.5, "F8M 1.6d"),
    (RENAULT, r"^G8T", "DSL", 4, 87.0, 92.0, "G8T 2.2d"),
    (RENAULT, r"^E5F", "ESS", 4, 75.8, 64.9, "E5F 1.2 (Energy)"),
    (RENAULT, r"^E7J", "ESS", 4, 75.8, 77.0, "E7J 1.4 (Energy)"),
    (RENAULT, r"^C3G", "ESS", 4, 69.0, 76.8, "C3G 1.2"),
    (RENAULT, r"^H4D", "", 3, 72.2, 81.3, "H4D 1.0"),
    (RENAULT, r"^H4M", "ESS", 4, 78.0, 83.6, "H4M 1.6"),
    (RENAULT, r"^HR18", "ESS", 4, 80.0, 89.0, "HR18 1.8"),
    (RENAULT, r"^A5L|CLEON-ALU-1\.4", "ESS", 4, 77.0, 84.0, "Cléon-Alu 1.6"),
    (RENAULT, r"^N7Q", "ESS", 4, 85.0, 88.0, "N7Q 2.0 (Volvo)"),
    (RENAULT, r"^N7U", "ESS", 5, 83.0, 93.2, "N7U 2.5 (Volvo B5254)"),

    # --- Série 6 : Suzuki / Mitsubishi / Subaru / Isuzu ---
    (SUZUKI, r"G10", "ESS", 3, 74.0, 77.0, "G10 1.0"),
    (SUZUKI, r"G13", "ESS", 4, 74.0, 75.5, "G13 1.3"),
    (SUZUKI, r"F10A", "ESS", 4, 65.5, 72.0, "F10A 1.0"),
    (SUZUKI, r"^F6A", "ESS", 3, 65.0, 66.0, "F6A 0.66"),
    (SUZUKI, r"^H20", "ESS", 6, 78.0, 69.7, "H20 2.0 V6"),
    (SUZUKI, r"^H25", "ESS", 6, 84.0, 75.0, "H25 2.5 V6"),
    (SUZUKI, r"^H27", "ESS", 6, 88.0, 75.0, "H27 2.7 V6"),
    (SUZUKI, r"^K15", "ESS", 4, 74.0, 85.0, "K15 1.5"),
    (SUZUKI, r"K10", "ESS", 3, 73.0, 79.5, "K10 1.0"),
    (SUZUKI, r"^Z12E", "ESS", 3, 74.0, 92.0, "Z12E 1.2"),
    (MITSU, r"^4G32", "ESS", 4, 76.9, 86.0, "4G32 1.6"),
    (MITSU, r"^4G54", "ESS", 4, 91.1, 98.0, "4G54 2.6"),
    (MITSU, r"^4D55", "DSL", 4, 91.1, 88.0, "4D55 2.3d"),
    (MITSU, r"^4M40", "DSL", 4, 95.0, 100.0, "4M40 2.8d"),
    (MITSU, r"^4N14", "DSL", 4, 86.0, 94.8, "4N14 2.2d"),
    (MITSU, r"^6A12", "ESS", 6, 78.4, 69.0, "6A12 2.0 V6"),
    (MITSU, r"^6A13", "ESS", 6, 81.0, 80.8, "6A13 2.5 V6"),
    (MITSU, r"^6G74", "ESS", 6, 93.0, 85.8, "6G74 3.5 V6"),
    (MITSU, r"^6G75", "ESS", 6, 95.0, 90.0, "6G75 3.8 V6"),
    (MITSU, r"^4A91|^4B40", "ESS", 4, 75.0, 84.8, "4A91 / 4B40 1.5"),
    (MITSU, r"^4A91", "ESS", 4, 75.0, 75.4, "4A90 / 4A91 1.3"),
    (SUBARU, r"^EA7", "ESS", 4, 92.0, 60.0, "EA71 1.6"),
    (SUBARU, r"^EA8", "ESS", 4, 92.0, 67.0, "EA81 / EA82 1.8"),
    (SUBARU, r"^EG33", "ESS", 6, 97.0, 75.0, "EG33 3.3"),
    (SUBARU, r"^ER27", "ESS", 6, 92.0, 67.0, "ER27 2.7"),
    (ISUZU, r"^4JG2", "DSL", 4, 95.4, 107.0, "4JG2 3.1"),
    (ISUZU, r"^4JH1|^4JX1", "DSL", 4, 95.4, 104.9, "4JH1 / 4JX1 3.0"),
    (ISUZU, r"^4KH1", "DSL", 4, 95.4, 87.4, "4KH1 2.5"),
    (ISUZU, r"^4ZD1", "ESS", 4, 89.3, 90.0, "4ZD1 2.3"),
    (ISUZU, r"^4ZE1", "ESS", 4, 92.6, 95.0, "4ZE1 2.6"),
    (ISUZU, r"4FB1", "DSL", 4, 84.0, 82.0, "4FB1 1.8d"),
    (ISUZU, r"^C223", "DSL", 4, 88.0, 92.0, "C223 2.2d"),
    (ISUZU, r"^G180|4ZB1", "ESS", 4, 84.0, 82.0, "G180 / 4ZB1 1.8"),
    (ISUZU, r"^G200|^4ZC1", "ESS", 4, 88.0, 82.0, "G200 / 4ZC1 2.0"),
    (ISUZU, r"4XC1", "ESS", 4, 77.0, 79.0, "4XC1 1.5"),

    # --- Série 6 : Volvo / SsangYong ---
    (VOLVO, r"^B14", "ESS", 4, 76.0, 77.0, "B14 1.4"),
    (VOLVO, r"^B172|^B18F", "ESS", 4, 81.0, 83.5, "B172 / B18F 1.7"),
    (VOLVO, r"^B23", "ESS", 4, 96.0, 80.0, "B23 2.3"),
    (VOLVO, r"^B4204S", "ESS", 4, 83.0, 90.0, "B4204S 2.0"),
    (VOLVO, r"^B6304", "ESS", 6, 83.0, 90.0, "B6304 2.9"),
    (VOLVO, r"^D24", "DSL", 6, 76.5, 86.4, "D24 2.4 (6 cyl.)"),
    (VOLVO, r"^D5252T", "DSL", 5, 81.0, 95.5, "D5252T 2.5"),
    (VOLVO, r"^F[89]Q", "DSL", 4, 80.0, 93.0, "F8Q / F9Q 1.9"),
    ({"ssangyong", "kgm"}, r"^D20DT", "DSL", 4, 86.2, 86.0, "D20DT 2.0 e-XDi"),
    ({"ssangyong", "kgm"}, r"^D27DT|2\.7XDI", "DSL", 5, 86.2, 92.4, "D27DT 2.7 XDi"),
    ({"ssangyong", "kgm"}, r"^G20-|KORANDO-2\.0", "ESS", 4, 89.9, 78.7, "G20 2.0 (M161)"),
    ({"ssangyong", "kgm"}, r"MUSSO-2\.3", "ESS", 4, 90.9, 88.4, "G23 2.3 (M161)"),

    # --- Série 7 : constructeurs chinois (valeurs vérifiées par recherche web) ---
    ({"geely", "lynk & co", "lynk&co", "proton"}, r"^JLH-4G20", "ESS", 4, 82.0, 93.2, "Geely JLH-4G20TD 2.0 turbo"),
    ({"geely", "lynk & co", "lynk&co", "proton"}, r"^JLH-3G15", "ESS", 3, 82.0, 94.6, "Geely JLH-3G15TD 1.5 turbo"),
    ({"geely"}, r"^JLD-4G20", "ESS", 4, 85.0, 88.0, "Geely JLD-4G20 2.0"),
    ({"geely"}, r"^JLD-4G24", "ESS", 4, 87.0, 100.0, "Geely JLD-4G24 2.4"),
    ({"chery", "omoda", "jaecoo", "exeed", "dr"}, r"ACTECO-1\.5|E4T15|E4G15", "ESS", 4, 77.0, 80.5, "Chery Acteco E4T15 1.5"),
    ({"chery", "omoda", "jaecoo", "exeed", "dr"}, r"1\.5TGDI-(P?HEV)|TIGGO-8-PHEV|H4J15", "ESS", 4, 72.0, 92.0, "Chery SQRH4J15 1.5 TGDI hybride"),
    ({"great wall", "haval", "gwm", "tank", "wey", "ora"}, r"GW4B15|^GWM-1\.5T", "ESS", 4, 76.0, 82.6, "GWM GW4B15 1.5 turbo"),
    ({"byd", "denza"}, r"^BYD-DMI-1\.5-|BYD472", "ESS", 4, 72.0, 92.0, "BYD472QA 1.5 (Xiaoyun)"),
    ({"saic", "mg", "maxus", "roewe"}, r"^SAIC-(E1-)?1\.5T|15E4E", "ESS", 4, 74.0, 86.6, "SAIC 15E4E 1.5 turbo"),

    # --- Série 8 : compétition (cotes réglementaires) et compléments ---
    (TOUTES_MARQUES, r"F1-V6-1\.6T|F1-.*V6-1\.6T", "ESS", 6, 80.0, 53.0, "F1 V6 1.6 turbo hybride (alésage réglementaire 80 mm)"),
    (TOUTES_MARQUES, r"F1-V8-2\.4|F1-.*V8-2\.4", "ESS", 8, 98.0, 39.77, "F1 V8 2.4 (alésage réglementaire 98 mm)"),
    (TOUTES_MARQUES, r"COSWORTH-DFV|^F1-.*DFV", "ESS", 8, 85.67, 64.8, "Cosworth DFV 3.0"),
    (HYUNDAI, r"^SIRIUS", "ESS", 4, 81.5, 86.0, "Sirius 1.8 (4G67)"),
    (HYUNDAI, r"^SIRIUS", "ESS", 4, 85.0, 88.0, "Sirius 2.0 (4G63)"),
    (HYUNDAI, r"^ORION", "ESS", 4, 71.0, 82.0, "Orion 1.3 (4G13)"),
    (HYUNDAI, r"^ORION", "ESS", 4, 75.5, 82.0, "Orion 1.5 (4G15)"),
    (HYUNDAI, r"^ALPHA", "ESS", 4, 75.5, 83.5, "Alpha 1.5"),
    (HYUNDAI, r"^A-2\.5CRDI", "DSL", 4, 91.0, 96.0, "A 2.5 CRDi (D4CB)"),
    (HYUNDAI, r"^J3-2\.9CRDI", "DSL", 4, 97.1, 99.0, "J3 2.9 CRDi"),
    (HYUNDAI, r"^LAMBDA-3\.5", "ESS", 6, 92.0, 87.0, "Lambda 3.5 V6"),
    (HYUNDAI | MITSU, r"CYCLONE-3\.0|6G72", "ESS", 6, 91.1, 76.0, "Cyclone 3.0 V6 (6G72)"),
    (MAZDA, r"^MZR-1\.3", "ESS", 4, 78.0, 69.7, "MZR 1.3 (ZJ)"),
    (MAZDA, r"^MZR-1\.5", "ESS", 4, 78.0, 78.4, "MZR 1.5 (ZY)"),
    ({"saab"}, r"^B-204|^B-234", "ESS", 4, 90.0, 78.0, "B204 2.0"),
    ({"saab"}, r"^B-234", "ESS", 4, 90.0, 90.0, "B234 2.3"),
    ({"saab", "cadillac"}, r"^B-207|^SAAB-2\.0T", "ESS", 4, 86.0, 86.0, "B207 2.0"),
    ({"saab", "cadillac"}, r"SAAB-V6-2\.8T|XWD-TURBO", "ESS", 6, 89.0, 74.8, "B284 2.8 V6 turbo (LP9)"),
    ({"saab"} | FORDX, r"^V4-1700|FORD-V4", "ESS", 4, 90.0, 58.86, "Ford V4 1.5"),
    ({"saab"} | FORDX, r"^V4-1700|FORD-V4", "ESS", 4, 90.0, 66.8, "Ford V4 1.7"),
    (FIAT, r"^STRATOS", "ESS", 6, 92.5, 60.0, "Dino 2.4 V6 (Stratos)"),
    (FIAT, r"^FLAVIA-B4", "ESS", 4, 82.0, 71.0, "Flavia boxer 1.5"),
    (FIAT, r"^FLAVIA-B4", "ESS", 4, 88.0, 74.0, "Flavia boxer 1.8"),
    (FIAT, r"^FLAVIA-B4", "ESS", 4, 89.0, 80.0, "Flavia boxer 2.0"),
    (FIAT, r"^GAMMA-B4", "ESS", 4, 91.5, 76.0, "Gamma boxer 2.0"),
    (FIAT, r"^GAMMA-B4", "ESS", 4, 102.0, 76.0, "Gamma boxer 2.5"),
    (MASERATI | PSA, r"C114", "ESS", 6, 87.0, 75.0, "C114 2.7 V6"),
    (MASERATI | PSA, r"C114", "ESS", 6, 91.6, 75.0, "C114 3.0 V6"),
    ({"lotus"}, r"^LOTUS-907|^LOTUS-920", "ESS", 4, 95.25, 69.85, "Lotus 907 / 920 2.0"),
    ({"lotus"}, r"^LOTUS-91[02]|^ESPRIT-2\.2|^LOTUS-2\.2", "ESS", 4, 95.28, 76.2, "Lotus 910 / 912 2.2"),
    ({"lotus"}, r"^LOTUS-918", "ESS", 8, 83.0, 81.0, "Lotus 918 3.5 V8"),
    ({"lotus"} | FORDX, r"^LOTUS-TC|LOTUS-KENT|^ELAN-1\.6", "ESS", 4, 82.55, 72.75, "Lotus Twin Cam 1.6"),
    (JLR | FORDX, r"^AJD-V6", "DSL", 6, 81.0, 88.0, "AJD-V6 2.7d (Lion)"),
    (BENTLEY_RR, r"TURBOR", "ESS", 8, 104.14, 99.06, "L410 6.75"),
    (GMX, r"^CAD-HT", "ESS", 8, 88.0, 84.0, "HT 4100 (4.1)"),
    (GMX, r"^CAD-HT", "ESS", 8, 92.0, 84.0, "HT 4500 (4.5)"),
    (GMX, r"^CAD-HT", "ESS", 8, 92.0, 92.0, "HT 4900 (4.9)"),

    # --- Série 9 : compléments marques courantes ---
    (TOYOTA, r"^22R", "ESS", 4, 92.0, 89.0, "22R 2.4"),
    (TOYOTA, r"^2RZ", "ESS", 4, 95.0, 86.0, "2RZ 2.4"),
    (TOYOTA, r"^3RZ|^2TR", "ESS", 4, 95.0, 95.0, "3RZ / 2TR 2.7"),
    (TOYOTA, r"^3UR", "ESS", 8, 94.0, 102.0, "3UR 5.7 V8"),
    (TOYOTA, r"^3VZ", "ESS", 6, 87.5, 82.0, "3VZ 3.0 V6"),
    (TOYOTA, r"^5S", "ESS", 4, 87.1, 91.0, "5S 2.2"),
    (TOYOTA, r"^4M", "ESS", 6, 80.0, 85.0, "4M 2.6"),
    (TOYOTA, r"TOY-1GZ", "ESS", 12, 81.0, 80.8, "1GZ 5.0 V12"),
    (TOYOTA, r"TOY-3A", "ESS", 4, 77.5, 77.0, "3A 1.5"),
    (TOYOTA, r"TOY-2L", "DSL", 4, 92.0, 92.0, "2L 2.4d"),
    (NISSAN, r"^A12", "ESS", 4, 73.0, 70.6, "A12 1.2"),
    (NISSAN, r"^A14", "ESS", 4, 76.0, 77.0, "A14 1.4"),
    (NISSAN, r"^FJ20", "ESS", 4, 89.0, 80.0, "FJ20 2.0"),
    (NISSAN, r"^L24", "ESS", 6, 83.0, 73.7, "L24 2.4"),
    (NISSAN, r"^L26", "ESS", 6, 83.0, 79.0, "L26 2.6"),
    (NISSAN, r"^L28", "ESS", 6, 86.0, 79.0, "L28 2.8"),
    (NISSAN, r"^RB20", "ESS", 6, 78.0, 69.7, "RB20 2.0"),
    (NISSAN, r"^RB25", "ESS", 6, 86.0, 71.7, "RB25 2.5"),
    (NISSAN, r"^S20", "ESS", 6, 82.0, 62.8, "S20 2.0"),
    (NISSAN, r"^VQ20", "ESS", 6, 76.0, 73.3, "VQ20 2.0 V6"),
    (NISSAN, r"^VQ30", "ESS", 6, 93.0, 73.3, "VQ30 3.0 V6"),
    (NISSAN, r"VQ-3\.5|^VQ35", "ESS", 6, 95.5, 81.4, "VQ35 3.5 V6"),
    (NISSAN, r"^VH45", "ESS", 8, 93.0, 82.7, "VH45 4.5 V8"),
    (NISSAN, r"^MA10", "ESS", 4, 68.0, 68.0, "MA10 1.0"),
    (HONDA, r"^CVCC-1\.5", "ESS", 4, 74.0, 86.5, "CVCC 1.5"),
    (VAG | {"cupra"}, r"^TSI-1\.4|^1\.4-EHYBRID", "ESS", 4, 74.5, 80.0, "EA211 1.4 TSI"),
    (VAG, r"VW-VR6-3\.6", "ESS", 6, 89.0, 96.4, "VR6 3.6"),
    (VAG, r"VW-EA827-1\.9-5C", "ESS", 5, 79.5, 77.4, "5 cyl. 1.9"),
    (VAG, r"^TYPE-1-1\.2", "ESS", 4, 77.0, 64.0, "Boxer VW 1.2"),
    (VAG, r"^TYPE-4-1\.7", "ESS", 4, 90.0, 66.0, "Type 4 1.7"),
    (VAG, r"^D-1\.[56]$|^AUDI-1\.6T?D|^AUDI-5C-2\.0T?D", "DSL", 0, 76.5, 86.4, "EA827 diesel 1.6 / 5 cyl. 2.0"),
    (VAG, r"^D-1\.5$", "DSL", 4, 76.5, 80.0, "EA827 diesel 1.5"),
    (VAG, r"^AUDI-1\.9TD|^AUDI-5C-2\.4D", "DSL", 0, 79.5, 95.5, "EA827 diesel 1.9 / 5 cyl. 2.4"),
    (PSA, r"^PSA-ES9", "ESS", 6, 87.0, 82.6, "ES9 3.0 V6"),
    (PSA | FORDX, r"^PUMA-2\.2", "DSL", 4, 86.0, 94.6, "Puma 2.2"),
    (PSA, r"^XN1", "ESS", 4, 88.0, 81.0, "XN1 2.0"),
    (PSA | {"ds"}, r"^PURETECH-(180|225|300)|C5-AIR-CROSS-PHEV|^HYBRID4", "ESS", 4, 77.0, 85.8, "EP6FDT 1.6 PureTech"),
    (RENAULT, r"^A-TYPE", "ESS", 4, 77.0, 84.0, "Cléon-Alu 1.6"),
    (RENAULT, r"CL[EÉ]ON-FONTE-1\.0", "ESS", 4, 65.0, 72.0, "Cléon-Fonte 0.95"),
    (RENAULT, r"^SCE-(65|75)", "ESS", 3, 71.0, 84.1, "B4D 1.0 SCe"),
    (RENAULT, r"TCE-GPL-100|^ECO-G-100", "", 3, 72.2, 81.3, "H4D 1.0 TCe"),
    (RENAULT, r"^ECO-G-120|^MILDHYBRID-140|^TCE-1[35]0", "", 3, 78.0, 83.6, "HR12 1.2"),
    (RENAULT, r"^1\.6-HYBRID", "ESS", 4, 78.0, 83.6, "H4M 1.6 E-Tech"),
    (RENAULT, r"^HYBRID-155", "ESS", 4, 80.0, 89.0, "HR18 1.8 E-Tech"),
    (RENAULT, r"^1\.6-MPI", "ESS", 4, 79.5, 80.5, "K7M 1.6"),
    (RENAULT, r"^1\.4-MPI", "ESS", 4, 79.5, 70.0, "K7J 1.4"),
    (FIAT | PSA | {"ds"}, r"^DV5", "DSL", 4, 75.0, 84.8, "DV5 1.5 BlueHDi"),
    (FIAT, r"^ETORQ-1\.6", "ESS", 4, 77.0, 85.8, "E.torQ 1.6"),
    (FIAT, r"FIAT-FIRE-1\.0", "ESS", 4, 70.0, 64.9, "FIRE 1.0"),
    (FIAT, r"^SUZ-M16A", "ESS", 4, 78.0, 83.0, "Suzuki M16A 1.6"),
    (FIAT, r"^GM-2\.2", "ESS", 4, 86.0, 94.6, "GM Z22SE 2.2"),
    (FIAT, r"^PENTASTAR", "ESS", 6, 96.0, 83.0, "Pentastar 3.6"),
    (FIAT, r"^PRATOLA-2\.4", "ESS", 5, 83.0, 90.4, "Pratola Serra 2.4 (5 cyl.)"),
    (FIAT, r"^SOFIM-2\.5", "DSL", 4, 93.0, 92.0, "Sofim 2.5d"),
    (FIAT, r"^600-HYBRID", "ESS", 3, 75.0, 90.5, "PureTech EB2 1.2"),
    (FIAT, r"^DELTA-HF-INTEGRALE", "ESS", 4, 84.0, 90.0, "Bialbero 2.0 turbo (Delta)"),
    (FIAT, r"^JTS-2\.2", "ESS", 4, 86.0, 94.6, "JTS 2.2"),
    (FIAT, r"^JTS-3\.2", "ESS", 6, 89.0, 85.6, "JTS 3.2 V6"),
    (FIAT, r"^BUSSO-2\.0", "ESS", 6, 80.0, 66.2, "Busso 2.0 V6"),
    (FIAT, r"MONTREAL", "ESS", 8, 80.0, 64.5, "Montreal 2.6 V8"),
    (FIAT, r"^TWINCAM-1\.3", "ESS", 4, 74.0, 75.0, "Alfa bialbero 1.3"),
    (OPEL, r"^FAM1-1\.2", "ESS", 4, 72.0, 73.4, "Family 1 1.2"),
    (FORDX, r"^2\.5-HYBRID", "ESS", 4, 89.0, 100.0, "Duratec 2.5 (hybride)"),
    (FORDX, r"^ESSEX-3\.0", "ESS", 6, 93.7, 72.4, "Essex V6 3.0"),
    (FORDX, r"FORD-ESSEX", "ESS", 6, 96.8, 88.9, "Essex V6 3.9"),
    (FORDX, r"FORD-ESSEX", "ESS", 6, 100.3, 88.9, "Essex V6 4.2"),
    (FORDX, r"FORD-CVH", "ESS", 4, 79.96, 79.52, "CVH 1.6"),
    (FORDX, r"FORD-CVH", "ESS", 4, 82.0, 88.0, "CVH 1.9"),
    (FORDX, r"FORD-HSC", "ESS", 4, 93.5, 91.0, "HSC 2.5"),
    (FORDX, r"FORD-CYCLONE", "ESS", 6, 95.5, 86.7, "Cyclone 3.7"),
    (FORDX, r"FORD-V8-5\.0", "ESS", 8, 101.6, 76.2, "Windsor 302 (5.0)"),
    (FORDX, r"FORD-BOSS-6\.2", "ESS", 8, 102.0, 95.0, "Boss 6.2"),
    (FORDX | JLR, r"AJ-V8-3\.9", "ESS", 8, 86.0, 85.0, "AJ-V8 3.9 (Lincoln LS)"),
    (MITSU | {"smart"}, r"^3B21|^1\.0L-3CYL", "ESS", 3, 72.0, 81.8, "3B21 1.0"),
    (MITSU | {"great wall"}, r"4G69", "ESS", 4, 87.0, 100.0, "4G69 2.4"),
    (MITSU | MOPAR, r"MITSU-3\.0", "ESS", 6, 91.1, 76.0, "6G72 3.0 V6"),
    (MITSU, r"MITSU-2\.6", "ESS", 4, 91.1, 98.0, "4G54 2.6"),
    (MITSU, r"MITSU-1\.8", "ESS", 4, 80.6, 88.0, "4G62 1.8"),
    (MOPAR, r"^EER-2\.5|^CHR-2\.5-V6", "ESS", 6, 83.5, 76.0, "6G73 2.5 V6"),
    (MOPAR, r"HEMI-5\.4|FIREPOWER-5\.4", "ESS", 8, 96.8, 92.1, "FirePower HEMI 331 (5.4)"),
    (MOPAR, r"FIREPOWER-5\.8", "ESS", 8, 98.4, 92.1, "FirePower HEMI 354 (5.8)"),
    (MOPAR, r"FIREPOWER-6\.4", "ESS", 8, 100.0, 101.6, "FirePower HEMI 392 (6.4)"),
    (MOPAR, r"^HEMI-7\.0", "ESS", 8, 108.0, 95.25, "HEMI 426 (7.0)"),
    (MOPAR, r"ECODIESEL", "DSL", 6, 83.0, 92.0, "EcoDiesel 3.0 (VM A630)"),
    (MOPAR, r"GO-DEVIL|HURRICANE-F", "ESS", 4, 79.4, 111.1, "Go Devil / Hurricane 2.2"),
    (MOPAR, r"^TORNADO-3\.8", "ESS", 6, 98.4, 82.6, "Tornado 230 (3.8)"),
    (MOPAR, r"^2\.0-ESSENCE", "ESS", 4, 87.5, 83.0, "Neon 2.0"),
    (MOPAR, r"^2\.4-ESSENCE", "ESS", 4, 87.5, 101.0, "World 2.4"),
    (MOPAR, r"^3\.3-ESSENCE", "ESS", 6, 93.0, 81.0, "EGA 3.3 V6"),
    (MOPAR, r"^3\.5-V6", "ESS", 6, 96.0, 81.0, "EGJ 3.5 V6"),
    (MOPAR, r"^3\.8-ESSENCE", "ESS", 6, 96.0, 87.0, "EGH 3.8 V6"),
    (MOPAR | FIAT, r"^MULTIAIR-1\.4T", "ESS", 4, 72.0, 84.0, "MultiAir 1.4 turbo"),
    (MOPAR | FIAT, r"^GSE-1\.3", "ESS", 4, 70.0, 86.5, "GSE 1.3 turbo"),
    (GMX | MOPAR, r"GM-2\.8V6", "ESS", 6, 89.0, 76.0, "GM 60° V6 2.8"),
    (GMX, r"^LQ4|CAD-LS-6\.0", "ESS", 8, 101.6, 92.0, "Vortec 6.0"),
    (GMX, r"^LB9", "ESS", 8, 95.0, 88.4, "Small Block 305 (5.0)"),
    (GMX, r"^LL0", "ESS", 5, 93.0, 102.0, "Atlas LL0 3.5 (5 cyl.)"),
    (GMX, r"LD9", "ESS", 4, 90.0, 94.0, "Twin Cam LD9 2.4"),
    (GMX, r"VORTEC-8\.1", "ESS", 8, 107.95, 111.0, "Vortec 8.1"),
    (GMX, r"IRON-DUKE", "ESS", 4, 101.6, 76.2, "Iron Duke 2.5"),
    (GMX, r"^LSJ", "ESS", 4, 86.0, 86.0, "Ecotec LSJ 2.0 compresseur"),
    (GMX, r"CHV-I4-2\.2|GM-122-2\.2", "ESS", 4, 89.0, 88.0, "GM 2200 (2.2)"),
    (GMX, r"^GM-J-2\.0|CHV-I4-2\.0", "ESS", 4, 89.0, 80.0, "GM J 2.0"),
    (MERCEDES, r"^OM629", "DSL", 8, 86.0, 86.0, "OM629 4.0 V8"),
    (MERCEDES, r"^OM64[78]", "DSL", 0, 88.0, 88.4, "OM647 / OM648"),
    (MERCEDES, r"^OM651", "DSL", 4, 83.0, 83.0, "OM651 1.8"),
    (MERCEDES, r"^OM668", "DSL", 4, 80.0, 84.0, "OM668 1.7"),
    (MERCEDES, r"^M100", "ESS", 8, 103.0, 95.0, "M100 6.3"),
    (MERCEDES, r"^M100", "ESS", 8, 107.0, 95.0, "M100 6.9"),
    (MERCEDES, r"^M116", "ESS", 8, 92.0, 65.8, "M116 3.5"),
    (MERCEDES, r"^M116", "ESS", 8, 88.0, 78.9, "M116 3.8"),
    (MERCEDES, r"^M116", "ESS", 8, 92.0, 78.9, "M116 4.2"),
    (MERCEDES, r"^M1(08|14|29)", "ESS", 6, 82.0, 78.8, "M108 / M114 / M129 2.5"),
    (MERCEDES, r"^M130", "ESS", 6, 86.5, 78.8, "M130 2.8"),
    (MERCEDES, r"^M198", "ESS", 6, 85.0, 88.0, "M198 3.0 (300 SL)"),
    (MERCEDES, r"^M285", "ESS", 12, 82.0, 87.0, "M285 5.5 V12"),
    (MERCEDES, r"^M285", "ESS", 12, 82.0, 94.5, "M285 6.0 V12"),
    (MERCEDES, r"^OM621", "DSL", 4, 85.0, 83.6, "OM621 1.9"),
    (MERCEDES, r"^OM621", "DSL", 4, 87.0, 83.6, "OM621 2.0"),
    (MERCEDES, r"^OM636", "DSL", 4, 75.0, 100.0, "OM636 1.8"),
    (MERCEDES, r"^OM615-2\.2", "DSL", 4, 87.0, 92.4, "OM615 2.2"),
    (MERCEDES, r"^M121-2\.0", "ESS", 4, 87.0, 83.6, "M121 2.0"),
    (MERCEDES, r"^M127-2\.3", "ESS", 6, 82.0, 72.8, "M127 2.3"),
    (MERCEDES | {"smart"}, r"^MC-[67]00", "ESS", 3, 63.5, 63.0, "M160 0.6"),
    (MERCEDES | {"smart"}, r"^MC-700", "ESS", 3, 66.5, 67.0, "M160 0.7"),
    ({"smart"} | RENAULT, r"^0\.9L-TURBO", "ESS", 3, 72.2, 73.1, "H4Bt 0.9 TCe"),
    (BMW, r"^M67", "DSL", 8, 84.0, 88.0, "M67 3.9d"),
    (BMW, r"^M67", "DSL", 8, 87.0, 93.0, "M67 4.4d"),
    (BMW, r"^N43-1\.6", "ESS", 4, 82.0, 75.7, "N43 1.6"),
    (BMW, r"BMW-(328|501)", "ESS", 6, 66.0, 96.0, "BMW 328 / 501 2.0"),
    (BMW, r"BMW-V8-", "ESS", 8, 74.0, 75.0, "BMW V8 2.6"),
    (BMW, r"BMW-V8-", "ESS", 8, 82.0, 75.0, "BMW V8 3.2"),
    (BMW, r"BMW-M12", "ESS", 4, 89.2, 80.0, "M12 2.0"),
    (BMW, r"BMW-M88", "ESS", 6, 93.4, 84.0, "M88 3.5"),
    (BMW | {"vinfast"}, r"VINFAST-N20", "ESS", 4, 84.0, 90.1, "N20 2.0 turbo"),
    (PORSCHE, r"587", "ESS", 4, 92.0, 74.0, "587 2.0 (4 ACT)"),
    (PORSCHE, r"PORSCHE-908", "ESS", 8, 85.0, 66.0, "908 3.0 flat-8"),
    (PORSCHE, r"PORSCHE-912", "ESS", 12, 85.0, 66.0, "912 4.5 flat-12 (917)"),
    (PORSCHE, r"PORSCHE-912", "ESS", 12, 90.0, 70.4, "912 5.4 flat-12 (917)"),
    ({"kia"}, r"^B3$", "ESS", 4, 71.0, 83.6, "B3 1.3"),
    ({"kia"}, r"^FE$|^RF$", "", 4, 86.0, 86.0, "FE / RF 2.0"),
    (JLR, r"DEFENDER-200TDI", "DSL", 4, 90.47, 97.0, "200 Tdi 2.5"),
    (JLR, r"FREELANDER-2\.2", "DSL", 4, 85.0, 96.0, "DW12 2.2 TD4"),
    (JLR | FORDX, r"PUMA-2\.4", "DSL", 4, 89.9, 94.6, "Puma 2.4"),
    (JLR | ROVERG, r"LR-2\.6-I6", "ESS", 6, 77.8, 92.075, "Rover IOE 2.6"),
    ({"mini"} | MOPAR, r"TRITEC-1\.4", "ESS", 4, 77.0, 75.0, "Tritec 1.4"),
    (HYUNDAI, r"^SMARTSTREAM-2\.0-", "ESS", 4, 81.0, 97.0, "Smartstream G2.0 MPi"),

    # --- Série 10 : sportives, luxe, utilitaires lourds, classiques ---
    (FERRARI, r"^F116|^F133", "ESS", 12, 88.0, 75.0, "F116 / F133 5.5 V12"),
    (FERRARI, r"^F129", "ESS", 8, 85.0, 77.0, "F129 3.5 V8 (F355)"),
    (FERRARI, r"^F130", "ESS", 12, 85.0, 69.0, "F130 4.7 V12 (F50)"),
    (FERRARI, r"^V12-4\.8", "ESS", 12, 81.0, 78.0, "V12 4.8 (400)"),
    (FERRARI, r"F105", "ESS", 8, 81.0, 71.0, "F105 2.9 V8"),
    (FERRARI | MASERATI, r"^F160", "ESS", 6, 86.5, 84.5, "F160 3.0 V6 biturbo"),
    (FERRARI, r"^LAMPREDI", "ESS", 12, 88.0, 68.0, "Lampredi 5.0"),
    (MASERATI, r"GRANTURISMO-4\.2", "ESS", 8, 92.0, 79.8, "F136 4.2 V8"),
    (MASERATI, r"-3\.8-V8-TWINTURBO", "ESS", 8, 86.5, 80.8, "F154 3.8 V8 biturbo"),
    (MASERATI, r"QUATTROPORTE-II-4\.9", "ESS", 8, 93.9, 89.0, "V8 4.9"),
    (MASERATI, r"^GME-2\.0T", "ESS", 4, 84.0, 90.0, "GME 2.0 turbo"),
    (MASERATI, r"MC12", "ESS", 12, 92.0, 75.2, "F140 6.0 V12 (MC12)"),
    (TOUTES_MARQUES, r"COSWORTH-BDA-1\.6", "ESS", 4, 80.97, 77.62, "BDA 1.6"),
    ({"alpina"}, r"ALPINA-[BN]57", "DSL", 6, 84.0, 90.0, "B57 / N57 3.0d"),
    ({"alpina"}, r"ALPINA-M47", "DSL", 4, 84.0, 88.0, "M47 2.0d"),
    ({"alpina"}, r"ALPINA-M62", "ESS", 8, 93.0, 85.0, "M62 4.6"),
    ({"alpina"}, r"ALPINA-M62", "ESS", 8, 93.0, 88.3, "M62 4.8"),
    ({"alpina"}, r"ALPINA-N5[45]", "ESS", 6, 84.0, 89.6, "N54 / N55 3.0 biturbo"),
    ({"alpina"}, r"ALPINA-N62", "ESS", 8, 92.0, 82.7, "N62 4.4 compresseur"),
    ({"alpina"}, r"ALPINA-S52", "ESS", 6, 86.4, 89.6, "S52 3.2"),
    ({"alpina"}, r"ALPINA-S58", "ESS", 6, 84.0, 90.0, "S58 3.0 biturbo"),
    ({"alpina"}, r"ALPINA-M20", "ESS", 6, 80.0, 76.8, "M20 2.3"),
    ({"alpina"}, r"ALPINA-M20", "ESS", 6, 84.0, 75.0, "M20 2.5"),
    ({"alpina"}, r"ALPINA-M20", "ESS", 6, 84.0, 81.0, "M20 2.7"),
    ({"daewoo", "chevrolet"}, r"A15MF|A15DMS|^DOHC-1\.5", "ESS", 4, 76.5, 81.5, "A15 1.5"),
    ({"daewoo", "chevrolet"}, r"A16DMS", "ESS", 4, 79.0, 81.5, "A16DMS 1.6"),
    ({"daewoo"}, r"T18SED|^FAM2-1\.8", "ESS", 4, 81.6, 86.0, "T18SED 1.8"),
    ({"daewoo"}, r"X20SED", "ESS", 4, 86.0, 86.0, "X20SED 2.0"),
    ({"daewoo", "chevrolet"}, r"F8C", "ESS", 3, 68.5, 72.0, "F8C 0.8"),
    ({"daewoo"}, r"^MB-2\.3", "ESS", 4, 90.9, 88.4, "M161 2.3 (Musso)"),
    ({"daewoo"}, r"^MB-3\.2", "ESS", 6, 89.9, 84.0, "M162 3.2"),
    ({"daewoo"}, r"^MB-2\.9TD", "DSL", 5, 89.0, 92.4, "OM662 2.9 TD"),
    ({"simca"}, r"^FLASH-1\.3|^ARONDE-1\.3", "ESS", 4, 74.0, 75.0, "Flash 1.3 (Aronde)"),
    ({"oldsmobile"}, r"^307-ROCK", "ESS", 8, 96.5, 86.0, "Olds 307 (5.0)"),
    ({"oldsmobile"}, r"^330-V8", "ESS", 8, 100.0, 85.9, "Olds 330 (5.4)"),
    ({"oldsmobile"}, r"^ROCKET-303", "ESS", 8, 95.25, 87.3, "Rocket 303 (5.0)"),
    ({"oldsmobile"}, r"^ROCKET-324", "ESS", 8, 98.4, 87.3, "Rocket 324 (5.3)"),
    ({"oldsmobile"}, r"^ROCKET-350|OLDS-350D", "", 8, 103.0, 85.9, "Olds 350 (5.7)"),
    ({"oldsmobile"}, r"OLDS-403", "ESS", 8, 107.0, 85.9, "Olds 403 (6.6)"),
    ({"oldsmobile"}, r"OLDS-425", "ESS", 8, 104.8, 98.6, "Olds 425 (7.0)"),
    ({"oldsmobile"}, r"OLDS-AURORA-4\.0", "ESS", 8, 87.0, 84.0, "Aurora 4.0 V8"),
    (GMX, r"LQ1", "ESS", 6, 92.0, 84.0, "LQ1 3.4 V6 (Twin Dual Cam)"),
    (ROVERG, r"^P6-2000|ROVER-P6-2\.0", "ESS", 4, 85.7, 85.7, "Rover P6 2000"),
    (ROVERG, r"^P6-2200|ROVER-P6-2\.2", "ESS", 4, 90.5, 85.7, "Rover P6 2200"),
    (ROVERG, r"ROVER-K-1\.1", "ESS", 4, 75.0, 63.0, "K-Series 1.1"),
    (ROVERG, r"ROVER-KV6-2\.0", "ESS", 6, 80.0, 66.8, "KV6 2.0"),
    (ROVERG, r"ROVER-O-2\.0", "ESS", 4, 84.5, 89.0, "O-Series 2.0"),
    (ROVERG, r"ROVER-IOE-2\.6", "ESS", 6, 73.0, 105.0, "Rover IOE 2.6"),
    (ROVERG, r"ROVER-IOE-3\.0", "ESS", 6, 77.8, 105.0, "Rover IOE 3.0"),
    ({"holden"}, r"ALLOYTEC|GM-3\.0-V6", "ESS", 6, 94.0, 85.6, "Alloytec 3.6 V6"),
    ({"holden"}, r"GM-3\.0-V6", "ESS", 6, 86.0, 85.6, "LF1 3.0 V6"),
    ({"holden"}, r"^LS-V8", "ESS", 8, 101.6, 92.0, "LS2 6.0"),
    ({"holden"}, r"HOLDEN-V8-5\.7", "ESS", 8, 99.0, 92.0, "LS1 5.7"),
    ({"holden"}, r"^253-V8", "ESS", 8, 92.1, 77.8, "Holden V8 253 (4.2)"),
    ({"holden"}, r"^308-V8", "ESS", 8, 101.6, 77.8, "Holden V8 308 (5.0)"),
    ({"holden"}, r"GREY", "ESS", 6, 79.4, 73.0, "Holden Grey 132 (2.2)"),
    ({"holden"}, r"CHEV-307", "ESS", 8, 98.4, 82.6, "Chevrolet 307 (5.0)"),
    ({"studebaker"}, r"STUDE-V8", "ESS", 8, 90.5, 73.0, "Studebaker 232 (3.8)"),
    ({"studebaker"}, r"STUDE-V8", "ESS", 8, 90.5, 80.95, "Studebaker 259 (4.3)"),
    ({"studebaker"}, r"STUDEBAKER-V8-4\.7", "ESS", 8, 90.5, 92.1, "Studebaker 289 (4.7)"),
    (BENTLEY_RR | BMW, r"^V12-6\.75T|RR-V12-6\.75", "ESS", 12, 92.0, 84.6, "N74B68 6.75 V12"),
    (BENTLEY_RR, r"^V8-6\.75", "ESS", 8, 104.14, 99.06, "L410 6.75"),
    (BENTLEY_RR, r"B60|^R-TYPE-4\.6", "ESS", 6, 88.9, 114.3, "B60 4.3"),
    (BENTLEY_RR, r"B60|^R-TYPE-4\.6", "ESS", 6, 92.0, 114.3, "B60 4.6"),
    (BENTLEY_RR, r"B60|^R-TYPE-4\.6", "ESS", 6, 95.25, 114.3, "B60 4.9"),
    (BENTLEY_RR, r"^DERBY", "ESS", 6, 82.5, 114.3, "Derby 3.7"),
    (BENTLEY_RR, r"^DERBY", "ESS", 6, 88.9, 114.3, "Derby 4.3"),
    (BENTLEY_RR, r"BENTAYGA-HYBRID-3\.0|^V6-3\.0-PHEV", "ESS", 6, 84.5, 89.0, "EA839 3.0 V6"),
    (BENTLEY_RR, r"^V6-2\.9-PHEV", "ESS", 6, 84.5, 86.0, "EA839 2.9 V6"),
    (BENTLEY_RR, r"BMW-M62-4\.4", "ESS", 8, 92.0, 82.7, "BMW M62 4.4"),
    ({"bugatti"}, r"^EB110", "ESS", 12, 81.0, 56.6, "EB110 3.5 V12"),
    ({"bugatti"}, r"^T35", "ESS", 8, 60.0, 100.0, "Type 35 2.3"),
    ({"bugatti"}, r"^T57|BUGATTI-3\.3", "ESS", 8, 72.0, 100.0, "Type 57 3.3"),
    ({"bugatti"}, r"^T41|BUGATTI-12\.7", "ESS", 8, 125.0, 130.0, "Type 41 Royale 12.7"),
    (MERCEDES, r"^C36-AMG", "ESS", 6, 91.0, 92.4, "M104 3.6 AMG"),
    (MERCEDES, r"^C63|M159", "ESS", 8, 102.2, 94.6, "M156 / M159 6.2"),
    (MERCEDES, r"^CLS63-AMG-5\.5|^M152", "ESS", 8, 98.0, 90.5, "M152 / M157 5.5"),
    (MERCEDES, r"^E55-AMG|^M155", "ESS", 8, 97.0, 92.0, "M113 / M155 5.4"),
    (FORDX, r"^460-V8", "ESS", 8, 110.7, 97.8, "385 460 (7.5)"),
    (FORDX, r"^5\.4-V8-NAVIGATOR", "ESS", 8, 90.2, 105.8, "Modular 5.4"),
    (FORDX, r"^5\.8-V8", "ESS", 8, 101.6, 88.9, "Windsor 351 (5.8)"),
    (FORDX, r"^3\.7-V6", "ESS", 6, 95.5, 86.7, "Cyclone 3.7"),
    (FORDX, r"^3\.0-V6-TWINTURBO", "ESS", 6, 85.3, 86.0, "3.0 EcoBoost V6"),
    ({"scania"}, r"DC13", "DSL", 6, 130.0, 160.0, "Scania DC13 12.7"),
    ({"scania"}, r"DC16", "DSL", 8, 127.0, 154.0, "Scania DC16 15.6"),
    ({"scania"}, r"DC16", "DSL", 8, 130.0, 154.0, "Scania DC16 16.4"),
    ({"scania"}, r"DC12", "DSL", 6, 127.0, 154.0, "Scania DC12 11.7"),
    ({"scania"}, r"D[CS]11", "DSL", 6, 127.0, 145.0, "Scania DC11 / DS11 11.0"),
    ({"scania"}, r"DS14", "DSL", 8, 127.0, 140.0, "Scania DS14 14.2"),
    ({"pontiac"}, r"^2\.2L-4CYL", "ESS", 4, 89.0, 88.0, "GM 2200 (2.2)"),
    ({"pontiac"}, r"^3\.1L-V6", "ESS", 6, 89.0, 84.0, "60° V6 3.1"),
    ({"pontiac"}, r"^3\.8L-V6", "ESS", 6, 96.5, 86.4, "Buick 3800 (3.8 V6)"),
    ({"pontiac"}, r"^400-V8", "ESS", 8, 104.8, 95.25, "Pontiac 400 (6.6)"),
    ({"pontiac"}, r"^455-V8", "ESS", 8, 105.4, 106.9, "Pontiac 455 (7.5)"),
    ({"pontiac"}, r"LS1", "ESS", 8, 99.0, 92.0, "LS1 5.7"),
    ({"pontiac"}, r"^CHIEFTAIN-287", "ESS", 8, 95.25, 82.55, "Pontiac 287 (4.7)"),
    ({"pontiac"}, r"^PONT-V8-6\.1", "ESS", 8, 100.8, 95.25, "Pontiac 370 (6.1)"),
    (MOPAR | {"desoto"}, r"TURBOFLASH-6\.3", "ESS", 8, 108.0, 85.9, "B 383 (6.3)"),
    (MOPAR | {"desoto"}, r"TURBOFLASH-5\.9", "ESS", 8, 104.6, 85.9, "B 361 (5.9)"),
    ({"citroën racing", "citroen racing"} | PSA, r"^EP6", "ESS", 4, 77.0, 85.8, "EP6 1.6 turbo"),
    ({"citroën racing", "citroen racing"} | PSA, r"^EW10", "ESS", 4, 85.0, 88.0, "EW10 2.0"),
    ({"citroën racing", "citroen racing"}, r"^XU10", "ESS", 4, 86.0, 86.0, "XU10 2.0"),
    ({"geely"}, r"JL376", "ESS", 3, 76.0, 73.0, "JL376QE 1.0"),
    ({"geely"}, r"MR479Q", "ESS", 4, 79.0, 76.5, "MR479QA 1.5 (Toyota 8A)"),
    ({"geely"}, r"MR479Q", "ESS", 4, 79.0, 66.3, "MR479QB 1.3"),

    # --- Série 11 : deux-temps et petites cylindrées classiques ---
    ({"saab"}, r"SAAB-2T-0\.76", "ESS", 2, 80.0, 76.0, "Saab 92 0.76 (2 temps)"),
    ({"saab"}, r"SAAB-2T-0\.75", "ESS", 3, 66.0, 73.0, "Saab 93 0.75 (2 temps)"),
    ({"saab"}, r"SAAB-2T-0\.84|B-ENGINE-841", "ESS", 3, 70.0, 72.9, "Saab 96 0.84 (2 temps)"),
    ({"dkw", "auto union"}, r"DKW-2T", "ESS", 2, 76.0, 76.0, "DKW F8 / F89 0.69 (2 temps)"),
    ({"panhard"}, r"PANHARD(-B2)?-0\.85", "ESS", 2, 85.0, 75.0, "Panhard flat-twin 0.85"),
    ({"panhard"}, r"PANHARD-B2-0\.6", "ESS", 2, 72.0, 75.0, "Panhard flat-twin 0.6"),
    ({"wartburg"}, r"WARTBURG", "ESS", 3, 70.0, 78.0, "Wartburg 0.9 (2 temps)"),
    ({"wartburg"}, r"WARTBURG", "ESS", 3, 73.5, 78.0, "Wartburg 1.0 (2 temps)"),
    ({"abarth"} | FIAT, r"^FIAT-0\.6", "ESS", 2, 73.5, 71.0, "Fiat 500 0.6"),
    ({"abarth"}, r"^FIAT100-0\.85", "ESS", 4, 65.0, 63.5, "Fiat 100 0.85"),
    ({"abarth"}, r"^FIAT100-1\.0", "ESS", 4, 65.0, 74.0, "Fiat 100 1.0"),
    ({"abarth"} | FIAT, r"^A112", "ESS", 4, 65.0, 68.0, "Fiat 100 0.9 (A112)"),
    ({"tata"}, r"NANO", "ESS", 2, 73.5, 71.0, "Tata Nano 0.6"),
    ({"tatra"}, r"603-2\.5|TATRA-V8-2\.5", "ESS", 8, 75.0, 72.0, "Tatra 603 2.5 V8"),
    ({"tatra"}, r"613-3\.5|TATRA-V8-3\.5", "ESS", 8, 85.0, 77.0, "Tatra 613 3.5 V8"),
    ({"hudson"}, r"HUDSON-L6-5\.0", "ESS", 6, 96.8, 114.3, "Hudson Hornet 308 (5.0)"),
    ({"vauxhall"}, r"^VX-SL", "ESS", 4, 85.7, 69.2, "Vauxhall Slant-4 1.6"),
    ({"vauxhall"}, r"^VX-SL", "ESS", 4, 95.25, 69.24, "Vauxhall Slant-4 2.0"),
    ({"vauxhall"}, r"^VX-L6", "ESS", 6, 82.55, 82.55, "Vauxhall 6 cyl. 2.6"),
    ({"vauxhall"}, r"^VX-L6", "ESS", 6, 92.1, 82.55, "Vauxhall 6 cyl. 3.3"),
    ({"seat"}, r"^SEAT-0\.85", "ESS", 4, 65.0, 63.5, "Fiat 850 0.85"),
    ({"seat"}, r"^SEAT-0\.9", "ESS", 4, 65.0, 68.0, "Fiat 100 0.9"),
    ({"seat"}, r"^SEAT-1\.2", "ESS", 4, 73.0, 71.5, "Fiat 124 1.2"),
    ({"seat"}, r"^SEAT-1\.4-", "ESS", 4, 80.0, 71.5, "Fiat 1430 1.4"),
    ({"seat"}, r"^SEAT-1\.6|SEAT-124-1\.6", "ESS", 4, 84.0, 71.5, "Bialbero 1.6"),
    ({"seat"}, r"^SEAT-2\.0-1", "ESS", 4, 84.0, 90.0, "Bialbero 2.0"),
    ({"seat"}, r"^PORSCHE-1\.2", "ESS", 4, 75.0, 67.5, "System Porsche 1.2"),
    ({"seat"}, r"^PORSCHE-1\.5", "ESS", 4, 83.0, 67.5, "System Porsche 1.5"),

    # --- Série 12 : moteurs récents vérifiés par recherche web ---
    ({"tata"}, r"REVOTRON|ALTROZ-1\.2TURBO|^TIAGO-1\.2|^TIGOR-1\.2", "ESS", 3, 77.0, 85.8, "Tata Revotron 1.2"),
    (FIAT, r"^FIAT-0\.6", "ESS", 4, 52.0, 67.0, "Fiat 500 Topolino 0.57 (4 cyl.)"),
    (HYUNDAI, r"^SMARTSTREAM-1\.5-", "ESS", 4, 75.6, 83.4, "Smartstream G1.5 MPi"),
    (HYUNDAI, r"^SMARTSTREAM-1\.5T", "ESS", 4, 71.6, 92.0, "Smartstream G1.5 T-GDi (G4LH)"),
    ({"geely", "lynk & co", "lynk&co", "livan", "proton"}, r"BHE15", "ESS", 4, 73.4, 88.57, "Geely BHE15 1.5 turbo"),
    ({"geely", "lynk & co", "lynk&co", "proton"}, r"GEELY-1\.5T-P?HEV", "ESS", 3, 82.0, 94.6, "Geely JLH-3G15TD 1.5 turbo"),
    ({"chery", "omoda", "jaecoo", "exeed"}, r"1\.6TGDI|F4J16", "ESS", 4, 77.0, 85.8, "Chery SQRF4J16 1.6 TGDI"),
]
# Série 13 : moteurs anciens ajoutés en décembre 2026 (cotes_anciens.py)
from .cotes_anciens import REGLES_ANCIENS  # noqa: E402
R += REGLES_ANCIENS
REGLES = [(groupe, re.compile(motif), carb, cyl, d, c, famille) for groupe, motif, carb, cyl, d, c, famille in R]

COTES = {
    # ("Volkswagen", "EA888-2.0TSI-245ch"): (82.5, 92.8, 9.3),
    # Codes que les règles ne reconnaissent pas : cotes relevées sur les articles Wikipédia des familles de moteurs
    # (décembre 2026), contrôlées par le calcul de la cylindrée (voir tests).
    ("Mercedes-Benz", "OM654-1.6-122ch"): (78.0, 83.6),      # OM654 DE16, 1 597 cm³
    ("Mercedes-Benz", "OM654-1.6-160ch"): (78.0, 83.6),
    ("Mitsubishi", "3A90-1.0-71ch"): (75.0, 75.4),            # 3A90, 999 cm³
    ("Ford", "FORD-TRITON-V10-6.8-314ch"): (90.2, 105.8),    # Modular / Triton V10, 6 760 cm³
    ("Ford", "FORD-TRITON-V10-6.8-367ch"): (90.2, 105.8),
    ("Ford", "FORD-SCORPION-6.7-395ch"): (99.1, 108.0),      # Power Stroke 6.7 « Scorpion »
    ("Ford", "FORD-SCORPION-6.7-406ch"): (99.1, 108.0),
    ("Ford", "FORD-SCORPION-6.7-446ch"): (99.1, 108.0),
    ("Ford", "FORD-SCORPION-6.7-482ch"): (99.1, 108.0),
    ("Ford", "FORD-SCORPION-6.7-507ch"): (99.1, 108.0),
    ("Ford", "FORD-CYCLONE-3.3-294ch"): (90.4, 86.7),        # Cyclone 3.3, 3 339 cm³
    ("Ford", "FORD-CYCLONE-3.5-PFDI-279ch"): (92.5, 86.7),   # Cyclone 3.5, 3 496 cm³
    ("Nissan", "VK50VE-390ch"): (95.5, 87.7),                 # VK50VE, 5 026 cm³
    ("Nissan", "NISSAN-VK56-5.6-460ch"): (98.0, 92.0),        # VK56DE, 5 552 cm³
    ("Toyota", "8GR-FXS-359ch"): (94.0, 83.0),                # 8GR-FXS, 3 456 cm³
    ("BMW M", "S38B36"): (93.4, 86.0),                        # S38B36, 3 535 cm³
    ("BMW M", "S38-3.6-315ch"): (93.4, 86.0),
    ("BMW M", "S38-3.8-340ch"): (94.6, 90.0),                 # S38B38, 3 795 cm³
    ("BMW M", "S14-2.5-238ch"): (95.0, 87.0),                 # S14B25, 2 467 cm³
    ("BMW M", "S50-3.0-286ch"): (86.0, 85.8),                 # S50B30, 2 990 cm³
    ("BMW", "BMW-M30-2.8-170ch"): (86.0, 80.0),               # M30B28, 2 788 cm³
    ("Mazda", "SKY-D-3.3-MHEV-200ch"): (86.0, 94.2),          # Skyactiv-D 3.3, 3 283 cm³
    ("Mazda", "SKY-D-3.3-MHEV-254ch"): (86.0, 94.2),
    ("Mazda", "SKY-G-3.3T-MHEV-284ch"): (86.0, 94.2),         # Skyactiv-G 3.3 turbo, 3 283 cm³
    ("Mazda", "SKY-G-3.3T-MHEV-345ch"): (86.0, 94.2),
    ("Jaguar", "AJ-V6-2.0-157ch"): (81.6, 66.8),              # AJ20 : vendu « 2.0 », 2 099 cm³ réels
    ("Volvo", "B4194T-200ch"): (81.0, 90.0),                  # B4194T, 1 855 cm³
    ("Seat", "1.4-16V"): (76.5, 75.6),                        # EA111 1.4 16V MPI, 1 390 cm³
    ("Citroën", "I4_1.9L_D"): (83.0, 88.0),                   # XUD9, 1 905 cm³
    ("Honda", "B18-172ch"): (81.0, 87.2),                     # B18C, 1 797 cm³
    ("Honda", "B18-197ch"): (81.0, 87.2),                     # B18C Type R
    # Ferrari Tipo F163 (296 GTB / Speciale, F80) : 2 992 cm³ (fiches Ferrari), le référentiel indique « 2.9 »
    ("Ferrari", "F163_V6_2.9"): (88.0, 82.0),
    ("Ferrari", "F163_V6_2.9_Speciale"): (88.0, 82.0),
    ("Ferrari", "F80_HYB_V6_3.0"): (88.0, 82.0),
    # Lot 2 (décembre 2026) – fiches constructeur / Wikipédia / fiches techniques concordantes
    ("Mercedes-Benz", "OM639-1.5CDI-68ch"): (83.0, 92.0),       # OM639 Smart Forfour, 1 493 cm³
    ("Mercedes-Benz", "OM639-1.5CDI-95ch"): (83.0, 92.0),
    ("Mercedes-Benz", "OM660-0.8CDI-41ch"): (65.5, 79.0),       # OM660 Smart Fortwo, 799 cm³
    ("Mercedes-Benz", "OM660-0.8CDI-45ch"): (65.5, 79.0),
    ("Mercedes-Benz", "OM660-0.8CDI-54ch"): (65.5, 79.0),
    ("Ford", "FORD-DURATEC-3.0-V6-197ch"): (89.0, 79.5),        # Duratec 30, 2 967 cm³
    ("Ford", "FORD-DURATORQ-3.2-200ch"): (89.9, 100.76),        # Duratorq 3.2 TDCi (Puma) 5 cyl., 3 198 cm³ (manuel atelier Ford)
    ("Honda", "N22B"): (85.0, 96.9),                            # i-DTEC 2.2, 2 199 cm³
    ("Peugeot", "TU2J2-100ch"): (75.0, 73.2),                   # 106 Rallye, 1 294 cm³
    ("Audi", "V6-3.3TDI-225ch"): (78.3, 86.4),                  # V8 3.3 TDI AKF (A8 D2), 3 328 cm³
    ("Nissan", "V4Y-240ch"): (95.5, 81.4),                      # V4Y = VQ35DE, 3 498 cm³
    ("Nissan", "V4Y-245ch"): (95.5, 81.4),
    ("Opel", "Y26SE-2.6V6-180ch"): (83.2, 79.6),                # Y26SE (GM 54° V6), 2 597 cm³
    # Lot 3 (décembre 2026)
    ("Chevrolet", "L8T-6.6-406ch"): (103.25, 98.0),             # GM Gen V L8T, 6 564 cm³ (GM / Chevrolet Performance)
    ("Chevrolet", "L8T-6.6-407ch"): (103.25, 98.0),
    ("Chevrolet", "GM-3.2-V6-230ch"): (89.0, 85.6),             # V6 3.2 Z32SE / LU1 (Captiva, Antara), 3 195 cm³
    ("Chevrolet", "GM-V6-3.2-227ch"): (89.0, 85.6),
    ("Lancia", "Lancia-Delta-1.4-Turbo"): (72.0, 84.0),         # 1.4 T-Jet 120 (198A), 1 368 cm³
    ("Fiat", "FIAT-TC-2.0-122ch"): (84.0, 90.0),                # Twin Cam 2.0, 1 995 cm³
    ("Lancia", "AURELIA-V6-2.5-118ch"): (78.0, 85.5),           # Aurelia 2500, 2 451 cm³
    ("Lancia", "FLAMINIA-V6-2.5-102ch"): (80.0, 81.5),          # Flaminia 2.5, 2 458 cm³
    ("Lancia", "FLAMINIA-V6-2.8-129ch"): (85.0, 81.5),          # Flaminia 2.8, 2 775 cm³
    ("Vauxhall", "VX-SL-2.3-110ch"): (97.54, 76.2),             # Slant-4 2.3, 2 279 cm³
    ("Vauxhall", "VX-SL-2.3-112ch"): (97.54, 76.2),
    ("Vauxhall", "VX-SL-2.3-133ch"): (97.54, 76.2),
    # Lot 4 (décembre 2026)
    ("Cadillac", "BLACKWING-4.2TT-507ch"): (86.0, 90.2),        # LTA Blackwing, 4 192 cm³
    ("Isuzu", "P9X-180ch"): (87.5, 82.0),                       # DMAX V6 3.0 diesel (P9X / Y30DT / Z30DT), 2 958 cm³
    ("Isuzu", "ISUZU-V6-3.0D-176ch"): (87.5, 82.0),
    ("Lexus", "2.5-L4-Hybrid"): (87.5, 103.4),                  # A25A-FXS, 2 487 cm³ (Toyota)
    ("Subaru", "EA-82"): (92.0, 67.0),                          # EA82 1.8, 1 781 cm³
    ("Oldsmobile", "OLDS-403-6.6-187ch"): (110.5, 86.0),        # 403 (4,351 × 3,385 in), 1977-79
    ("Oldsmobile", "OLDS-425-7.0-314ch"): (104.78, 100.97),     # 425 (4,125 × 3,975 in), 1965-67
    ("Oldsmobile", "OLDS-425-7.0-365ch"): (104.78, 100.97),
    ("Oldsmobile", "OLDS-425-7.0-380ch"): (104.78, 100.97),
    ("Oldsmobile", "OLDS-425-7.0-390ch"): (104.78, 100.97),
    ("Daihatsu", "2NR-VE_1.5"): (72.5, 90.6),                   # 2NR-VE, 1 496 cm³
    ("Suzuki", "N32-3.2V6-233ch"): (89.0, 85.6),                # N32A, 3 195 cm³
    # Lot 5 (décembre 2026) – marques « sport » séparées (Audi RS, Honda Type R, Ford GT)
    ("Audi RS", "RS4_B5_2.7T"): (81.0, 86.4),                   # 2.7 biturbo ASJ/AZR, 2 671 cm³
    ("Audi RS", "RS4_B8_4.2V8"): (84.5, 92.8),                  # 4.2 FSI CFSA, 4 163 cm³ (Audi MediaCenter)
    ("Audi RS", "RS6_C5_4.2V8"): (84.5, 93.0),                  # 4.2 biturbo BCY, 4 172 cm³
    ("Audi RS", "RS6_C7_4.0V8T"): (84.5, 89.0),                 # 4.0 TFSI EA824, 3 993 cm³ (Audi MediaCenter)
    ("Audi RS", "RS7_C8_4.0V8T"): (86.0, 86.0),                 # 4.0 TFSI EA825, 3 996 cm³ (Audi)
    ("Audi RS", "RS Q8_4.0V8T"): (86.0, 86.0),
    ("Honda Type R", "B16B"): (81.0, 77.4),                     # Civic Type R EK9, 1 595 cm³
    ("Honda Type R", "B18C5"): (81.0, 87.2),                    # Integra Type R, 1 797 cm³
    ("Honda Type R", "K20A2"): (86.0, 86.0),                    # 1 998 cm³
    ("Honda Type R", "K20Z4"): (86.0, 86.0),
    ("Honda Type R", "K20C1"): (86.0, 85.9),                    # 2.0 VTEC Turbo, 1 996 cm³
    ("Honda Type R", "K20C1-320ch"): (86.0, 85.9),
    ("Honda Type R", "K20C1-330ch"): (86.0, 85.9),
    ("Ford GT", "3.5_EcoBoost_V6_BiTurbo"): (92.51, 86.7),      # 3 497 cm³ (fiche Ford GT 2017)
    ("Ford GT", "3.5_EcoBoost_V6_BiTurbo_656"): (92.51, 86.7),
    ("Ford GT", "Supercharged_V8_5.4"): (90.2, 105.8),          # Modular 5.4 compresseur, 5 409 cm³
    ("Ford GT", "Supercharged_V8_5.4_557"): (90.2, 105.8),
    # Lot 6 (décembre 2026)
    ("BMW M", "XM_Label_Red"): (89.0, 88.3),                    # S68 4.4 V8, 4 395 cm³
    ("BMW M", "M88-3.5-277ch"): (93.4, 84.0),                   # M88 (M1), 3 453 cm³
    ("BMW M", "M88-3.5-286ch"): (93.4, 84.0),                   # M88/3 (M5 E28, M635CSi)
    ("BMW M", "S70-5.6-380ch"): (86.0, 80.0),                   # S70B56 (850CSi), 5 576 cm³
    ("Genesis", "3.3 T-GDi V6"): (92.0, 83.8),                  # Lambda II G6DP, 3 342 cm³ (manuel Kia)
    ("Genesis", "G6DP / 3.3 T-GDi V6"): (92.0, 83.8),
    ("Genesis", "2.0 T-GDi I4"): (86.0, 86.0),                  # Theta II 2.0 T-GDi, 1 998 cm³ (manuel Kia)
    ("Genesis", "2.0 T-GDi I4 252"): (86.0, 86.0),
    ("Genesis", "2.2 e-VGT I4"): (85.4, 96.0),                  # R 2.2 diesel, 2 199 cm³ (manuel Kia)
    ("GMC", "LM2 / 3.0 Duramax"): (84.0, 90.0),                 # Duramax I6 3.0, 2 993 cm³ (GM Powered Solutions)
    ("GMC", "LWN / 2.8 I4 Diesel"): (94.0, 100.0),              # Duramax I4 2.8, 2 776 cm³ (GM Powered Solutions)
    ("Iran Khodro", "EF7-NA"): (78.6, 85.0),                    # EF7 1 645 cm³ (manuel IKCO Samand)
    ("Iran Khodro", "EF7-TC"): (78.6, 85.0),
    ("Iran Khodro", "IKCO-EF7-1.7-113ch"): (78.6, 85.0),
    ("Iran Khodro", "XU7JP4"): (83.0, 81.4),                    # PSA XU7 1 761 cm³ (manuel IKCO Samand)
    # Lot Porsche compétition / historique (décembre 2026) – fiches Porsche (newsroom, museum), Wikipédia
    ("Porsche", "PORSCHE-901-2.0-COURSE-220ch"): (80.0, 66.0),       # Type 901 / 906, 1 991 cm³
    ("Porsche", "PORSCHE-911-2.8-RSR-308ch"): (92.0, 70.4),          # Carrera RSR 2.8 (911/72), 2 806 cm³
    ("Porsche", "PORSCHE-911-3.0-RSR-330ch"): (95.0, 70.4),          # Carrera RSR 3.0 (911/75)
    ("Porsche", "PORSCHE-911-3.0-SCRS-255ch"): (95.0, 70.4),         # 911 SC/RS 954 (930/18), 2 994 cm³
    ("Porsche", "PORSCHE-935-2.1T-520ch"): (83.0, 66.0),             # flat-6 2.1 turbo (911/76 – 911/78), 2 142 cm³
    ("Porsche", "PORSCHE-959-2.85TT-400ch"): (95.0, 67.0),           # 959/50, 2 849 cm³
    ("Porsche", "PORSCHE-959-2.85TT-640ch"): (95.0, 67.0),
    ("Porsche", "PORSCHE-GT1-3.2TT-544ch"): (95.0, 74.4),            # 911 GT1 (M96/80), 3 164 cm³
    ("Porsche", "PORSCHE-GT1-3.2TT-600ch"): (95.0, 74.4),
    ("Porsche", "PORSCHE-GT3-CUP-4.0-485ch"): (102.0, 81.5),         # 911 GT3 Cup 991.2, 3 996 cm³
    ("Porsche", "PORSCHE-GT3-CUP-4.0-510ch"): (102.0, 81.5),         # 911 GT3 Cup 992, 3 996 cm³ (fiche Porsche)
    ("Porsche", "PORSCHE-GT3R-4.2-565ch"): (104.5, 81.5),            # 911 GT3 R 992, 4 194 cm³
    ("Porsche", "PORSCHE-RSR-4.2-515ch"): (104.5, 81.5),             # 911 RSR 2019, 4 194 cm³
    ("Porsche", "PORSCHE-GT3-CUP-3.6-360ch"): (100.0, 76.4),         # GT3 Cup 996, 3 598 cm³
    ("Porsche", "PORSCHE-GT3-CUP-3.8-450ch"): (102.7, 76.4),         # GT3 Cup 997.2, 3 797 cm³ (vilebrequin 3.6, alésage 102,7)
    ("Porsche", "PORSCHE-GT3R-4.0-500ch"): (102.0, 81.5),            # GT3 R 991.2, 4 000 cm³ (fiche Porsche)
    ("Porsche", "PORSCHE-GT4-3.8-385ch"): (102.0, 77.5),             # Cayman GT4 Clubsport, 3 800 cm³
    ("Porsche", "PORSCHE-GT4-3.8-425ch"): (102.0, 77.5),             # 718 Cayman GT4 Clubsport (fiche Porsche)
    ("Porsche", "PORSCHE-MR6-3.4-503ch"): (95.0, 59.9),              # RS Spyder MR6 V8, 3 397 cm³
    ("Porsche", "PORSCHE-963-4.6TT-HYB-680ch"): (96.0, 81.0),        # 9RD V8, 4 593 cm³ (newsroom Porsche)
    ("Porsche", "PORSCHE-919-2.0T-HYB-900ch"): (92.0, 75.0),         # 9R9 V4, 1 994 cm³
    ("Porsche", "PORSCHE-753-1.5-180ch"): (66.0, 54.6),              # Type 753 flat-8 (804 F1), 1 494 cm³
    ("TAG Porsche", "TAG-P01-1.5T-850ch"): (82.0, 47.3),             # TTE-P01 V6 F1, 1 499 cm³
    # Ferrari (décembre 2026)
    ("Ferrari", "F169M_V8_3.9"): (86.5, 82.0),                       # Amalfi, F154 3 855 cm³ (fiche concession Ferrari)
    ("Ferrari", "V12-1.5-118ch"): (55.0, 52.5),                      # 125 S, Colombo V12 1 496,77 cm³
    # Lot supercars / prestige (décembre 2026)
    ("McLaren", "V6_Artura"): (84.0, 90.0),                          # M630 120° V6, 2 993 cm³
    ("McLaren", "M630-3.0-HYB-680ch"): (84.0, 90.0),
    ("McLaren", "M630-3.0-HYB-700ch"): (84.0, 90.0),
    ("McLaren", "MCLAREN-M630-3.0-GT-500ch"): (84.0, 90.0),
    ("Lamborghini", "V12_Murcielago"): (87.0, 86.8),                 # V12 6.2, 6 192 cm³
    ("Lamborghini", "V12_5.2_Countach"): (85.5, 75.0),               # Countach Quattrovalvole, 5 167 cm³
    ("Lamborghini", "V12_Bizzarrini"): (77.0, 62.0),                 # V12 3.5 (350 GT), 3 465 cm³
    ("Lamborghini", "V10_Temerario"): (90.0, 78.5),                  # V8 L411 (nom de fiche « V10 » erroné), 3 995 cm³
    ("Lamborghini", "LAMBO-V8-4.0TT-HYB-920ch"): (90.0, 78.5),       # Temerario
    ("Lotus", "Elise-1.8-Supercharged"): (82.0, 85.0),               # Toyota 2ZZ-GE, 1 796 cm³
    ("Lotus", "Exige-1.8-Supercharged"): (82.0, 85.0),
    ("Lotus", "Evora-3.5-V6"): (94.0, 83.0),                         # Toyota 2GR-FE, 3 456 cm³
    ("Lotus", "Evora-3.5-V6-Sport"): (94.0, 83.0),
    ("Lotus", "Exige-3.5-V6-R"): (94.0, 83.0),
    ("Lotus", "Emira-3.5-V6"): (94.0, 83.0),
    ("Bentley", "Bentley-4.4-110ch"): (100.0, 140.0),                # 4½ Litre, 4 398 cm³
    ("Bentley", "Bentley-4.4-Blower-240ch"): (100.0, 140.0),
    ("Bentley", "BENTLEY-4.4C-COURSE-240ch"): (100.0, 140.0),
    ("Bentley", "Bentley-6.6-147ch"): (100.0, 140.0),                # 6½ Litre / Speed Six, 6 597 cm³
    ("Bentley", "Bentley-6.6-180ch"): (100.0, 140.0),
    ("Bentley", "BENTLEY-6.6-COURSE-200ch"): (100.0, 140.0),
    ("Bentley", "Bentley-8.0-220ch"): (110.0, 140.0),                # 8 Litre, 7 983 cm³
    ("Koenigsegg", "KOENIGSEGG-V8-5.0TT-960ch"): (91.7, 95.25),      # Agera (fiche Koenigsegg), 5 032 cm³
    ("Koenigsegg", "KOENIGSEGG-V8-5.0TT-1140ch"): (91.7, 95.25),     # Agera R
    ("Koenigsegg", "KOENIGSEGG-V8-5.0TT-1176ch"): (92.0, 95.25),     # Agera RS, 5 065 cm³
    ("Koenigsegg", "Jesko-1"): (92.0, 95.25),                        # Jesko (fiche Koenigsegg)
    ("Koenigsegg", "Jesko-GT"): (92.0, 95.25),
    ("Koenigsegg", "KOENIGSEGG-V8-5.0TT-1600ch"): (92.0, 95.25),
    # Aston Martin / Rolls-Royce (décembre 2026)
    ("Aston Martin", "AM-V12-7.3-760ch"): (94.0, 87.8),              # One-77 (V12 Cosworth), 7 312 cm³
    ("Aston Martin", "DB7-3.2SC-335ch"): (91.0, 83.0),               # AJ6 3.2 compresseur, 3 239 cm³
    ("Aston Martin", "AM-L6-3.7-DB4GT-314ch"): (92.0, 92.0),         # Marek 3.7, 3 670 cm³
    ("Aston Martin", "Lagonda-2.6-105ch"): (78.0, 90.0),             # Lagonda LB6 2.6 (W.O. Bentley), 2 580 cm³
    ("Aston Martin", "Lagonda-2.6-125ch"): (78.0, 90.0),
    ("Aston Martin", "Lagonda-2.9-140ch"): (83.0, 90.0),             # LB6 2.9, 2 922 cm³
    ("Aston Martin", "Lagonda-2.9-162ch"): (83.0, 90.0),
    ("Aston Martin", "AM-L6-2.9-COURSE-225ch"): (83.0, 90.0),        # DB3 2.9
    ("Rolls-Royce", "RR-L6-3.1-54ch"): (76.2, 114.3),                # Twenty (3 × 4½ in), 3 127 cm³
    ("Rolls-Royce", "RR-L6-3.7-67ch"): (82.55, 114.3),               # 20/25 (3¼ × 4½ in), 3 669 cm³
    ("Rolls-Royce", "RR-L6-4.3-101ch"): (88.9, 114.3),               # 25/30 / Wraith (3½ × 4½ in), 4 257 cm³
    ("Rolls-Royce", "RR-L6-7.0-49ch"): (114.3, 114.3),               # Silver Ghost, 7 036 cm³
    ("Rolls-Royce", "RR-L6-7.7-101ch"): (107.95, 139.7),             # Phantom I / II (4¼ × 5½ in), 7 668 cm³
    ("Rolls-Royce", "RR-L6-7.7-122ch"): (107.95, 139.7),
    ("Rolls-Royce", "RR-V12-7.3-167ch"): (82.55, 114.3),             # Phantom III V12, 7 338 cm³
    ("Rolls-Royce", "RR-FB60-3.9-177ch"): (95.25, 91.44),            # FB60 (Princess 4-Litre R), 3 909 cm³
    # Maserati classiques et course (décembre 2026)
    ("Maserati", "MASERATI-I6-1.5-66ch"): (66.0, 72.5),             # A6 1500, 1 488 cm³
    ("Maserati", "MASERATI-I6-2.0-101ch"): (72.0, 80.0),            # A6G 2000, 1 954 cm³
    ("Maserati", "MASERATI-I6-2.0-152ch"): (76.5, 72.0),            # A6G/54, 1 986 cm³
    ("Maserati", "MAS-L6-2.0-170ch"): (76.5, 72.0),                 # A6GCS/53
    ("Maserati", "MASERATI-I6-4.0-258ch"): (88.0, 110.0),           # Sebring / Mistral 4000, 4 014 cm³
    ("Maserati", "MAS-L6-2.5-270ch"): (84.0, 75.0),                 # 250F, 2 493 cm³
    ("Maserati", "MAS-L6-3.0-260ch"): (84.0, 90.0),                 # 300S, 2 992 cm³
    ("Maserati", "MAS-L4-2.9-250ch"): (100.0, 92.0),                # Tipo 61 Birdcage, 2 890 cm³
    ("Maserati", "MAS-V8-4.5-400ch"): (93.8, 81.0),                 # 450S, 4 477 cm³
    ("Maserati", "MAS-L4-1.5C-260ch"): (78.0, 78.0),                # 4CL / 4CLT, 1 491 cm³
    ("Maserati", "MAS-L8-1.5C-120ch"): (60.0, 66.0),                # Tipo 26, 1 493 cm³
    ("Maserati", "MAS-L8-3.0C-365ch"): (69.0, 100.0),               # 8CTF, 2 991 cm³
    ("Maserati", "F1-MASERATI-8CM-3.0C-280ch"): (69.0, 100.0),      # 8C 3000, 2 991 cm³
    ("Maserati", "F1-MASERATI-V8RI-4.8C-320ch"): (84.0, 108.0),     # V8RI, 4 788 cm³
    ("Maserati", "F1-MASERATI-V12-2.5-315ch"): (68.7, 56.0),        # 250F T2 V12, 2 491 cm³
    # Bugatti classiques
    ("Bugatti", "Bugatti-1.5-16V-40ch"): (69.0, 100.0),             # Type 13 Brescia, 1 496 cm³
    ("Bugatti", "Bugatti-2.0-I8-90ch"): (60.0, 88.0),               # Type 35, 1 991 cm³
    ("Bugatti", "Bugatti-2.3-I8C-140ch"): (60.0, 100.0),            # Type 35B / 35T, 2 262 cm³
    ("Bugatti", "Bugatti-2.3-I8C-180ch"): (60.0, 100.0),            # Type 51-1, 2 262 cm³
    # Jaguar
    ("Jaguar", "AJ-V8-3.5-262ch"): (86.0, 76.5),                    # AJ-V8 3.5, 3 555 cm³
    ("Jaguar", "XK-2.4-113ch"): (83.0, 76.5),                       # XK 2.4, 2 483 cm³
    ("Jaguar", "XK-2.4-122ch"): (83.0, 76.5),
    ("Jaguar", "JAG-XK-3.4-COURSE-200ch"): (83.0, 106.0),           # XK 3.4, 3 442 cm³
    ("Jaguar", "JAG-XK-3.4-COURSE-250ch"): (83.0, 106.0),
    ("Jaguar", "JAG-XK-3.8-COURSE-300ch"): (87.0, 106.0),           # XK 3.8, 3 781 cm³
    ("Jaguar", "JAG-XK-3.8-COURSE-320ch"): (87.0, 106.0),
    ("Jaguar", "JAG-V12-5.0-XJ13-500ch"): (87.0, 70.0),             # XJ13, 4 991 cm³
    ("Jaguar", "JAG-V12-5.3-TWR-400ch"): (90.0, 70.0),              # V12 5.3, 5 343 cm³
    ("Jaguar", "JAG-V12-7.0-COURSE-730ch"): (94.0, 84.0),           # XJR-9/12, 6 995 cm³
    ("Jaguar", "JAG-V12-7.0-COURSE-750ch"): (94.0, 84.0),
    ("Jaguar", "JRV6-3.5TT-550ch"): (94.0, 84.0),                   # JRV-6 (XJ220), 3 498 cm³
    ("Jaguar", "JAG-V6-3.5TT-XJ220C-600ch"): (94.0, 84.0),
    # Koenigsegg
    ("Koenigsegg", "K10"): (90.2, 92.0),                            # CC8S 4.7 compresseur, 4 700 cm³
    ("Koenigsegg", "KOENIGSEGG-V8-4.7S-655ch"): (90.2, 92.0),
    ("Koenigsegg", "KOENIGSEGG-V8-4.7S-806ch"): (90.2, 92.0),       # CCR
    ("Koenigsegg", "Regera-1"): (92.0, 95.25),                      # Regera, 5 065 cm³
    ("Koenigsegg", "Regera-RS"): (92.0, 95.25),
    ("Koenigsegg", "KOENIGSEGG-V8-5.0TT-HYB-1500ch"): (92.0, 95.25),
    # Alfa Romeo / Mercedes-Benz anciens et course (décembre 2026)
    ("Alfa Romeo", "ALFA-12HP-2.4-22ch"): (80.0, 120.0),  # ALFA 12/15 HP, 2 413 cm³
    ("Alfa Romeo", "ALFA-12HP-2.4-25ch"): (80.0, 120.0),
    ("Alfa Romeo", "ALFA-24HP-4.1-42ch"): (100.0, 130.0),  # ALFA 24 HP, 4 084 cm³
    ("Alfa Romeo", "ALFA-40HP-6.1-70ch"): (110.0, 160.0),  # ALFA 40-60 HP, 6 082 cm³
    ("Alfa Romeo", "AR-RL-L6-3.0-71ch"): (76.0, 110.0),  # RL Sport / Super Sport, 2 994 cm³
    ("Alfa Romeo", "AR-RL-L6-3.0-83ch"): (76.0, 110.0),
    ("Alfa Romeo", "AR-RM-2.0-40ch"): (75.0, 110.0),  # RM Normale, 1 944 cm³
    ("Alfa Romeo", "AR-6C-1.5-44ch"): (62.0, 82.0),  # 6C 1500, 1 487 cm³
    ("Alfa Romeo", "AR-6C-1.5-54ch"): (62.0, 82.0),
    ("Alfa Romeo", "AR-6C-1.5C-76ch"): (62.0, 82.0),
    ("Alfa Romeo", "AR-6C-1.75-46ch"): (65.0, 88.0),  # 6C 1750, 1 752 cm³
    ("Alfa Romeo", "AR-6C-1.75-55ch"): (65.0, 88.0),
    ("Alfa Romeo", "AR-6C-1.75C-85ch"): (65.0, 88.0),
    ("Alfa Romeo", "AR-6C-1.75C-102ch"): (65.0, 88.0),
    ("Alfa Romeo", "AR-6C-2.3-70ch"): (70.0, 100.0),  # 6C 2300, 2 309 cm³
    ("Alfa Romeo", "AR-6C-2.3-95ch"): (70.0, 100.0),
    ("Alfa Romeo", "AR-6C-2.5-87ch"): (72.0, 100.0),  # 6C 2500, 2 443 cm³
    ("Alfa Romeo", "AR-6C-2.5-95ch"): (72.0, 100.0),
    ("Alfa Romeo", "AR-6C-2.5-110ch"): (72.0, 100.0),
    ("Alfa Romeo", "AR-8C-2.3C-142ch"): (65.0, 88.0),  # 8C 2300, 2 336 cm³
    ("Alfa Romeo", "AR-8C-2.3C-165ch"): (65.0, 88.0),
    ("Alfa Romeo", "AR-8C-2.3C-COURSE-165ch"): (65.0, 88.0),
    ("Alfa Romeo", "AR-8C-2.9C-180ch"): (68.0, 100.0),  # 8C 2900, 2 905 cm³
    ("Alfa Romeo", "AR-P2-L8-2.0C-155ch"): (61.0, 85.0),  # P2, 1 987 cm³
    ("Alfa Romeo", "AR-P3-L8-2.65C-215ch"): (65.0, 100.0),  # P3 Tipo B, 2 654 cm³
    ("Alfa Romeo", "AR-158-L8-1.5C-195ch"): (58.0, 70.0),  # 158/159 Alfetta, 1 479 cm³
    ("Alfa Romeo", "AR-158-L8-1.5C-425ch"): (58.0, 70.0),
    ("Alfa Romeo", "AR-33-V8-2.0-270ch"): (78.0, 52.2),  # Tipo 33 V8 2.0, 1 995 cm³
    ("Alfa Romeo", "AR-33-V8-3.0-400ch"): (86.0, 64.4),  # Tipo 33/3 V8 3.0, 2 993 cm³
    ("Alfa Romeo", "AR-115-B12-3.0-500ch"): (77.0, 53.6),  # flat-12 33TT12 / F1, 2 995 cm³
    ("Mercedes-Benz", "MB-M180-L6-2.2-80ch"): (80.0, 72.8),  # M180, 2 195 cm³
    ("Mercedes-Benz", "MB-M136-1.7-38ch"): (73.5, 100.0),  # M136 / OM636, 1 697 cm³
    ("Mercedes-Benz", "MB-OM636-1.7D-25ch"): (73.5, 100.0),
    ("Mercedes-Benz", "M136-1.8-52ch"): (75.0, 100.0),  # M136 1.8, 1 767 cm³
    ("Mercedes-Benz", "MB-M186-L6-3.0-115ch"): (85.0, 88.0),  # M186 / M194, 2 996 cm³
    ("Mercedes-Benz", "MB-M186-L6-3.0-160ch"): (85.0, 88.0),
    ("Mercedes-Benz", "MB-M194-L6-3.0-175ch"): (85.0, 88.0),
    ("Mercedes-Benz", "MB-M196-L8-2.5-290ch"): (76.0, 68.8),  # M196 R (W196), 2 497 cm³
    ("Mercedes-Benz", "MB-M196S-L8-3.0-310ch"): (78.0, 78.0),  # M196 S (300 SLR), 2 982 cm³
    ("Mercedes-Benz", "MB-M25-L8-3.4C-354ch"): (78.0, 88.0),  # M25 (W25), 3 364 cm³
    ("Mercedes-Benz", "MB-M125-L8-5.7C-646ch"): (94.0, 102.0),  # M125 (W125), 5 663 cm³
    ("Mercedes-Benz", "MB-M154-V12-3.0C-483ch"): (67.0, 70.0),  # M154 (W154), 2 962 cm³
    ("Mercedes-Benz", "MB-M24-L8-5.4C-180ch"): (88.0, 111.0),  # M24 (540 K), 5 401 cm³
    ("Mercedes-Benz", "MB-M06-L6-7.1C-225ch"): (100.0, 150.0),  # M06 (SSK), 7 069 cm³
    ("Mercedes-Benz", "MB-M07-L8-7.7C-200ch"): (95.0, 135.0),  # M07 (770), 7 655 cm³
    ("Mercedes-Benz", "MB-M119-5.0TT-C9-720ch"): (96.5, 85.0),  # M119 HL (Sauber C9), 4 973 cm³
    ("Mercedes-Benz", "MB-M102-2.5-DTM-373ch"): (97.3, 82.8),  # M102 2.5-16 Evolution, 2 463 cm³
    # Ford / Cosworth / Peugeot / Renault (décembre 2026)
    ("Ford", "FORD-T-2.9-20ch"): (95.25, 101.6),  # Model T, 3¾ × 4 in, 2 896 cm³
    ("Ford", "FORD-A-3.3-41ch"): (98.43, 107.95),  # Model A, 3⅞ × 4¼ in, 200,5 ci (3 285 cm³)
    ("Ford", "FORD-A-3.3-51ch"): (98.43, 107.95),
    ("Ford", "FORD-V8-2.2-60ch"): (66.04, 81.28),  # Flathead V8-60, 2,6 × 3,2 in, 136 ci
    ("Ford", "FORD-FLATHEAD-2.2-61ch"): (66.04, 81.28),
    ("Ford", "FORD-V8-3.6-90ch"): (77.79, 95.25),  # Flathead 221 ci
    ("Ford", "FORD-Y-3.9-132ch"): (88.9, 78.74),  # Y-block 239, 3,50 × 3,10 in
    ("Ford", "FORD-Y-4.2-163ch"): (92.08, 78.74),  # Y-block 256, 3,625 × 3,10 in
    ("Ford", "FORD-MEL-6.7-350ch"): (106.7, 94.0),  # MEL 410
    ("Ford", "FORD-428-7.0-340ch"): (104.9, 101.2),  # FE 428
    ("Cosworth", "COSWORTH-DFL-3.9-540ch"): (90.0, 77.7),  # DFL 3.9, 3 955 cm³
    ("Cosworth", "COSWORTH-DFX-2.65T-720ch"): (85.67, 57.3),  # DFX, 2 643 cm³
    ("Peugeot", "XV8-45ch"): (70.0, 62.0),  # X XV, 954 cm³
    ("Peugeot", "XV8-46ch"): (70.0, 62.0),
    ("Peugeot", "XY-62ch"): (75.0, 77.0),  # X XY, 1 360 cm³
    ("Peugeot", "XY-72ch"): (75.0, 77.0),
    ("Peugeot", "XY-80ch"): (75.0, 77.0),
    ("Peugeot", "XY-90ch"): (75.0, 77.0),
    ("Renault", "RENAULT-1.1-GORDINI-70ch"): (70.0, 72.0),  # R8 Gordini 1100 (type 804), 1 108 cm³
    ("Renault", "RENAULT-1.1-GORDINI-95ch"): (70.0, 72.0),
    ("Renault", "RENAULT-GORDINI-1.3-103ch"): (74.5, 72.0),  # R8 Gordini 1300 (type 812), 1 255 cm³
    ("Renault", "FR-R8G-1.3-110ch"): (74.5, 72.0),
    # Honda / BMW / Audi / Opel (décembre 2026)
    ("Honda", "F18-115ch"): (85.0, 81.5),  # F18A/F18B, 1 849 cm³
    ("Honda", "F18-136ch"): (85.0, 81.5),
    ("Honda", "HONDA-F18-115ch"): (85.0, 81.5),
    ("Honda", "HONDA-E07A-0.66-64ch"): (66.0, 64.0),  # E07A, 656 cm³
    ("Honda", "NSX-HYB-3.5-581ch"): (91.0, 89.5),  # JNC1 (NSX II), 3 493 cm³
    ("Honda", "NSX-HYB-3.5-608ch"): (91.0, 89.5),
    ("Honda", "HONDA-S-0.8-70ch"): (60.0, 70.0),  # S800, 791 cm³
    ("BMW", "BMW-L6-1.2-30ch"): (56.0, 80.0),  # M78 303, 1 182 cm³
    ("BMW", "BMW-L6-1.5-34ch"): (58.0, 94.0),  # M78 315, 1 490 cm³
    ("BMW", "BMW-L6-1.5-40ch"): (58.0, 94.0),
    ("BMW", "BMW-L6-1.9-45ch"): (65.0, 96.0),  # M78 319, 1 911 cm³
    ("BMW", "BMW-L6-1.9-55ch"): (65.0, 96.0),
    ("BMW", "BMW-M78-2.0-45ch"): (66.0, 96.0),  # M78 326, 1 971 cm³
    ("BMW", "BMW-M78-2.0-50ch"): (66.0, 96.0),
    ("BMW", "BMW-M78-2.0-55ch"): (66.0, 96.0),
    ("BMW", "S14-2.5-300ch"): (95.0, 87.0),  # S14B25, 2 467 cm³
    ("BMW", "S14-2.5-370ch"): (95.0, 87.0),
    ("Audi", "AUDI-F103-1.5-55ch"): (80.0, 74.4),  # M118 1.5 (Audi 60), 1 496 cm³
    ("Audi", "AUDI-F103-1.7-72ch"): (80.0, 84.4),  # M118 1.7, 1 697 cm³
    ("Audi", "AUDI-F103-1.7-75ch"): (80.0, 84.4),
    ("Audi", "AUDI-F103-1.7-80ch"): (80.0, 84.4),
    ("Audi", "AUDI-F103-1.8-80ch"): (81.5, 84.4),  # M118 1.8 (Super 90), 1 761 cm³
    ("Audi", "AUDI-F103-1.8-90ch"): (81.5, 84.4),
    ("Audi", "AUDI-F103-1.8-100ch"): (81.5, 84.4),
    ("Opel", "R-OPEL-C20XE-2.0-230ch"): (86.0, 86.0),  # C20XE, 1 998 cm³
    ("Opel", "R-OPEL-C20XE-2.0-260ch"): (86.0, 86.0),
    # Citroën / Lancia / Toyota / Chevrolet (décembre 2026)
    ("Citroën", "CITROEN-L4-1.9-46ch"): (78.0, 100.0),  # Traction 11, 1 911 cm³
    ("Citroën", "CITROEN-L4-1.6-35ch"): (72.0, 100.0),  # Traction 7C, 1 628 cm³
    ("Citroën", "I4_1.6L"): (72.0, 100.0),
    ("Lancia", "LANCIA-V4-1.6-HF-160ch"): (82.0, 75.0),  # Fulvia 1.6 HF, 1 584 cm³
    ("Lancia", "LANCIA-V4-1.1-58ch"): (72.0, 67.0),  # Fulvia 1.1, 1 091 cm³
    ("Lancia", "LANCIA-V4-0.9-29ch"): (65.0, 68.0),  # Ardea, 903 cm³
    ("Lancia", "LANCIA-V4-1.2-35ch"): (69.85, 78.0),  # Augusta, 1 196 cm³
    ("Lancia", "LANCIA-V4-2.1-50ch"): (75.0, 120.0),  # Lambda 2.1, 2 119 cm³
    ("Lancia", "LANCIA-V6-3.3-D24-265ch"): (88.0, 90.0),  # D24, 3 284 cm³
    ("Lancia", "LANCIA-V8-2.5-D50-260ch"): (73.6, 73.1),  # D50, 2 488 cm³
    ("Lancia", "F1-LANCIA-V8-2.5-275ch"): (76.0, 68.5),  # D50 évolution 275 ch, 2 486 cm³
    ("Toyota", "TOY-3M-2.0-150ch"): (75.0, 75.0),  # M / 3M (2000GT), 1 988 cm³
    ("Toyota", "TOY-M-2.0-105ch"): (75.0, 75.0),
    ("Chevrolet", "CHV-DZ302-5.0-450ch"): (101.6, 76.2),  # 302 DZ, 4,00 × 3,00 in
    ("Chevrolet", "I6_3.8L_OHV"): (98.43, 82.55),  # 230 L6, 3,875 × 3,25 in
    # Simca / Nissan / Volkswagen / Tata (décembre 2026)
    ("Simca", "POISSY-1.2-80ch"): (74.0, 70.0),  # Poissy 1 204 cm³
    ("Simca", "POISSY-1.2-85ch"): (74.0, 70.0),
    ("Simca", "1200-1.2"): (74.0, 70.0),
    ("Simca", "POISSY-1.4-83ch"): (76.7, 78.0),  # Poissy 1 442 cm³
    ("Simca", "POISSY-1.4-85ch"): (76.7, 78.0),
    ("Simca", "SIMCA-1.4-80ch"): (76.7, 78.0),
    ("Simca", "SIMCA-1.4-90ch"): (76.7, 78.0),
    ("Simca", "Simca-1.6"): (80.6, 78.0),  # Poissy 1 592 cm³
    ("Simca", "SIMCA-1.6-88ch"): (80.6, 78.0),
    ("Simca", "SIMCA-1.6-90ch"): (80.6, 78.0),
    ("Simca", "SIMCA-1.6-92ch"): (80.6, 78.0),
    ("Simca", "SIMCA-TYPE-1.3-54ch"): (74.0, 75.0),  # Flash / Rush 1 290 cm³
    ("Simca", "SIMCA-TYPE-1.3-57ch"): (74.0, 75.0),
    ("Simca", "SIMCA-TYPE-1.3-62ch"): (74.0, 75.0),
    ("Simca", "SIMCA-TYPE-1.3-70ch"): (74.0, 75.0),
    ("Simca", "1301-1.3"): (74.0, 75.0),
    ("Simca", "SIMCA-TYPE-1.5-69ch"): (75.2, 83.0),  # Type 342, 1 475 cm³
    ("Simca", "SIMCA-TYPE-1.5-81ch"): (75.2, 83.0),
    ("Simca", "1501-1.5"): (75.2, 83.0),
    ("Nissan", "FJ24-2.3-240ch"): (92.0, 88.0),  # FJ24 (240RS), 2 340 cm³
    ("Nissan", "R-NISSAN-SR20-KIT-260ch"): (86.0, 86.0),  # SR20, 1 998 cm³
    ("Volkswagen", "EA827-1.7-75ch"): (79.5, 86.4),  # EA827 1.7, 1 715 cm³
    ("Volkswagen", "VW-1.7-71ch"): (79.5, 86.4),
    ("Volkswagen", "VW-1.7-OMNI-70ch"): (79.5, 86.4),
    ("Volkswagen", "VW-B4-1.1-40ch"): (75.0, 64.0),  # boxer 1100, 1 131 cm³
    ("Volkswagen", "BOXER-1.0-24ch"): (70.0, 64.0),  # boxer 985 cm³
    # Coventry Climax / TVR / DeSoto / Chrysler / Glas / Lincoln (décembre 2026)
    ("Coventry Climax", "CLIMAX-1.1-34ch"): (63.0, 90.0),  # OC, 1 122 cm³
    ("Coventry Climax", "CLIMAX-FWA-1.1-75ch"): (72.4, 66.7),  # FWA, 1 098 cm³
    ("Coventry Climax", "CLIMAX-1.1-84ch"): (72.4, 66.7),
    ("Coventry Climax", "CLIMAX-FWE-1.2-76ch"): (76.2, 66.7),  # FWE, 1 216 cm³
    ("Coventry Climax", "CLIMAX-FWE-1.2-84ch"): (76.2, 66.7),
    ("Coventry Climax", "CLIMAX-FPF-2.5-240ch"): (94.0, 89.9),  # FPF 2.5, 2 495 cm³
    ("Coventry Climax", "F1-CLIMAX-FPF-2.5-180ch"): (94.0, 89.9),
    ("Coventry Climax", "F1-CLIMAX-FPF-2.5-240ch"): (94.0, 89.9),
    ("Coventry Climax", "F1-CLIMAX-FPF-1.5-141ch"): (81.2, 71.1),  # FPF 1.5, 1 475 cm³
    ("Coventry Climax", "F1-CLIMAX-FPF-1.5-151ch"): (81.2, 71.1),
    ("TVR", "AJP8-4.2-365ch"): (88.0, 86.0),  # Speed Eight 4.2, 4 185 cm³
    ("TVR", "AJP8-4.5-426ch"): (91.0, 86.0),  # Speed Eight 4.5, 4 475 cm³
    ("TVR", "TVR-Sagaris-4.0"): (96.0, 92.0),  # Speed Six 4.0, 3 996 cm³
    ("TVR", "TVR-Tuscan-4.0"): (96.0, 92.0),
    ("TVR", "TVR-SPEED6-4.0-COURSE-500ch"): (96.0, 92.0),
    ("TVR", "TVR-350i"): (88.9, 71.12),  # Rover V8 3.5, 3 528 cm³
    ("TVR", "TVR-Chimaera-4.0"): (94.0, 71.12),  # Rover V8 4.0, 3 946 cm³
    ("TVR", "TVR-Griffith-4.0"): (94.0, 71.12),
    ("TVR", "TVR-V8-4.3-284ch"): (94.0, 77.0),  # Rover V8 4.3 TVR Power, 4 280 cm³
    ("DeSoto", "FIREDOME-4.5-162ch"): (92.08, 84.94),  # FireDome 276
    ("DeSoto", "HEMI-4.8-188ch"): (94.49, 84.94),  # FireDome 291
    ("DeSoto", "HEMI-4.8-203ch"): (94.49, 84.94),
    ("DeSoto", "HEMI-5.4-259ch"): (94.49, 96.52),  # FireDome 330
    ("Chrysler", "FIREPOWER-5.8-284ch"): (100.0, 92.08),  # FirePower 354
    ("Chrysler", "CHRYSLER-LA-5.6-285ch"): (102.6, 84.1),  # LA 340
    ("Chrysler", "SLANT6-3.2-127ch"): (86.36, 92.46),  # Slant-6 198, 3,40 × 3,64 in
    ("Chrysler", "POLY-5.2-233ch"): (99.31, 84.07),  # A 318 Poly, 3,91 × 3,31 in
    ("Glas", "GLAS-V8-2.6-140ch"): (75.0, 73.0),  # Glas V8 2600, 2 580 cm³
    ("Glas", "GLAS-V8-3.0-160ch"): (78.0, 78.0),  # Glas 3000 V8, 2 982 cm³
    ("Lincoln", "LINCOLN-Y-5.2-162ch"): (96.52, 88.9),  # Y-block 317
    ("Lincoln", "LINCOLN-Y-5.2-208ch"): (96.52, 88.9),
    ("Lincoln", "LINCOLN-Y-6.0-289ch"): (101.6, 92.87),  # Y-block 368
    ("Lincoln", "LINCOLN-Y-6.0-304ch"): (101.6, 92.87),
    ("Lincoln", "LINCOLN-V12-4.4-112ch"): (69.85, 95.25),  # Zephyr V12 267
    ("Lincoln", "LINCOLN-V12-4.8-132ch"): (73.03, 95.25),  # Zephyr V12 292
    # Holden / Delahaye / Willys / Delage (décembre 2026)
    ("Holden", "HOLDEN-RED-2.4-101ch"): (82.55, 76.2),  # Red 149, 3,25 × 3,00 in
    ("Holden", "Red I6"): (82.55, 76.2),
    ("Holden", "HOLDEN-RED-2.6-116ch"): (85.73, 76.2),  # Red 161, 3,375 × 3,00 in
    ("Holden", "HOLDEN-RED-2.9-116ch"): (90.5, 76.2),  # Red 179, 3,563 × 3,00 in
    ("Holden", "HOLDEN-RED-2.9-142ch"): (90.5, 76.2),
    ("Holden", "HOLDEN-GREY-2.3-76ch"): (77.8, 79.4),  # Grey 138, 3,062 × 3,125 in
    ("Holden", "253 V8"): (92.08, 77.77),  # Holden V8 253, 3,625 × 3,062 in
    ("Delahaye", "DELAHAYE-L6-3.6-95ch"): (84.0, 107.0),  # 135 M / MS, 3 557 cm³
    ("Delahaye", "DELAHAYE-L6-3.6-115ch"): (84.0, 107.0),
    ("Delahaye", "DELAHAYE-L6-3.6-130ch"): (84.0, 107.0),
    ("Delahaye", "DELAHAYE-L6-3.6-152ch"): (84.0, 107.0),
    ("Delahaye", "DELAHAYE-L6-3.6-CS-160ch"): (84.0, 107.0),
    ("Delahaye", "DELAHAYE-L6-3.2-95ch"): (80.0, 107.0),  # 135 3.2, 3 227 cm³
    ("Willys", "GO-DEVIL-2.2-61ch"): (79.4, 111.1),  # Go Devil / Hurricane 134, 3,125 × 4,375 in
    ("Willys", "GO-DEVIL-2.2-64ch"): (79.4, 111.1),
    ("Willys", "HURRICANE-F-2.2-76ch"): (79.4, 111.1),
    ("Willys", "WILLYS-L4-2.2-49ch"): (79.4, 111.1),
    ("Willys", "WILLYS-L4-2.2-69ch"): (79.4, 111.1),
    ("Willys", "WILLYS-L6-2.6-76ch"): (79.4, 88.9),  # Lightning / BF-161, 3,125 × 3,5 in
    ("Willys", "WILLYS-F6-2.6-91ch"): (79.4, 88.9),
    ("Delage", "DELAGE-L8-4.1-105ch"): (77.0, 109.0),  # D8, 4 061 cm³
    ("Delage", "DELAGE-L8-4.1-120ch"): (77.0, 109.0),
    ("Delage", "DELAGE-L8-1.5C-170ch"): (55.8, 76.0),  # 15 S8, 1 488 cm³
    ("Delage", "DELAGE-V12-2.0-120ch"): (51.3, 80.0),  # 2LCV, 1 984 cm³
    ("Delage", "DELAGE-V12-2.0-190ch"): (51.3, 80.0),
    # Volvo / Lada / Moskvitch / Skoda / Wartburg (décembre 2026)
    ("Volvo", "B4184S-115ch"): (83.0, 82.4),  # B4184S, 1 783 cm³
    ("Volvo", "B4184S11-125ch"): (83.0, 82.4),
    ("Volvo", "B8444-BT-659ch"): (94.0, 79.5),  # B8444S 4.4 (base biturbo), 4 414 cm³
    ("Volvo", "VOLVO-B18-RALLYE-110ch"): (84.14, 80.0),  # B18, 1 778 cm³
    ("Facel Vega", "VOLVO-B18-1.8-108ch"): (84.14, 80.0),  # Volvo B18 (Facellia F2), 1 778 cm³
    ("Lada", "VAZ-1.5-72ch"): (76.0, 80.0),  # VAZ-2103, 1 452 cm³
    ("Lada", "VAZ-1.5-75ch"): (76.0, 80.0),
    ("Lada", "VAZ-1.7-80ch"): (82.0, 80.0),  # VAZ-21213, 1 690 cm³
    ("Lada", "VAZ-1.7-83ch"): (82.0, 80.0),
    ("Lada", "LADA-Vesta-1.6"): (82.0, 75.6),  # VAZ-21129, 1 596 cm³
    ("Moskvitch", "M408-1.4"): (76.0, 75.0),  # MZMA-408, 1 357 cm³
    ("Moskvitch", "MZMA-1.4-45ch"): (76.0, 75.0),
    ("Moskvitch", "MZMA-1.4-50ch"): (76.0, 75.0),
    ("Skoda", "Skoda-105-1.2"): (72.0, 72.0),  # 742.12, 1 174 cm³
    ("Skoda", "SKODA-1.3-130RS-140ch"): (75.5, 72.0),  # 130 RS, 1 289 cm³
    ("Skoda", "R-SKODA-1.3-130ch"): (75.5, 72.0),
    ("Wartburg", "311-1.0"): (73.5, 78.0),  # 311/353 deux-temps, 991 cm³
    # AMC / Cadillac (décembre 2026)
    ("AMC", "AMC-2.5-83ch"): (98.43, 80.96),  # AMC 150, 3,875 × 3,1875 in
    ("AMC", "AMC-2.5-113ch"): (98.43, 80.96),
    ("AMC", "AMC-2.5-122ch"): (98.43, 80.96),
    ("AMC", "AMC-4.0-193ch"): (98.4, 86.7),  # AMC 242, 3,875 × 3,414 in
    ("AMC", "AMC-5.4V8-274ch"): (101.6, 82.55),  # AMC 327, 4,00 × 3,25 in
    ("AMC", "AMC-V8-5.4-259ch"): (101.6, 82.55),
    ("Jeep", "AMC-5.4V8-254ch"): (101.6, 82.55),  # AMC 327, 4,00 × 3,25 in
    ("Cadillac", "CAD-V8-5.4-1950-160ch"): (96.84, 92.08),  # 331, 3,8125 × 3,625 in
    ("Cadillac", "CADILLAC-V8-5.4-162ch"): (96.84, 92.08),
    ("Cadillac", "CADILLAC-V8-5.4-213ch"): (96.84, 92.08),
    # Mercury / Buick / Lancia rallye / Suzuki / Alpine / Daihatsu (décembre 2026)
    ("Mercury", "2.3-L4-Turbo"): (96.01, 79.4),  # Ford Lima 2.3, 3,780 × 3,126 in
    ("Mercury", "3.0-V6"): (89.0, 80.0),  # Ford Vulcan 3.0, 3,504 × 3,150 in
    ("Mercury", "Mariner-V6-3.0"): (89.0, 79.5),  # Duratec 30, 3,504 × 3,130 in
    ("Mercury", "Sable-ST-3.0"): (89.0, 79.5),
    ("Mercury", "4.6-V8"): (90.2, 90.0),  # Modular 4.6
    ("Mercury", "Cougar-V8-225"): (90.2, 90.0),
    ("Mercury", "5.4-V8"): (90.2, 105.8),  # Modular 5.4
    ("Mercury", "4.9-V8"): (101.6, 76.2),  # Ford 302, 4,00 × 3,00 in
    ("Mercury", "5.0-V8"): (101.6, 76.2),
    ("Buick", "DAUNTLESS-3.7-162ch"): (95.25, 86.36),  # Buick 225 V6, 3,75 × 3,40 in
    ("Buick", "BUICK-V6-4.1-127ch"): (100.7, 86.36),  # Buick 252 V6, 3,965 × 3,40 in
    ("Abarth", "R-LANCIA-037-2.0C-265ch"): (84.0, 90.0),  # Lancia 037, 1 995 cm³
    ("Abarth", "R-LANCIA-S4-1.8TC-480ch"): (88.5, 71.5),  # Delta S4, 1 759 cm³
    ("Suzuki", "F8A-0.8-40ch"): (62.0, 66.0),  # F8A, 797 cm³
    ("Suzuki", "F8A-0.8-41ch"): (62.0, 66.0),
    ("Suzuki", "J18-1.8-120ch"): (84.0, 83.0),  # J18, 1 840 cm³
    ("Suzuki", "SUZUKI-M16-1.6-S1600-210ch"): (78.0, 83.0),  # M16A, 1 586 cm³
    ("Suzuki", "R-SUZUKI-M16-S1600-210ch"): (78.0, 83.0),
    ("Alpine", "Sierra-1.0-51ch"): (65.0, 72.0),  # Sierra / Cléon-Fonte 956 cm³
    ("Alpine", "Sierra-1.0-70ch"): (65.0, 72.0),
    ("Alpine", "Sierra-1.1-66ch"): (70.0, 72.0),  # Sierra 1 108 cm³
    ("Alpine", "Sierra-1.1-95ch"): (70.0, 72.0),
    ("Alpine", "A110_1.1"): (70.0, 72.0),
    ("Alpine", "Ventoux-0.85-37ch"): (58.0, 80.0),  # Ventoux 845 cm³
    ("Alpine", "ALP-M5P-1.8T-COURSE-270ch"): (79.7, 90.1),  # M5P 1.8 TCe (A110)
    ("Alpine", "ALP-M5P-1.8T-COURSE-300ch"): (79.7, 90.1),
    ("Alpine", "ALP-M5P-1.8T-COURSE-345ch"): (79.7, 90.1),
    ("Daihatsu", "ED-0.85-42ch"): (66.6, 81.0),  # ED-10/20, 847 cm³
    ("Daihatsu", "ED-CS_0.8"): (66.6, 81.0),
    ("Daihatsu", "JB-0.66T-68ch"): (61.0, 56.4),  # JB, 659 cm³
    ("Daihatsu", "DL-2.8TD-101ch"): (92.0, 104.0),  # DL, 2 765 cm³
    # Peugeot (Poissy) / Renault / Fiat Twin Cam (décembre 2026)
    ("Peugeot", "POISSY-1.1-55ch"): (74.0, 65.0),  # Simca Poissy 1 118 cm³
    ("Peugeot", "POISSY-1.3-64ch"): (76.7, 70.0),  # Simca Poissy 1 294 cm³
    ("Renault", "F1-RENAULT-EF-1.5T-520ch"): (86.0, 42.8),  # EF1 turbo, 1 492 cm³
    ("Renault", "F1-RENAULT-EF-1.5T-525ch"): (86.0, 42.8),
    ("Renault", "RENAULT-V6-3.5-TROPHY-360ch"): (95.5, 81.4),  # Nissan VQ35 (Mégane Trophy V6)
    ("Renault", "RENAULT-1.3-66-57ch"): (73.0, 77.0),  # Cléon-Fonte 1 289 cm³
    ("Fiat", "R-FIAT-1.8-124-180ch"): (84.0, 79.2),  # Twin Cam 1 756 cm³
    ("Fiat", "R-FIAT-2.0-131-230ch"): (84.0, 90.0),  # Twin Cam 1 995 cm³
    # Packard / Hudson / Nash / Studebaker (décembre 2026)
    ("Packard", "PACKARD-L8-4.6-122ch"): (82.55, 107.95),  # L8 282, 3,25 × 4,25 in
    ("Packard", "PACKARD-L8-4.6-127ch"): (82.55, 107.95),
    ("Packard", "PACKARD-L8-5.4-157ch"): (88.9, 107.95),  # L8 327, 3,5 × 4,25 in
    ("Packard", "PACKARD-L8-5.4-183ch"): (88.9, 107.95),
    ("Packard", "PACKARD-L8-5.8-167ch"): (88.9, 117.48),  # L8 356, 3,5 × 4,625 in
    ("Packard", "PACKARD-L8-5.9-215ch"): (90.49, 114.3),  # L8 359 (1954), 3 9/16 × 4,5 in
    ("Packard", "PACKARD-L8-6.3-107ch"): (88.9, 127.0),  # L8 384, 3,5 × 5 in
    ("Packard", "PACKARD-L8-6.3-122ch"): (88.9, 127.0),
    ("Packard", "PACKARD-L8-6.3-132ch"): (88.9, 127.0),
    ("Packard", "PACKARD-V8-5.2-211ch"): (96.84, 88.9),  # V8 320, 3,8125 × 3,5 in
    ("Packard", "PACKARD-V8-5.8-264ch"): (101.6, 88.9),  # V8 352, 4,0 × 3,5 in
    ("Packard", "PACKARD-V8-5.8-279ch"): (101.6, 88.9),
    ("Packard", "PACKARD-V8-6.1-294ch"): (104.78, 88.9),  # V8 374, 4,125 × 3,5 in
    ("Packard", "PACKARD-V8-6.1-314ch"): (104.78, 88.9),
    ("Hudson", "HUDSON-L6-3.8-129ch"): (90.49, 98.43),  # L6 232, 3 9/16 × 3 7/8 in
    ("Hudson", "HUDSON-L6-3.8-142ch"): (90.49, 98.43),
    ("Hudson", "HUDSON-L6-4.3-123ch"): (90.49, 111.13),  # L6 262, 3 9/16 × 4 3/8 in
    ("Hudson", "HUDSON-L8-4.2-102ch"): (76.2, 114.3),  # L8 254, 3,0 × 4,5 in
    ("Hudson", "HUDSON-L8-4.2-130ch"): (76.2, 114.3),
    ("Hudson", "HUDSON-L8-4.2-96ch"): (76.2, 114.3),
    ("Nash", "NASH-L6-2.8-76ch"): (79.38, 95.25),  # L6 172,6, 3 1/8 × 3 3/4 in
    ("Nash", "NASH-L6-2.8-83ch"): (79.38, 95.25),
    ("Nash", "NASH-L6-3.0-83ch"): (79.38, 101.6),  # L6 184, 3 1/8 × 4 in
    ("Nash", "NASH-L6-3.0-86ch"): (79.38, 101.6),
    ("Nash", "NASH-L6-3.2-91ch"): (79.38, 107.95),  # L6 195,6, 3 1/8 × 4 1/4 in
    ("Nash", "NASH-L6-3.2-101ch"): (79.38, 107.95),
    ("Studebaker", "STUDE-V8-4.3-142ch"): (90.49, 82.55),  # V8 259, 3 9/16 × 3 1/4 in
    ("Studebaker", "STUDE-V8-4.3-182ch"): (90.49, 82.55),
    # Triumph / Toyota / Mitsubishi (décembre 2026)
    ("Triumph", "TRIUMPH-TR-2.0-90ch"): (83.0, 92.0),  # Standard wet-liner 1 991 cm³ (TR2/TR3)
    ("Triumph", "TRIUMPH-TR-2.0-95ch"): (83.0, 92.0),
    ("Triumph", "TRIUMPH-TR-2.0-100ch"): (83.0, 92.0),
    ("Triumph", "TRIUMPH-TR-2.1-105ch"): (86.0, 92.0),  # Standard wet-liner 2 138 cm³ (TR4)
    ("Triumph", "TRIUMPH-V8-3.0-147ch"): (86.0, 64.5),  # V8 Stag 2 997 cm³
    ("Toyota", "TOY-2K-1.0-47ch"): (72.0, 61.0),  # 2K 993 cm³
    ("Mitsubishi", "MITSU-4G63T-RALLYE-290ch"): (85.0, 88.0),  # 4G63 1 997 cm³
    ("Mitsubishi", "MITSU-4G63T-RALLYE-300ch"): (85.0, 88.0),
    ("Mitsubishi", "R-MITSU-4G63T-280ch"): (85.0, 88.0),
    ("Mitsubishi", "NE19-0.5-21ch"): (70.0, 64.0),  # NE19A 493 cm³
    # NSU / Glas / DKW / Chevrolet Vega / Ford Essex V4 et Lima (décembre 2026)
    ("NSU", "NSU-2CYL-0.6-20ch"): (75.0, 66.0),  # Prinz bicylindre 583 cm³
    ("NSU", "NSU-2CYL-0.6-23ch"): (75.0, 66.0),
    ("NSU", "NSU-2CYL-0.6-30ch"): (76.0, 66.0),  # Prinz 4 bicylindre 598 cm³
    ("NSU", "NSU-2CYL-0.6-36ch"): (76.0, 66.0),
    ("NSU", "NSU-4CYL-1.0-43ch"): (69.0, 66.6),  # Prinz 1000 / TTS 996 cm³
    ("NSU", "NSU-4CYL-1.0-70ch"): (69.0, 66.6),
    ("NSU", "NSU-4CYL-1.1-53ch"): (72.0, 66.6),  # Typ 110 / 1000 TT 1 085 cm³
    ("NSU", "NSU-4CYL-1.1-55ch"): (72.0, 66.6),
    ("NSU", "NSU-4CYL-1.2-55ch"): (75.0, 66.6),  # 1200 / TT 1 177 cm³
    ("NSU", "NSU-4CYL-1.2-65ch"): (75.0, 66.6),
    ("Glas", "GLAS-1.0-42ch"): (72.0, 61.0),  # 1004 992 cm³
    ("Glas", "GLAS-1.0-64ch"): (72.0, 61.0),
    ("Glas", "GLAS-1.3-75ch"): (75.0, 73.0),  # 1304 1 290 cm³
    ("Glas", "GLAS-1.3-85ch"): (75.0, 73.0),
    ("Glas", "GLAS-2T-0.25-14ch"): (53.0, 56.0),  # Goggomobil 247 cm³
    ("Glas", "GLAS-2T-0.3-15ch"): (58.0, 56.0),  # Goggomobil 296 cm³
    ("Glas", "GLAS-2T-0.4-20ch"): (67.0, 56.0),  # Goggomobil 395 cm³
    ("Glas", "GLAS-ISAR-0.6-20ch"): (72.0, 72.0),  # Isar T 600, 584 cm³
    ("Glas", "GLAS-ISAR-0.7-30ch"): (78.0, 72.0),  # Isar T 700, 688 cm³
    ("DKW", "DKW-2T-1.2-60ch"): (81.0, 76.0),  # F102 1 175 cm³
    ("DKW", "DKW-2T-0.75-34ch"): (68.0, 68.0),  # Junior 741 cm³
    ("Chevrolet", "CHV-VEGA-2.3-79ch"): (88.9, 92.1),  # Vega 2300, 3,501 × 3,625 in
    ("Chevrolet", "CHV-VEGA-2.3-91ch"): (88.9, 92.1),
    ("Ford", "ESSEX-V4-1.7-65ch"): (93.66, 60.35),  # Essex V4 1.7
    ("Ford", "FORD-LIMA-2.5-121ch"): (96.01, 86.39),  # Lima 2.5 OHC, 3,780 × 3,401 in
    # Citroën anciennes / Mercedes diesel / Honda / BMW 700 / Lancia Aurelia (décembre 2026)
    ("Citroën", "CIT-C-0.86-11ch"): (55.0, 90.0),  # Type C 5 HP, 856 cm³
    ("Citroën", "CIT-C4-1.6-30ch"): (72.0, 100.0),  # C4, 1 628 cm³
    ("Citroën", "CIT-C6-L6-2.4-45ch"): (72.0, 100.0),  # C6, 2 442 cm³
    ("Mercedes-Benz", "MB-OM-5.7D-100ch"): (97.0, 128.0),  # OM352, 5 675 cm³
    ("Mercedes-Benz", "MB-OM-5.7D-84ch"): (97.0, 128.0),
    ("Mercedes-Benz", "MB-OM352A-5.7TD-130ch"): (97.0, 128.0),
    ("Mercedes-Benz", "MB-OM470-10.7D-394ch"): (125.0, 145.0),  # OM470, 10 677 cm³
    ("Mercedes-Benz", "MB-OM457-12.0D-428ch"): (128.0, 155.0),  # OM457, 11 967 cm³
    ("Honda", "HONDA-S-0.6-57ch"): (54.5, 65.0),  # S600, 606 cm³
    ("Honda", "B18-132ch"): (81.0, 89.0),  # B18B, 1 834 cm³
    ("Honda", "B18-144ch"): (81.0, 89.0),
    ("BMW", "BMW-2C-0.7-30ch"): (78.0, 73.0),  # BMW 700 flat-twin, 697 cm³
    ("BMW", "BMW-2C-0.7-40ch"): (78.0, 73.0),
    ("Lancia", "AURELIA-V6-2.0-56ch"): (72.0, 81.5),  # Aurelia V6 1 991 cm³
    # Cummins / ZIL / GAZ (décembre 2026)
    ("Cummins", "CUMMINS-6BT-5.9-205ch"): (102.0, 120.0),  # B-series 5.9, 5 883 cm³
    ("ZIL", "ZIL-130-V8-6.0-150ch"): (100.0, 95.0),  # ZIL-130, 6 L
    ("ZIL", "ZIL-V8-6.0-200ch"): (100.0, 95.0),
    ("GAZ", "GAZ-51-L6-3.5-70ch"): (82.0, 110.0),  # GAZ-51/53F 6 cyl., 3,48 L
    ("GAZ", "GAZ-13-V8-5.5-195ch"): (100.0, 88.0),  # GAZ-13 V8, S/D 0,88, 5 526 cm³
    ("GAZ", "GAZ-14-V8-5.5-220ch"): (100.0, 88.0),
    # Hindustan / Isuzu (décembre 2026)
    ("Hindustan Motors", "BMC A Series 1.5"): (73.025, 88.9),  # BMC série B 1 489 cm³ (code fiche « A Series » erroné)
    ("Hindustan Motors", "BMC-B-1.5D-37ch"): (73.025, 88.9),
    ("Hindustan Motors", "GM‑Opel 1.9 CIH"): (93.0, 69.8),  # Opel CIH 1 897 cm³
    ("Hindustan Motors", "GM‑Opel 2.0 CIH"): (95.0, 69.8),  # Opel CIH 1 979 cm³
    ("Hindustan Motors", "Isuzu C190"): (86.0, 84.0),  # Isuzu C190 1 951 cm³
    ("Isuzu", "G150-68ch"): (79.0, 75.0),  # G150 1 471 cm³
    # Vauxhall / Horch (décembre 2026)
    ("Vauxhall", "VX-OHV-1.1-45ch"): (74.3, 60.96),  # Viva HA 1 057 cm³
    ("Vauxhall", "VX-OHV-1.2-48ch"): (77.7, 60.96),  # Viva HB/HC 1 159 cm³
    ("Vauxhall", "VX-OHV-1.2-50ch"): (77.7, 60.96),
    ("Vauxhall", "VX-OHV-1.2-53ch"): (77.7, 60.96),
    ("Vauxhall", "VX-OHV-1.2-61ch"): (77.7, 60.96),
    ("Vauxhall", "VX-OHV-1.2-70ch"): (77.7, 60.96),
    ("Vauxhall", "VX-OHV-1.3-54ch"): (81.0, 60.96),  # Viva HC 1 256 cm³
    ("Vauxhall", "VX-OHV-1.3-59ch"): (81.0, 60.96),
    ("Vauxhall", "VX-SL-1.8-78ch"): (85.73, 76.2),  # Slant-4 1 759 cm³
    ("Vauxhall", "VX-SL-2.3-16V-137ch"): (97.54, 76.2),  # Slant-4 2 279 cm³
    ("Horch", "HORCH-V8-3.0-62ch"): (75.0, 85.0),  # 830 V8 3 004 cm³
    ("Horch", "HORCH-V8-3.5-75ch"): (78.0, 92.0),  # 830 BL V8 3 517 cm³
    ("Horch", "HORCH-V8-3.5-80ch"): (78.0, 92.0),
    ("Horch", "HORCH-V8-3.8-90ch"): (78.0, 100.0),  # 830 BL / 930 V V8 3 823 cm³
    ("Horch", "HORCH-L8-4.9-100ch"): (87.0, 104.0),  # 850/853 L8 4 944 cm³
    ("Horch", "HORCH-L8-4.9-120ch"): (87.0, 104.0),
    # Hispano-Suiza / Lycoming (Duesenberg J) / De Tomaso / Oldsmobile (décembre 2026)
    ("Hispano-Suiza", "HS H6"): (100.0, 140.0),  # H6 6 597 cm³
    ("Hispano-Suiza", "HS-L6-6.6-135ch"): (100.0, 140.0),
    ("Hispano-Suiza", "HS-L6-8.0-160ch"): (110.0, 140.0),  # H6B/H6C 7 983 cm³
    ("Hispano-Suiza", "HS-V12-9.4-220ch"): (100.0, 100.0),  # J12 9,4 L
    ("Lycoming", "LYCOMING-J-6.9-269ch"): (95.25, 120.65),  # Duesenberg J 420, 3,75 × 4,75 in
    ("Lycoming", "LYCOMING-J-6.9SC-324ch"): (95.25, 120.65),
    ("Lycoming", "LYCOMING-J-6.9SC-406ch"): (95.25, 120.65),
    ("De Tomaso", "Ford_4.6_V8_305"): (90.2, 90.0),  # Ford Modular 4.6
    ("De Tomaso", "Ford_V8_320"): (90.2, 90.0),
    ("De Tomaso", "FORD-MOD-4.6-309ch"): (90.2, 90.0),
    ("De Tomaso", "Ford_5.0_V8_Supercharged_700"): (92.2, 92.7),  # Ford Coyote 5.0
    ("De Tomaso", "FORD-COYOTE-5.0SC-710ch"): (92.2, 92.7),
    ("De Tomaso", "FORD-289-4.7-310ch"): (101.6, 72.9),  # Ford 289, 4,00 × 2,87 in
    ("De Tomaso", "BMW_V8_286"): (89.0, 80.0),  # BMW M60B40 3 982 cm³ (pas de M62 4.0)
    ("De Tomaso", "BMW-M62-4.0-283ch"): (89.0, 80.0),
    ("Oldsmobile", "OLDS-400-6.6-355ch"): (101.6, 100.97),  # 400 « early » 1965-67, 4,00 × 3,975 in
    # Ford France Aquilon / Chevrolet 235 et 305 (décembre 2026)
    ("Ford", "AQUILON-V8-2.35-80ch"): (66.04, 85.72),  # Aquilon V8 2 351 cm³
    ("Ford", "AQUILON-V8-2.35-84ch"): (66.04, 85.72),
    ("Chevrolet", "CHV-I6-3.8-122ch"): (90.49, 100.01),  # Stovebolt 235, 3 9/16 × 3 15/16 in
    ("Chevrolet", "V8_5.0L_OHV"): (94.9, 88.4),  # Small-block 305, 3,736 × 3,48 in
    # Lot 100 n°1 : moteurs partagés / poids lourds / anciens (décembre 2026)
    ("Iran Khodro", "TU3JP4"): (75.0, 77.0),  # PSA TU3 1 360 cm³
    ("Iran Khodro", "TU5JP4"): (78.5, 82.0),  # PSA TU5 1 587 cm³
    ("Iran Khodro", "TU5JP4CNG"): (78.5, 82.0),
    ("Iran Khodro", "IKCO-EF7TC-1.7T-150ch"): (78.56, 85.0),  # IKCO EF7 1 648 cm³
    ("Iran Khodro", "EFP-TC"): (78.56, 85.0),
    ("Citroën Sport", "TU24"): (75.0, 73.0),  # PSA TU24 1 294 cm³
    ("Hummer", "LLV 5.3 V8"): (96.0, 92.0),  # Vortec 5300 (4800 + 9 mm de course)
    ("Hummer", "Vortec 6000"): (101.6, 92.0),  # Vortec 6000 6,0 L
    ("Hummer", "V8 6.2 Diesel"): (101.1, 96.5),  # GM 6.2 diesel, 3,98 × 3,80 in
    ("Hummer", "V8 6.5TD Diesel"): (103.1, 97.0),  # GM 6.5 TD, 4,06 × 3,82 in
    ("AM General", "DDA-6.2D-152ch"): (101.1, 96.5),  # GM 6.2 diesel
    ("AM General", "DURAMAX-LLY-6.6-304ch"): (103.1, 99.1),  # Duramax 6.6, 4,06 × 3,90 in
    ("AM General", "GM-L05-5.7-193ch"): (101.6, 88.4),  # Chevrolet 350, 4,00 × 3,48 in
    ("Holden", "LS V8"): (101.6, 92.0),  # GM LS 6,0 L
    ("Callaway", "CALLAWAY-L98-5.7TT-350ch"): (101.6, 88.4),  # Chevrolet 350 L98
    ("Callaway", "CALLAWAY-L98-5.7TT-409ch"): (101.6, 88.4),
    ("Callaway", "CALLAWAY-LS3-6.2SC-625ch"): (103.25, 92.0),  # GM LS3 6,2 L
    ("Hennessey", "HPE-LS7-7.0TT-1261ch"): (104.78, 101.6),  # GM LS7 7,0 L, 4,125 × 4,00 in
    ("Hennessey", "HPE-LS7-7.0TT-1471ch"): (104.78, 101.6),
    ("Cummins", "CUMMINS-ISX-15.0-456ch"): (137.0, 169.0),  # ISX15 14,9 L
    ("Cummins", "CUMMINS-ISX-15.0-507ch"): (137.0, 169.0),
    ("Detroit", "DETROIT-DD13-456ch"): (132.0, 156.0),  # DD13 12,8 L
    ("Detroit", "DETROIT-DD15-512ch"): (139.0, 163.0),  # DD15 14,8 L
    ("Detroit", "DETROIT-S60-12.7-436ch"): (130.0, 160.0),  # Series 60 12,7 L
    ("Detroit", "DETROIT-S60-14.0-477ch"): (133.0, 168.0),  # Series 60 14,0 L
    ("Detroit", "DETROIT-S60-14.0-522ch"): (133.0, 168.0),
    ("Detroit Diesel", "DETROIT-8V92-12.1-451ch"): (122.9, 127.0),  # 8V92, 4,84 × 5,00 in
    ("Iveco", "IVECO-CURSOR8-290ch"): (115.0, 125.0),  # Cursor 8, 7 790 cm³
    ("Iveco", "IVECO-CURSOR8-GNV-209ch"): (115.0, 125.0),
    ("Iveco", "IVECO-CURSOR8-GNV-272ch"): (115.0, 125.0),
    ("Jaguar_R", "AJ-V8 4.2R"): (86.0, 90.3),  # AJ-V8 4,2 L
    ("Jaguar_R", "AJ-V8 5.0R"): (92.5, 93.0),  # AJ133 5,0 L
    ("Jaguar_R", "SVR 5.0"): (92.5, 93.0),
    ("Kia GT", "G4FJ-GT"): (75.6, 89.0),  # Gamma 1.6 T-GDi
    ("Kia GT", "G4KH-GT"): (86.0, 86.0),  # Theta II 2.0 T-GDi
    ("Genesis", "I4 2.5 T-GDi"): (88.5, 101.5),  # Smartstream G2.5 T-GDi
    ("BMC", "BMC-C-2.9-109ch"): (83.36, 88.9),  # BMC C 2 912 cm³
    ("BMC", "BMC-C-2.9-122ch"): (83.36, 88.9),
    ("BMC", "MG-BMC-C-2.9-145ch"): (83.36, 88.9),
    ("BMC", "BMC-E-1.5-69ch"): (76.2, 81.3),  # BMC E 1 485 cm³
    ("Austin", "BMC-E-1.5-69ch"): (76.2, 81.3),  # BMC E 1 485 cm³
    ("Austin", "AUSTIN-A40-1.2-43ch"): (65.5, 89.0),  # A40 1 200 cm³
    ("British Leyland", "BL-O-2.0-101ch"): (84.46, 88.9),  # BL O-series 2,0 L
    ("Hindustan Motors", "BMC A Series 1.6"): (76.2, 88.9),  # BMC série B 1 622 cm³
    ("Lamborghini", "LAMBO-V8-2.5-220ch"): (86.0, 53.0),  # Urraco P250 2 463 cm³
    ("Lamborghini", "LAMBO-V8-3.0-265ch"): (86.0, 64.5),  # Urraco P300 2 996 cm³
    ("Lamborghini", "LAMBO-V8-3.5-255ch"): (86.0, 75.0),  # Jalpa 3 485 cm³
    ("DeSoto", "HEMI-5.6-299ch"): (96.01, 96.52),  # FireDome 341, 3,78 × 3,80 in
    ("DeSoto", "HEMI-5.6-325ch"): (96.01, 96.52),
    ("Dodge SRT", "8.4_L_V10_SRT10"): (103.0, 100.6),  # Viper V10 8 382 cm³
    ("Gurgel", "VW Air‑Cooled 1.3"): (77.0, 69.0),  # VW boxer 1 285 cm³
    ("Gurgel", "VW Air‑Cooled 1.6"): (85.5, 69.0),  # VW boxer 1 584 cm³
    ("Gurgel", "VW Air‑Cooled 1.6 High HP"): (85.5, 69.0),
    ("Peugeot", "PEU-203-42ch"): (75.0, 73.0),  # 203 1 290 cm³
    ("Peugeot", "PEU-203-45ch"): (75.0, 73.0),
    ("Peugeot", "PEU-201-1.1-23ch"): (63.0, 90.0),  # 201 1 122 cm³
    ("Peugeot", "PEU-201-1.3-28ch"): (68.0, 90.0),  # 201 1 307 cm³
    ("Citroën", "CIT-A-1.3-18ch"): (65.0, 100.0),  # Type A 1 327 cm³
    ("Citroën", "I4_1.3L"): (65.0, 100.0),
    ("Citroën", "CIT-B-1.45-20ch"): (68.0, 100.0),  # Type B 1 452 cm³
    ("Citroën", "CIT-B-1.45-22ch"): (68.0, 100.0),
    ("Fiat", "FIAT-1.1-55ch"): (80.0, 55.5),  # 128 SOHC 1 116 cm³
    ("Fiat", "F128-1.5-75ch"): (86.4, 63.9),  # 128 SOHC 1 498 cm³
    ("Lancia", "Lancia-Delta-1.6"): (84.0, 71.5),  # Fiat Twin Cam 1 585 cm³
    ("Buick", "BUICK-V6-3.3-162ch"): (93.98, 80.26),  # Buick 3300, 3,7 × 3,16 in
    ("Buick", "V6_3.6L"): (94.0, 85.6),  # GM High Feature LFX 3 564 cm³
    ("GMC", "LGX / 3.6 V6"): (95.0, 85.8),  # GM LGX 3 647 cm³
    ("General Motors", "GM-2.0T-264ch"): (86.0, 86.0),  # GM Ecotec LTG 2.0T
    ("Chevrolet", "CHV-GT4-6.2-455ch"): (103.25, 92.0),  # GM 6,2 L (LS3/LT1), 4,065 × 3,622 in
    ("Chevrolet", "CHV-GS-6.2-558ch"): (103.25, 92.0),
    ("Daewoo", "F8D_0.8"): (68.5, 72.0),  # Suzuki F8C/F8D 796 cm³
    ("Daewoo", "S-TEC_I_0.8"): (68.5, 72.0),
    ("Isuzu", "ISUZU-1.7TD-60ch"): (79.0, 86.0),  # Isuzu 4EE 1 686 cm³
    ("Isuzu", "ISUZU-1.7TD-68ch"): (79.0, 86.0),
    ("Isuzu", "ISUZU-1.7TD-82ch"): (79.0, 86.0),
    ("Chrysler", "FLATHEAD6-3.3-71ch"): (79.38, 111.13),  # Plymouth 201, 3,125 × 4,375 in
    ("Chrysler", "FLATHEAD6-3.6-96ch"): (82.55, 111.13),  # Flathead 218, 3,25 × 4,375 in
    ("Chrysler", "FLATHEAD6-3.8-98ch"): (82.55, 117.48),  # Flathead 230, 3,25 × 4,625 in
    ("Chrysler", "FLATHEAD6-3.8-119ch"): (82.55, 117.48),
    ("Lada", "VAZ-1.4-16V-89ch"): (76.5, 75.6),  # VAZ-11194 1 390 cm³
    ("Lada", "VAZ-1.8-16V-122ch"): (82.0, 84.0),  # VAZ-21179 1 774 cm³
    ("Lada", "Vesta-Sport-1.8"): (82.0, 84.0),
    ("Mercedes-Benz", "MB-OM460-12.8D-400ch"): (128.0, 166.0),  # OM460 12 816 cm³
    ("Mahindra", "XUV500-2.2-TDI"): (85.0, 96.0),  # mHawk 2 179 cm³
    ("Mahindra", "Scorpio-2.6-TDI"): (94.0, 94.0),  # NEF 2 609 cm³
    ("Tata", "TATA-483-2.0D-63ch"): (83.0, 90.0),  # Tata 483 1 948 cm³
    ("Tata", "TATA-483-2.0D-68ch"): (83.0, 90.0),
    ("Tata", "TATA-483-2.0TD-90ch"): (83.0, 90.0),
    ("Holden", "308 V8"): (101.6, 77.8),  # Holden 308
    ("Holden", "HOLDEN-RED-3.0-147ch"): (92.1, 76.2),  # Red 186, 3,625 × 3,00 in
    ("Holden", "HOLDEN-RED-3.0-162ch"): (92.1, 76.2),
    # Lot 100 n°2 : Ram / Subaru / Saturn / RS / PSA / ZMZ-UMZ / Simca-Talbot / diesels / poids lourds (décembre 2026)
    ("Ram", "Cummins-5.9-Diesel"): (102.0, 120.0),  # Cummins B 5.9
    ("Ram", "Magnum-318"): (99.3, 84.1),  # LA/Magnum 318, 3,91 × 3,31 in
    ("Ram", "Magnum-360"): (101.6, 90.9),  # LA/Magnum 360, 4,00 × 3,58 in
    ("Ram", "eTorque-5.7HEMI"): (99.5, 90.9),  # Hemi 5.7
    ("Ram", "eTorque-3.6V6"): (96.0, 83.0),  # Pentastar 3.6
    ("Subaru-STI", "EJ20-Turbo"): (92.0, 75.0),  # EJ20
    ("Subaru-STI", "EJ25-Turbo"): (99.5, 79.0),  # EJ25
    ("Subaru-STI", "FA20-STI"): (86.0, 86.0),  # FA20
    ("Subaru", "EF-1.2-67ch"): (78.0, 83.0),  # EF12 1 189 cm³
    ("Saturn", "SATURN-1.9-86ch"): (82.0, 90.0),  # Saturn 1.9, 1 901 cm³
    ("Saturn", "SATURN-1.9-101ch"): (82.0, 90.0),
    ("Saturn", "SATURN-1.9-DOHC-126ch"): (82.0, 90.0),
    ("Saturn", "LSJ-2.0SC-208ch"): (86.0, 86.0),  # GM Ecotec 2.0
    ("Renault RS", "Clio-RS-2.0"): (82.7, 93.0),  # Renault F4R 1 998 cm³
    ("Renault RS", "Megane-RS-2.0T"): (82.7, 93.0),
    ("Renault RS", "Megane-RS-2.0T-E-Tech"): (82.7, 93.0),
    ("Renault RS", "M5P-1.8T"): (79.7, 90.1),  # M5P 1.8 TCe
    ("Renault RS", "M5P-1.8T-Cup"): (79.7, 90.1),
    ("Renault RS", "M5P-1.8T-E-Tech"): (79.7, 90.1),
    ("PSA", "ES9-3.0-210ch"): (87.0, 82.6),  # PSA ES9 2 946 cm³
    ("PSA", "ES9-3.0BT-310ch"): (87.0, 82.6),
    ("PSA", "PSA-EW10-2.0-136ch"): (85.0, 88.0),  # PSA EW10 1 997 cm³
    ("Venturi", "Venturi-260"): (91.0, 73.0),  # PRV 2 849 cm³
    ("Porsche", "M64/50"): (97.0, 74.4),  # 911 Turbo 3.3 (M30.69 / M64/50)
    ("Porsche", "PORSCHE-911-3.2-953-230ch"): (95.0, 74.4),  # 911 Carrera 3.2
    ("GAZ", "GAZ24"): (92.0, 92.0),  # ZMZ-24D / 402
    ("GAZ", "GAZ2410"): (92.0, 92.0),
    ("GAZ", "ZMZ406"): (92.0, 86.0),  # ZMZ-406 2 286 cm³
    ("GAZ", "ZMZ4062"): (95.5, 86.0),  # ZMZ-405 2 464 cm³
    ("UAZ", "UAZ-452-2.4"): (92.0, 92.0),  # UMZ-414/451 2 445 cm³
    ("UAZ", "UAZ-469-2.5"): (92.0, 92.0),
    ("UAZ", "UAZ-Patriot-2.7"): (95.5, 94.0),  # ZMZ-409 2 693 cm³
    ("UMZ", "UMZ-2.4-70ch"): (92.0, 92.0),  # UMZ 2 445 cm³
    ("UMZ", "UMZ-2.4-75ch"): (92.0, 92.0),
    ("UMZ", "UMZ-2.9-104ch"): (100.0, 92.0),  # UMZ-421 2 890 cm³
    ("Rezvani", "REZVANI-L86-6.2SC-710ch"): (103.25, 92.0),  # GM 6.2 Gen V, 4,065 × 3,622 in
    ("Rezvani", "REZVANI-L86-6.2SC-811ch"): (103.25, 92.0),
    ("Rezvani", "REZVANI-LT2-6.2TT-1014ch"): (103.25, 92.0),
    ("Lotus", "LOTUS-C36GET-3.6-382ch"): (95.0, 85.0),  # Opel C36GET 3 615 cm³
    ("Talbot", "Talbot-1100"): (74.0, 65.0),  # Simca Poissy 1 118 cm³
    ("Talbot", "Talbot-1500"): (76.7, 78.0),  # Simca Poissy 1 442 cm³
    ("Talbot", "Talbot-Solara-1.6"): (80.6, 78.0),  # Simca Poissy 1 592 cm³
    ("Talbot", "Talbot-Samba-1.0"): (70.0, 62.0),  # PSA X 954 cm³
    ("Simca", "SIMCA-1.6-65ch"): (80.6, 78.0),  # Poissy 1 592 cm³
    ("Simca", "SIMCA-1.3-84ch"): (76.7, 70.0),  # Poissy 1 294 cm³
    ("Morgan", "Ford-3.0-V6"): (89.0, 79.5),  # Ford Duratec 30
    ("Morgan", "Ford-2.0-GDi"): (87.5, 83.1),  # Ford Duratec 2.0, 3,445 × 3,272 in
    ("Nissan Nismo", "SR20DET-Nismo"): (86.0, 86.0),  # SR20
    ("Suzuki", "D13A"): (69.6, 82.0),  # Fiat/GM 1.3 SDE 1 248 cm³
    ("Iveco", "SOFIM-2.8-128ch"): (94.4, 100.0),  # Sofim 8140.x3 2 800 cm³
    ("Iveco", "IVECO-2.8D-103ch"): (94.4, 100.0),
    ("Cadillac", "FIAT-1.9TID-150ch"): (82.0, 90.4),  # Fiat JTD 1.9 1 910 cm³
    ("Cadillac", "FIAT-1.9TID-180ch"): (82.0, 90.4),
    ("Fiat", "D-1.7-37ch"): (82.6, 79.2),  # Fiat 1.7 D 1 697 cm³
    ("Fiat", "D-1.7-55ch"): (82.6, 79.2),
    ("Fiat", "D-1.7-58ch"): (82.6, 79.2),
    ("Fiat", "D-1.7-60ch"): (82.6, 79.2),
    ("Fiat", "TD-1.7-70ch"): (82.6, 79.2),
    ("Fiat", "FIAT-1.7D-60ch"): (82.6, 79.2),
    ("Peugeot", "XD2S-2.3-80ch"): (94.0, 83.0),  # Indenor XD2S 2 304 cm³
    ("Dacia", "DACIA-1.3-54ch"): (73.0, 77.0),  # Renault 810 1 289 cm³
    ("Dacia", "DACIA-1.3-56ch"): (73.0, 77.0),
    ("Opel", "OPEL-1.6D-54ch"): (80.0, 79.5),  # GM 16D 1 598 cm³
    ("Opel", "OPEL-1.7D-57ch"): (82.5, 79.5),  # GM/Isuzu 17D 1 700 cm³
    ("Opel", "OPEL-1.7D-60ch"): (82.5, 79.5),
    ("Mack", "MACK-MP7-10.8-360ch"): (123.0, 152.0),  # Mack MP7 10,8 L
    ("Mack", "MACK-MP8-12.8-512ch"): (131.0, 158.0),  # Mack MP8 12,8 L
    ("SAIPA", "SAIPA-B3-1.3-63ch"): (71.0, 83.6),  # Mazda/Kia B3 1 323 cm³
    ("SAIPA", "SAIPA-132"): (71.0, 83.6),
    ("Rootes", "IMP-0.9-55ch"): (68.0, 60.37),  # Hillman Imp 875 cm³
    ("Volvo", "VOLVO-B21T-GA-300ch"): (92.0, 80.0),  # Volvo B21 2 127 cm³
    ("Innocenti", "1100cc Inline-4"): (64.58, 83.72),  # BMC A 1 098 cm³
    # Lorraine-Dietrich 1919-1935 (décembre 2026)
    ("Lorraine-Dietrich", "LD-L6-3.4-60ch"): (75.0, 130.0),  # 15 CV 3 446 cm³ (A1-6, B2-6, B3-6)
    ("Lorraine-Dietrich", "LD-L6-3.4-75ch"): (75.0, 130.0),
    ("Lorraine-Dietrich", "LD-L4-2.3-50ch"): (75.0, 130.0),  # A4 12 CV 2 297 cm³
    ("Lorraine-Dietrich", "LD-L6-6.1-75ch"): (90.0, 160.0),  # D2-6 30 CV 6 107 cm³
    ("Lorraine-Dietrich", "LD-L6-4.1-90ch"): (85.0, 120.0),  # 20 CV 4 086 cm³ (La Vie automobile 1932)
    # Bugatti d'avant-guerre complémentaires (décembre 2026, Bugatti Revue / Bugatti Trust / Wikipedia)
    ("Bugatti", "Bugatti-2.0-I8-75ch"): (60.0, 88.0),  # Types 30 et 38, 1 991 cm³
    ("Bugatti", "Bugatti-2.0-I8C-95ch"): (60.0, 88.0),  # Type 38A
    ("Bugatti", "Bugatti-1.5-L4-60ch"): (69.0, 100.0),  # Types 37 et 40, 1 496 cm³
    ("Bugatti", "Bugatti-1.5-L4C-90ch"): (69.0, 100.0),  # Type 37A
    ("Bugatti", "Bugatti-1.6-L4-70ch"): (72.0, 100.0),  # Type 40A, 1 627 cm³
    ("Bugatti", "Bugatti-2.3-I8C-120ch"): (60.0, 100.0),  # Type 43, 2 262 cm³
    ("Bugatti", "Bugatti-2.3-I8C-130ch"): (60.0, 100.0),  # Type 55
    ("Bugatti", "Bugatti-3.0-I8-100ch"): (69.0, 100.0),  # Type 44, 2 991 cm³
    ("Bugatti", "Bugatti-5.4-I8-140ch"): (81.0, 130.0),  # Type 46, 5 359 cm³
    ("Bugatti", "Bugatti-5.4-I8C-160ch"): (81.0, 130.0),  # Type 46S
    ("Bugatti", "Bugatti-3.3-I8-110ch"): (72.0, 100.0),  # Type 49, 3 257 cm³
    ("Bugatti", "Bugatti-5.0-I8C-225ch"): (86.0, 107.0),  # Type 50, 4 972 cm³
    # Delage / Delahaye d'avant-guerre complémentaires (décembre 2026)
    ("Delage", "DELAGE-L6-4.5-72ch"): (80.0, 150.0),  # CO, 4 524 cm³
    ("Delage", "DELAGE-L6-2.5-45ch"): (70.0, 109.0),  # DR-70, 2 516 cm³
    ("Delahaye", "DELAHAYE-L4-2.2-45ch"): (80.0, 107.0),  # Type 134, 2 150 cm³
    ("Delahaye", "DELAHAYE-L6-3.2-90ch"): (80.0, 107.0),  # Type 138, 3 227 cm³
    ("Delahaye", "DELAHAYE-L6-3.2-113ch"): (80.0, 107.0),  # 138 Coupe des Alpes
    # Voisin / Hispano-Suiza / Salmson / Amilcar complémentaires (décembre 2026)
    ("Voisin", "VOISIN-KNIGHT-L6-4.5-105ch"): (86.0, 130.0),  # C12, 4 530 cm³
    ("Hispano-Suiza", "HS-L6-3.7-85ch"): (85.0, 110.0),  # T49, 3 746 cm³
    ("Salmson", "SALMSON-2.3-S4E-70ch"): (84.0, 105.0),  # S4E, 2 312 cm³
    ("Amilcar", "AMILCAR-1.0-22ch"): (58.0, 95.0),  # C4, 1 004 cm³
    ("Amilcar", "AMILCAR-1.0-24ch"): (58.0, 95.0),  # CS
    # Marques anciennes ajoutées (décembre 2026)
    ("Isotta Fraschini", "ISOTTA-L8-7.4-120ch"): (95.0, 130.0),  # Tipo 8A, 7 372 cm³
    ("Isotta Fraschini", "ISOTTA-L8-7.4-150ch"): (95.0, 130.0),
    ("Austin", "AUSTIN-L4-3.6-45ch"): (95.0, 127.0),  # Twenty, 3 610 cm³
    ("Austin", "AUSTIN-L4-1.7-20ch"): (72.0, 102.0),  # Twelve, 1 661 cm³
    ("Austin", "AUSTIN-L4-1.9-27ch"): (72.0, 114.5),  # Twelve, 1 861 cm³
    ("Austin", "AUSTIN-L4-0.75-10ch"): (56.0, 76.0),  # Seven, 747 cm³
    ("Austin", "AUSTIN-L4-0.75-17ch"): (56.0, 76.0),
    ("Austin", "AUSTIN-L4-1.1-21ch"): (63.5, 89.0),  # Ten, 1 125 cm³
    ("Morris", "MORRIS-L4-1.8-28ch"): (75.0, 102.0),  # Oxford 14/28, 1 802 cm³
    ("Riley", "RILEY-L4-1.1-28ch"): (60.3, 95.2),  # Nine, 1 087 cm³
    ("Riley", "RILEY-L4-1.5-55ch"): (69.0, 100.0),  # RMA / RME, 1 496 cm³
    ("Riley", "RILEY-L4-2.4-90ch"): (80.5, 120.0),  # Big Four 2 443 cm³
    ("Riley", "RILEY-L4-2.4-100ch"): (80.5, 120.0),
    ("Riley", "RILEY-L4-2.4-110ch"): (80.5, 120.0),
    ("Lagonda", "LAGONDA-L4-2.0-60ch"): (72.0, 120.0),  # 14/60, 1 954 cm³
    ("Meadows", "MEADOWS-L6-4.5-115ch"): (88.5, 120.65),  # M45, 4 453 cm³
    ("Meadows", "MEADOWS-L6-4.5-120ch"): (88.5, 120.65),
    ("Lagonda", "LAGONDA-V12-4.5-180ch"): (75.0, 84.5),  # V12, 4 480 cm³
    # Hotchkiss 620 (décembre 2026)
    ("Hotchkiss", "HOTCHKISS-L6-3.0-100ch"): (80.0, 100.0),  # 620, 3 016 cm³
    ("Alvis", "ALVIS-L4-1.5-50ch"): (68.0, 103.0),  # 12/50, 1 496 cm³
    ("Alvis", "ALVIS-L6-2.5-87ch"): (73.0, 100.0),  # Speed 20 SA/SB, 2 511 cm³
    ("Alvis", "ALVIS-L6-3.6-106ch"): (83.0, 110.0),  # 3½ Litre / Speed 25, 3 571 cm³
    ("Alvis", "ALVIS-L6-4.4-137ch"): (92.0, 110.0),  # 4.3 Litre, 4 387 cm³
    ("Meadows", "MEADOWS-L6-4.5-110ch"): (88.5, 120.65),  # Invicta S-Type
    ("Humber", "HUMBER-L6-4.1-100ch"): (85.0, 120.0),  # Super Snipe, 4 086 cm³
    ("Hudson", "HUDSON-L8-4.2-124ch"): (76.2, 114.3),  # Railton Eight 1937-1939
    ("Fiat", "FIAT-501-L4-1.5-23ch"): (65.0, 110.0),  # 501, 1 460 cm³
    ("Fiat", "FIAT-501-L4-1.5-27ch"): (65.0, 110.0),  # 501 S
    ("Fiat", "FIAT-501-L4-1.5-30ch"): (65.0, 110.0),  # 501 SS
    ("Fiat", "FIAT-108-L4-1.0-20ch"): (65.0, 75.0),  # 508 Balilla, 995 cm³
    ("Fiat", "FIAT-108C-L4-1.1-32ch"): (68.0, 75.0),  # 508 C, 1 089 cm³
    ("Lancia", "LANCIA-DILAMBDA-V8-4.0-100ch"): (79.37, 100.0),  # Dilambda, 3 958 cm³
    # Lot 7 (décembre 2026) – alésages × courses manquants, sourcés
    ("Renault", "RENAULT-F3R-2.0-145ch"): (82.7, 93.0),           # F3R 2.0, 1 998 cm³ (manuel Renault Mégane I)
    ("Renault", "FR-F3R-2.0-160ch"): (82.7, 93.0),                # F3R (Formula Renault 2.0)
    ("Renault", "RENAULT-F7R-2.0-KIT-260ch"): (82.7, 93.0),       # F7R 2.0 16V (Clio Williams / kit car)
    ("Renault", "RENAULT-F7R-2.0-KIT-300ch"): (82.7, 93.0),
    ("Renault", "R-RENAULT-F7R-2.0-KIT-260ch"): (82.7, 93.0),
    ("Nissan", "KR15DDT-163ch"): (84.0, 90.1),                    # VC-Turbo 3 cyl. : course variable 88,9 – 90,1 (maxi retenu)
    ("Nissan", "KR20DDET-272ch"): (84.0, 90.1),                   # VC-Turbo 2.0 : course variable 88,9 – 90,1 (maxi retenu)
    ("Infiniti", "VC-Turbo KR20DDET"): (84.0, 90.1),
    ("Volvo", "B5252S-144ch"): (83.0, 90.0),                      # 5 cyl. 2.5 10V, 2 435 cm³
    ("Volvo", "B5252S-170ch"): (83.0, 90.0),
    ("Opel", "D15DT-1.5D-105ch"): (84.0, 90.0),                   # 1.5 Diesel 3 cyl. (PSA DV5 / F15DVC), 1 496 cm³
    ("Opel", "D15DT-1.5D-122ch"): (84.0, 90.0),
    ("Alfa Romeo", "MPI-1.8-140ch"): (82.0, 82.7),                # 1.8 Twin Spark 16V, 1 747 cm³
    ("Citroën", "I3_1.2L_Turbo"): (75.0, 90.5),                   # PureTech EB2DT 1.2, 1 199 cm³
    ("Honda", "K23-T-243ch"): (86.0, 99.0),                       # K23A1 2.3 turbo, 2 300 cm³
    ("Chrysler", "I6_3.7L_OHV"): (86.4, 104.8),                   # Slant-6 225, 3 687 cm³
    ("Ford", "FF-DURATEC-1.6-155ch"): (79.0, 81.4),               # Duratec-16V (Sigma) 1.6, 1 596 cm³ (manuel Ford)
    ("Ford", "R-FORD-SIGMA-1.6-R2-180ch"): (79.0, 81.4),
    ("Hyundai", "SIRIUS-1.6-114ch"): (82.3, 75.0),                # Sirius 4G61 1.6, 1 596 cm³
    # Lot 8 (décembre 2026) – alésages × courses manquants, sourcés
    ("Renault", "RENAULT-16-1.5-79ch"): (76.0, 81.0),             # Cléon-Alu A1K, 1 470 cm³
    ("Renault", "R-RENAULT-C1J-1.4T-180ch"): (76.0, 77.0),        # Cléon-Fonte C1J, 1 397 cm³
    ("Renault", "R-RENAULT-C6J-1.4-130ch"): (76.0, 77.0),         # Cléon-Fonte C6J (culasse hémisphérique)
    ("Opel", "B15XFT-1.5T-140ch"): (74.0, 86.6),                  # 1.5 Turbo 4 cyl. (Insignia B), 1 490 cm³
    ("Opel", "B15XFT-1.5T-165ch"): (74.0, 86.6),
    ("Opel", "Y26SE-2.6V6-195ch"): (83.2, 79.6),                  # GM 54° V6 2.6, 2 597 cm³
    ("Mazda", "MZR-1.4-80ch"): (74.0, 78.4),                      # MZR ZJ-VE, 1 348 cm³ (vendu « 1.4 »)
    ("Mazda", "MZR-1.4-84ch"): (74.0, 78.4),
    ("Nissan", "BR10-71ch"): (71.0, 84.0),                        # BR10DE 3 cyl. (Micra K14), 998 cm³
    ("Nissan", "VR35DDTT-456ch"): (86.0, 100.2),                  # VR35DDTT V6 (Patrol Y63 / QX80), 3 492 cm³
    ("Nissan", "ePower-1.5-190ch"): (84.0, 90.1),                 # KR15DDT VC-Turbo (Qashqai e-Power) : course 88,9 – 90,1 (maxi retenu)
    ("Nissan", "ePower-1.5-204ch"): (84.0, 90.1),                 # KR15DDT (X-Trail e-Power)
    ("Honda", "LFAE"): (81.0, 96.7),                              # LFA 2.0 i-MMD (Accord Hybrid), 1 993 cm³
    ("Honda", "ISUZU-1.7TD-100ch"): (79.0, 86.0),                 # Isuzu 4EE1 1.7 CTDi (Civic VII), 1 686 cm³
    ("Ford", "D-1.8-60ch"): (82.5, 82.0),                         # Endura-DE 1.8 D, 1 753 cm³ (manuel Ford)
    # Lot 9 (décembre 2026) – alésages × courses manquants, sourcés
    ("SsangYong", "D22DTR-2.2-178ch"): (86.2, 92.4),              # D22DTR 2.2 XDi, 2 157 cm³
    ("SsangYong", "D22DTR-2.2-181ch"): (86.2, 92.4),
    ("SsangYong", "D22DTR-2.2-202ch"): (86.2, 92.4),
    ("SsangYong", "Korando-2.2D"): (86.2, 92.4),                  # D22DTF 2.2 e-XDi (Korando C), 2 157 cm³
    ("SsangYong", "G15GDI-1.5T-163ch"): (76.0, 82.5),             # G15DTF (mStallion 1.5 T-GDI), 1 497 cm³
    ("Tata", "REVOTORQ-1.05D-70ch"): (75.0, 79.0),                # Revotorq 1.05 3 cyl., 1 047 cm³ (fiche Tata Tigor)
    ("Daewoo", "S-TEC_1.0"): (68.5, 67.5),                        # S-TEC B10S 4 cyl. (Matiz 1.0), 995 cm³
    ("Isuzu", "G161W-90ch"): (82.0, 75.7),                        # G161W DOHC 1.6 (Bellett GT-R / 117 coupé), 1 599 cm³
    ("Isuzu", "G161W-95ch"): (82.0, 75.7),
    ("Isuzu", "G161W-120ch"): (82.0, 75.7),
    # Lot 10 (décembre 2026) – tranche 1/100 de la liste alphabétique des moteurs sans cotes (9ff → Aston Martin)
    ("Abarth", "R-LANCIA-ECV-1.8TT-600ch"): (88.5, 71.5),         # Triflux 1 759 cm³ (même cotes que Delta S4)
    ("Abarth", "ABARTH-BIALBERO-1.0-91ch"): (65.0, 74.0),         # Abarth 1000 Bialbero, 982 cm³
    ("Abarth", "ABARTH-BIALBERO-1.0-104ch"): (65.0, 74.0),
    ("Acura", "NSX_Hybrid"): (91.0, 89.5),                        # JNC1 V6 biturbo, 3 493 cm³ (Honda R&D Technical Review)
    ("Acura", "Sport_Hybrid_SH-AWD"): (89.0, 93.0),               # JNB1 V6 (RLX Sport Hybrid), 3 471 cm³ (Honda R&D Technical Review)
    ("Alfa Romeo", "ALFA-890T-1.5T-650ch"): (74.0, 43.5),         # 890T V8 turbo F1, 1 497 cm³
    ("Alfa Romeo", "AR-F1-V8-1.5T-640ch"): (74.0, 43.5),
    ("Alfa Romeo", "F1-ALFA-V8-1.5T-670ch"): (74.0, 43.5),
    ("Alfa Romeo", "AR-BOXER-1.6-103ch"): (84.0, 72.0),           # Boxer 1.6 (145 / 146), 1 596 cm³
    ("Alfa Romeo", "AR-155-V6-2.5-420ch"): (93.0, 61.3),          # V6 2.5 DTM / ITC (155 V6 TI)
    ("Alfa Romeo", "AR-155-V6-2.5-490ch"): (93.0, 61.3),
    ("Alfa Romeo", "F1-ALFA-B12-3.0-520ch"): (77.0, 53.6),        # 115-12 flat-12, 2 995 cm³
    ("Alfa Romeo", "AR-F1-V12-3.0-525ch"): (78.5, 51.5),          # 1260 V12, 2 991 cm³
    ("Alfa Romeo", "F1-ALFA-V12-3.0-525ch"): (78.5, 51.5),
    ("Alfa Romeo", "F1-ALFA-L8-1.5C-350ch"): (58.0, 70.0),        # 158 / 159 « Alfetta » L8 compresseur, 1 479 cm³
    ("Alfa Romeo", "F1-ALFA-L8-1.5C-425ch"): (58.0, 70.0),
    ("Alfa Romeo", "VM-1.8TD-73ch"): (92.0, 89.2),                # VM HR 392 3 cyl. (33 TD), 1 779 cm³
    ("Alfa Romeo", "VM-1.8TD-84ch"): (92.0, 89.2),
    ("Alfa Romeo", "VM-2.0TD-82ch"): (88.0, 82.0),                # VM HR 488 (Alfetta / 75 TD), 1 995 cm³
    ("Alfa Romeo", "VM-2.0TD-95ch"): (88.0, 82.0),
    ("Alpina", "ALPINA-M70-5.0-350ch"): (84.0, 75.0),             # B12 5.0 (M70), 4 988 cm³
    ("Alpina", "ALPINA-M73-5.7-387ch"): (86.0, 81.0),             # B12 5.7, 5 646 cm³
    ("Alpina", "ALPINA-M73-5.7-430ch"): (86.0, 81.0),
    ("Alpine", "A110_E-TECH"): (79.7, 90.1),                      # M5P 1.8 TCe, 1 798 cm³
    ("AM General", "LDT-465-7.8-136ch"): (115.8, 124.0),          # Continental LDT-465 multicarburant, 478 ci (4,56 × 4,88 in)
    ("Apollo", "AUDI-V8-4.2BT-650ch"): (84.5, 92.8),              # Audi V8 4.2 biturbo (Gumpert Apollo), 4 163 cm³
    ("Apollo", "AUDI-V8-4.2BT-700ch"): (84.5, 92.8),
    ("Apollo", "AUDI-V8-4.2BT-800ch"): (84.5, 92.8),
    ("Apollo", "F140-6.3-780ch"): (94.0, 75.2),                   # Ferrari F140 V12 6.3, 6 262 cm³
    ("Apollo", "F140-6.3-800ch"): (94.0, 75.2),
    ("Aston Martin", "AM-L6-3.0-COURSE-255ch"): (83.0, 90.0),     # RB6 3.0 (DBR1), 2 922 cm³
    # Lot 11 (décembre 2026) – tranche 2/100 (Aston Martin → Borgward)
    ("Auto Union", "AU-V16-4.4C-295ch"): (68.0, 75.0),            # Type A V16 compresseur, 4 358 cm³
    ("Auto Union", "AU-V16-5.0C-375ch"): (72.5, 75.0),            # Type B, 4 951 cm³
    ("Auto Union", "AU-V16-6.0C-520ch"): (75.0, 85.0),            # Type C, 6 005 cm³
    ("Auto Union", "AU-V12-3.0C-420ch"): (65.0, 75.0),            # Type D V12 compresseur, 2 986 cm³
    ("Auto Union", "AU-V12-3.0C-485ch"): (65.0, 75.0),
    ("Austin", "DIXI-0.75-15ch"): (56.0, 76.0),                   # Austin Seven / Dixi 3/15, 747 cm³
    ("Austin", "DIXI-0.75-17ch"): (56.0, 76.0),
    ("Austin", "DIXI-0.75-21ch"): (56.0, 76.0),
    ("BMW", "BMW-0.75-15ch"): (56.0, 76.0),                       # Dixi 3/15 DA-1 (Austin Seven sous licence)
    ("BMW", "F1-BMW-M12-1.5T-850ch"): (89.2, 60.0),               # M12/13 turbo F1, 1 500 cm³
    ("BMW", "F1-BMW-M12-1.5T-900ch"): (89.2, 60.0),
    ("BMW", "BMW-S63-4.4-GT3-585ch"): (89.0, 88.3),               # S63 4.4 V8 biturbo (M6 GT3), 4 395 cm³
    ("BMW", "BMW-S63-4.4-DAKAR-550ch"): (89.0, 88.3),
    ("Bentley", "Bentley-3.0-70ch"): (80.0, 149.0),               # 3 Litre 1921, 2 996 cm³
    # Lot 12 (décembre 2026) – tranche 3/100 (Borgward → Chalmers)
    ("Brabham", "ALFA-115-12-3.0-520ch"): (77.0, 53.6),           # Alfa Romeo 115-12 flat-12, 2 995 cm³
    ("Brabham", "BMW-M12-1.5T-570ch"): (89.2, 60.0),              # BMW M12/13 turbo, 1 500 cm³
    ("Brabham", "BMW-M12-1.5T-640ch"): (89.2, 60.0),
    ("Brabham", "BMW-M12-1.5T-850ch"): (89.2, 60.0),
    ("Brabham", "CLIMAX-FPF-2.5-240ch"): (94.0, 89.9),            # Coventry Climax FPF 2.5, 2 496 cm³
    ("Brabham", "REPCO-740-3.0-330ch"): (88.9, 60.3),             # Repco 620/740 V8 3.0, 2 996 cm³
    ("Bristol", "F1-BRISTOL-L6-2.0-150ch"): (66.0, 96.0),         # Bristol 2 litres 6 cyl., 1 971 cm³
    ("BRM", "F1-BRM-V16-1.5C-450ch"): (49.53, 48.26),             # P15 V16 compresseur, 1 488 cm³
    ("BRM", "F1-BRM-H16-3.0-400ch"): (69.85, 48.9),               # P75 H16, 2 996 cm³
    ("BRM", "F1-BRM-V8-1.5-190ch"): (68.5, 50.8),                 # P56 V8 1.5
    ("BRM", "F1-BRM-V8-1.5-210ch"): (68.5, 50.8),
    ("Caterham", "SUZUKI-K6A-T-80ch"): (68.0, 60.4),              # Suzuki K6A turbo 3 cyl., 658 cm³
    ("Caterham", "SUZUKI-K6A-T-85ch"): (68.0, 60.4),
    ("Caterham", "VX-2.0-HPC-175ch"): (86.0, 86.0),               # Vauxhall C20XE 2.0 16V, 1 998 cm³
    ("Caterpillar", "CAT-C15-15.2-507ch"): (137.2, 171.5),        # Cat C15, 15,2 L (fiche Cat)
    ("Caterpillar", "CAT-C7-7.2-375ch"): (110.0, 127.0),          # Cat C7, 7,2 L (fiche Cat)
    # Lot 13 (décembre 2026) – tranche 4/100 (Chandler → Cosworth)
    ("Chevrolet", "B10D-1.0-68ch"): (68.5, 67.5),                 # B10D1 S-TEC II (Spark), 996 cm³
    ("Chevrolet", "B10D-1.0-75ch"): (68.5, 67.5),
    ("Citroën", "CIT-SM-2.7-RALLYE-220ch"): (87.0, 75.0),         # Maserati C114 V6 (SM), 2 670 cm³
    ("Cosworth", "F1-CA-2.4-740ch"): (98.0, 39.75),               # CA2006 V8 F1, 2 399 cm³
    ("Cosworth", "F1-CA-2.4-750ch"): (98.0, 39.75),
    # Lot 14 (décembre 2026) – tranche 5/100 (Cosworth → Delage)
    ("Cummins", "CUMMINS-ISC-8.3-304ch"): (114.0, 135.0),         # C Series / ISC 8.3 L
    ("Cummins", "CUMMINS-ISL-8.9-335ch"): (114.0, 144.5),         # ISL 8.9 (base C8.3, course allongée)
    ("Cummins", "CUMMINS-ISL-8.9-355ch"): (114.0, 144.5),
    ("Cummins", "CUMMINS-ISM-10.8-355ch"): (125.0, 147.0),        # M11 / ISM 10.8 L
    ("Cummins", "CUMMINS-ISF-2.8-120ch"): (94.0, 100.0),          # F2.8 (ISF / QSF 2.8)
    ("Cummins", "CUMMINS-QSK19-19.0-963ch"): (159.0, 159.0),      # QSK19 (fiche Cummins)
    ("DAF", "PACCAR-MX-12.9-410ch"): (130.0, 162.0),              # PACCAR MX-13 (fiche DAF)
    ("DAF", "PACCAR-MX-10.8-400ch"): (123.0, 152.0),              # PACCAR MX-11 (fiche DAF)
    ("Dallara", "FORD-ECOBOOST-2.3-400ch"): (87.55, 94.0),        # Ford EcoBoost 2.3, 2 261 cm³
    ("Dallara", "FORD-ECOBOOST-2.3-500ch"): (87.55, 94.0),
    ("De Tomaso", "FORD-KENT-1.5-104ch"): (80.96, 72.75),         # Ford 116E 1.5 (Vallelunga), 1 498 cm³
    ("De Tomaso", "Ford_4.8_V8_305"): (101.6, 72.9),              # Ford 289 V8 (Mangusta), 4 728 cm³
    # Lot 15 (décembre 2026) – tranche 6/100 (Delage → Ferrari)
    ("Dixi", "DIXI-0.75-15ch"): (56.0, 76.0),                     # Dixi 3/15 (Austin Seven sous licence), 747 cm³
    ("Dodge SRT", "Hellephant_7.0_HEMI"): (104.8, 101.6),         # 426 HEMI Gen III (4,125 × 4,0 in), 6 980 cm³
    ("Dodge SRT", "Hellephant_A170_HEMI"): (104.8, 101.6),        # A170 : même bloc 426 que le Hellephant A30
    ("Ferrari", "F1-B12-3.0-460ch"): (78.5, 51.5),                # 312 B 1970 flat-12, 2 991 cm³ (fiche Ferrari)
    ("Ferrari", "F1-B12-3.0-515ch"): (80.0, 49.6),                # 312 B2 / B3 / T flat-12, 2 992 cm³ (fiche Ferrari)
    ("Ferrari", "F1-FERRARI-B12-1.5-220ch"): (56.0, 50.4),        # Tipo 207 flat-12 (1512 F1), 1 490 cm³
    ("Ferrari", "F1-V12-3.0-410ch"): (77.0, 53.5),                # 312 F1-68 V12, 2 989 cm³
    # Lot 16 (décembre 2026) – tranche 7/100 (Ferrari → Germain)
    ("Ferrari", "F1-V6-1.5-190ch"): (73.0, 58.8),                 # 156 F1 1961, 1 477 cm³ (fiche Ferrari)
    ("Ferrari", "F1-V6-1.5T-600ch"): (81.0, 48.4),                # 126 CK turbo, 1 496 cm³ (fiche Ferrari)
    ("Ferrari", "F1-V6-1.5T-900ch"): (81.0, 48.4),                # V6 turbo 1981-1988, cotes uniques
    ("Ferrari", "F1-V6-2.4-280ch"): (85.0, 71.0),                 # 246 F1 Dino V6, 2 417 cm³
    ("Ferrari", "F1-V8-1.5-210ch"): (67.0, 52.8),                 # 158 F1 Tipo 205/B, 1 489 cm³
    ("Ferrari", "F1-V8-2.5-265ch"): (73.6, 73.1),                 # Lancia-Ferrari D50 V8, 2 488 cm³
    ("Ferrari", "F2-L4-2.0-185ch"): (90.0, 78.0),                 # 500 F2 Lampredi, 1 985 cm³ (fiche Ferrari)
    ("Ferrari", "LAMPREDI-3.0-200ch"): (68.0, 68.0),              # Lampredi V12 250, 2 963 cm³
    ("FPT", "F1C-3.0-157ch"): (96.0, 104.0),                      # FPT F1C, 3 011 cm³ (LECTURA specs)
    ("GAZ", "GAZ-M20-2.1-52ch"): (82.0, 100.0),                   # Pobeda M-20, 2 112 cm³
    ("General Motors", "OLDS-V8-7.5-253ch"): (104.8, 108.0),      # Oldsmobile Rocket 455 (4,126 × 4,25 in)
    # Lot 17 (décembre 2026) – tranche 8/100 (Germain → Hispano-Suiza)
    ("Glas", "GLAS-1.7-80ch"): (78.0, 88.0),                      # Glas 1700, 1 682 cm³ (fiche Glas 1700/TS)
    ("Glas", "GLAS-1.7-100ch"): (78.0, 88.0),                     # Glas 1700 TS / GT, 1 682 cm³
    ("Hart", "F1-HART-415T-1.5T-600ch"): (88.0, 61.55),           # Hart 415T, 1 496 cm³
    ("Hart", "F1-HART-415T-1.5T-750ch"): (88.0, 61.55),           # Hart 415T (1985), 1 496 cm³
    ("Hart", "F1-HART-V10-3.5-720ch"): (88.0, 57.52),             # Hart 1035 V10, 3 498 cm³
    # Lot 18 (décembre 2026) – tranche 9/100 (Hispano-Suiza → Ilmor)
    ("Honda Type R", "C32B Type R"): (93.0, 78.0),                # Honda C32B (NSX 3.2), 3 179 cm³
    ("Honda", "HONDA-F1-V8-3.0-AIR-430ch"): (88.0, 61.4),         # Honda RA302 V8 refroidi par air, 2 987 cm³
    ("Hummer", "LL8 3.5 I5"): (93.0, 102.0),                      # GM Atlas L52 (Vortec 3500), 3 460 cm³
    # Lot 19 (décembre 2026) – tranche 10/100 (Ilmor → Lancia)
    ("International", "NAV-DT466-7.6-213ch"): (116.6, 118.9),     # Navistar DT466 (NGD, 4,59 × 4,68 in)
    ("International", "NAV-DT466-7.6-254ch"): (116.6, 118.9),
    ("International", "NAV-DT466-7.6-304ch"): (116.6, 118.9),
    ("International", "NAV-POWERSTROKE-7.3-238ch"): (104.4, 106.2),  # Navistar T444E (7.3 Power Stroke)
    ("International", "NAV-POWERSTROKE-7.3-254ch"): (104.4, 106.2),
    ("International", "NAV-VT365-6.0-304ch"): (95.0, 105.0),      # Navistar VT365 (6.0 Power Stroke), 5 954 cm³
    ("International", "NAV-VT365-6.0-330ch"): (95.0, 105.0),
    ("Iveco", "IVECO-F1C-3.0D-146ch"): (96.0, 104.0),             # FPT F1C, 3 011 cm³ (LECTURA specs)
    ("KamAZ", "KAMAZ-740-10.9D-210ch"): (120.0, 120.0),           # KamAZ-740.10 V8, 10 850 cm³
    ("Kubota", "KUBOTA-Z482-7ch"): (67.0, 68.0),                  # Kubota Z482, 479 cm³ (fiche Kubota)
    # Lot 20 (décembre 2026) – tranche 11/100 (Lancia → Matra)
    ("Land Rover", "Series-I-2.0"): (77.8, 105.0),                # Series I 2.0 essence, 1 997 cm³
    ("Lexus", "LEXUS-1LR-4.8-COURSE-560ch"): (88.0, 79.0),        # base 1LR-GUE (LFA), 4 805 cm³
    ("Maserati", "F1-MASERATI-V12-3.0-360ch"): (70.4, 64.0),      # Tipo 9 V12 (Cooper T81), 2 989 cm³
    ("Matra", "F1-MATRA-V12-3.0-390ch"): (79.7, 50.0),            # Matra Sports V12, cotes communes à la famille
    ("Matra", "MATRA-V12-3.0-420ch"): (79.7, 50.0),
    ("Matra", "MATRA-V12-3.0-450ch"): (79.7, 50.0),
    ("Matra", "MATRA-V12-3.0-520ch"): (79.7, 50.0),
    # Lot 21 (décembre 2026) – tranche 12/100 (Maxwell → Morris)
    ("Mercedes-AMG", "M119-6.0-AMG-381ch"): (100.0, 94.8),        # M119 E60, 5 956 cm³
    # Lot 22 (décembre 2026) – tranche 13/100 (Mors → Paige)
    ("Moskvitch", "M400-1.1"): (67.5, 75.0),                      # Moskvitch 400, 1 074 cm³
    ("Moskvitch", "MZMA-1.1-23ch"): (67.5, 75.0),
    ("Moskvitch", "MZMA-1.2-35ch"): (72.0, 75.0),                 # MZMA 1 220 cm³ (Moskvitch 402)
    ("Nissan Nismo", "VQ35HR-Nismo"): (95.5, 81.4),               # Nissan VQ35HR, 3 498 cm³
    ("Nissan Nismo", "VR38DETT-Nismo"): (95.5, 88.4),             # Nissan VR38DETT, 3 799 cm³
    ("Packard", "PACKARD-V12-7.3-162ch"): (87.3, 101.6),          # Packard Twelve 445,5 ci (3,4375 × 4,0 in)
    ("Packard", "PACKARD-V12-7.3-177ch"): (87.3, 101.6),
    # Lot 23 (décembre 2026) – tranche 14/100 (Panhard → PSA)
    ("Peugeot", "PEUGEOT-XU10-2.0-ST-300ch"): (86.0, 86.0),       # PSA XU10, 1 998 cm³
    ("Peugeot Sport", "XU8T-1.8T-200ch"): (83.0, 82.0),           # PSA XU8T (205 T16), 1 775 cm³
    ("Peugeot Sport", "XU8T-1.8T-350ch"): (83.0, 82.0),
    ("Peugeot Sport", "XU8T-1.8T-450ch"): (83.0, 82.0),
    # Lot 24 (décembre 2026) – tranche 15/100 (PSA → Sachsenring)
    ("PSA", "R-PSA-TU5-1.6-S1600-215ch"): (78.5, 82.0),           # PSA TU5, 1 587 cm³
    ("PSA", "R-PSA-XU9-1.9-GA-175ch"): (83.0, 88.0),              # PSA XU9, 1 905 cm³
    ("Radical", "RPE-Radical-Toyota-2ZZ"): (82.0, 85.0),          # Toyota 2ZZ-GE, 1 796 cm³
    ("Renault RS", "F4R-2.0T"): (82.7, 93.0),                     # Renault F4R, 1 998 cm³
    ("Renault RS", "F4R-2.0T-Cup"): (82.7, 93.0),
    # Lot 25 (décembre 2026) – tranche 16/100 (Sachsenring → Stoewer)
    ("Skoda", "1.4TSI"): (74.5, 80.0),                            # VW EA211 1.4 TSI 150 ch, 1 395 cm³
    ("SsangYong", "D16DTF-1.6-115ch"): (76.0, 88.0),              # SsangYong D16DTF (e-XDi160), 1 597 cm³
    ("SsangYong", "D16DTF-1.6-136ch"): (76.0, 88.0),
    # Lot 26 (décembre 2026) – tranche 17/100 (Stoewer → Toyota)
    ("Talbot-Lago", "F1-TALBOT-L6-4.5-240ch"): (93.0, 110.0),     # Talbot-Lago T26 / T26C, 4 482 cm³
    ("Talbot-Lago", "F1-TALBOT-L6-4.5-280ch"): (93.0, 110.0),
    ("Talbot-Lago", "LAGO-L6-4.5-170ch"): (93.0, 110.0),          # T26 Record
    ("Talbot-Lago", "LAGO-L6-4.5-190ch"): (93.0, 110.0),          # T26 Grand Sport
    ("Toyota", "R-TOYOTA-4TGTE-2.1T-370ch"): (89.0, 84.0),        # 4T-GTE course (Celica Gr.B), 2 090 cm³
    ("Toyota", "TOY-3SGTE-2.0T-RALLYE-300ch"): (86.0, 86.0),      # Toyota 3S-GTE, 1 998 cm³
    ("Toyota", "TOY-V35A-3.5TT-DKR-385ch"): (85.5, 100.0),        # Toyota V35A-FTS, 3 444 cm³
    ("Toyota", "TOY-V35A-3.5TT-DKR-400ch"): (85.5, 100.0),
    # Lot 27 (décembre 2026) – tranche 18/18 (Triumph → Zündapp)
    ("Vanwall", "F1-VANWALL-L4-2.5-290ch"): (96.0, 86.0),         # Vanwall 254, 2 490 cm³
    ("Yamaha", "YAMAHA-SHO-3.0-223ch"): (89.0, 80.0),             # Ford/Yamaha SHO V6, 2 986 cm³
    ("Yamaha", "YAMAHA-V8-3.4-239ch"): (82.4, 79.5),              # Ford/Yamaha SHO V8, 3 392 cm³
    ("ZIL", "ZIL-4104-V8"): (108.0, 95.0),                        # ZIL 7,0 l (ZIL-4104), 6 960 cm³
    ("ZIL", "ZIL-41047-V8"): (108.0, 95.0),
    ("ZIL", "ZIL-V8-7.0-300ch"): (108.0, 95.0),
    ("ZMZ", "ZMZ-514-2.2D-114ch"): (87.0, 94.0),                  # ZMZ-514, 2 235 cm³
    # Lot 28 (décembre 2026) – 2e passe, moteurs de série
    ("Ford", "6.8_Godzilla_V8"): (107.2, 93.5),                   # Ford 6.8 « Mini-Zilla » (4,22 × 3,68 in)
    ("Ford", "FORD-MINIZILLA-6.8-411ch"): (107.2, 93.5),
    ("Hummer", "Vortec 8000"): (107.95, 111.0),                   # GM Vortec 8100 L18 (4,25 × 4,37 in)
    ("Hyundai_N", "G4LK 2.0 T-GDI"): (86.0, 86.0),                # Theta II 2.0 T-GDi (G4KH), fiche Hyundai i30 N
    ("Hyundai_N", "G4LK 2.0 T-GDI Performance Pack"): (86.0, 86.0),
    ("Hyundai_N", "G4LK 2.0 T-GDI-280ch"): (86.0, 86.0),
    ("MazdaSpeed", "MazdaSpeed3-2.3-Turbo"): (87.5, 94.0),        # Mazda L3-VDT (MZR 2.3 DISI Turbo)
    ("MazdaSpeed", "MazdaSpeed6-2.3-Turbo"): (87.5, 94.0),
    # Lot 29 (décembre 2026) – 2e passe (Maybach)
    ("Maybach", "Maybach-57-5.5-V12-TT"): (82.0, 87.0),           # Mercedes M285, 5 513 cm³
    ("Maybach", "Maybach-62-6.0-V12-TT"): (82.6, 93.0),           # M285 AMG 6.0 (62 S), 5 980 cm³
    ("Maybach", "S680-Maybach-6.0-V12-TT"): (82.6, 93.0),         # Mercedes M279, 5 980 cm³
    # Lot 30 (décembre 2026) – 2e passe : Jaguar Land Rover AJ133
    ("Range Rover", "RangeRover-5.0-V8-Supercharged"): (92.5, 93.0),  # AJ133 5.0 V8 compresseur
    ("Range Rover", "RangeRover-SVR"): (92.5, 93.0),
    # Lot 31 (décembre 2026) – 2e passe : Cummins NH/NT 855 (fiches Cummins 140 × 152 mm)
    ("Cummins", "CUMMINS-NH-14-223ch"): (140.0, 152.0),
    ("Cummins", "CUMMINS-NH-14.0-266ch"): (140.0, 152.0),
    ("Cummins", "CUMMINS-NTC-14.0-355ch"): (140.0, 152.0),
    # Lot 32 (décembre 2026) – 2e passe : International Harvester « Comanche » 4 cylindres
    ("International Harvester", "IH-COMANCHE-2.5-94ch"): (98.4, 81.8),    # 4-152, 2 488 cm³
    ("International Harvester", "IH-COMANCHE-3.2-87ch"): (104.8, 92.9),   # 4-196, 3 203 cm³
    ("International Harvester", "IH-COMANCHE-3.2-113ch"): (104.8, 92.9),
    # Lot 33 (décembre 2026) – 2e passe : Saab B308E, Renault M5Pt
    ("Saab", "SAAB-V6-3.0T-200ch"): (86.0, 85.0),                 # Saab B308E (9-5 3.0t)
    ("Renault", "FR-M5P-1.8T-270ch"): (79.7, 90.1),               # Renault M5Pt 1.8 TCe, 1 798 cm³
    # Lot 34 (décembre 2026) – 2e passe : Simca Type 180 2.2 (2 155 cm³)
    ("Simca", "SIMCA-2.2-115ch"): (91.7, 81.6),
    ("Talbot", "TALBOT-2.2-118ch"): (91.7, 81.6),                 # Talbot Tagora 2.2
    ("Talbot", "TALBOT-2.2-142ch"): (91.7, 81.6),
    # Lot 35 (décembre 2026) – 2e passe : Tata 2.2 DICOR (85 × 96, Team-BHP – à confirmer)
    ("Tata", "TATA-DICOR-2.2-140ch"): (85.0, 96.0),
    ("Tata", "TATA-DICOR-2.2-150ch"): (85.0, 96.0),
    ("Tata", "TATA-DICOR-2.2-156ch"): (85.0, 96.0),
    # Lot 36 (décembre 2026) – 2e passe : Deutz F8L 413 (125 × 130, 12 763 cm³)
    ("Deutz", "DEUTZ-F8L-12.7-178ch"): (125.0, 130.0),
    ("Deutz", "DEUTZ-F8L-12.7-256ch"): (125.0, 130.0),
    # Lot 37 (décembre 2026) – 2e passe : BMW B58, Ford MEL 462
    ("Morgan", "BMW-3.0-Turbo"): (82.0, 94.6),                    # BMW B58B30 (Morgan Plus Six)
    ("Lincoln", "FORD-MEL-7.6-345ch"): (111.3, 97.3),             # Ford MEL 462 (4,38 × 3,83 in)
    # Lot 38 (décembre 2026) – 2e passe : Facel Vega
    ("Facel Vega", "PAM-1.6-115ch"): (82.0, 78.0),                # Facellia 1 647 cm³
    ("Facel Vega", "CHRYSLER-HEMI-5.4-253ch"): (96.8, 92.1),      # Chrysler FirePower 331
    # Lot 39 (décembre 2026) – 2e passe : ZMZ-51432
    ("UAZ", "UAZ-Patriot-2.2D"): (87.0, 94.0),                    # ZMZ-51432 (manuel UAZ), 2 235 cm³
    # Lot 40 (décembre 2026) – 2e passe : Mack 672 ci (4,875 × 6 in)
    ("Mack", "MACK-END673-11.0-172ch"): (123.8, 152.4),
    ("Mack", "MACK-ENDT676-11.0-289ch"): (123.8, 152.4),
    # Lot 41 (décembre 2026) – 2e passe : Navistar MaxxForce 13 (126 × 166)
    ("International", "NAV-MAXXFORCE13-12.4-482ch"): (126.0, 166.0),
    # Lot 42 (décembre 2026) – 2e passe : DAF 1160 (130 × 146, 11 630 cm³)
    ("DAF", "DAF-DKX-11.6-280ch"): (130.0, 146.0),
    ("DAF", "DAF-11.6D-330ch"): (130.0, 146.0),
    # Lot 43 (décembre 2026) – 2e passe : Triumph slant-four
    ("Triumph", "TRIUMPH-SLANT-1.85-92ch"): (87.0, 78.0),         # 1 854 cm³
    ("Triumph", "TRIUMPH-SLANT-2.0-105ch"): (90.3, 78.0),         # 1 998 cm³
    ("Triumph", "TRIUMPH-SLANT-2.0-16V-129ch"): (90.3, 78.0),     # Dolomite Sprint
    ("Triumph", "TRIUMPH-SLANT-2.0-16V-200ch"): (90.3, 78.0),
    # Lot 44 (décembre 2026) – 2e passe : Rootes
    ("Chrysler UK", "ROOTES-1.6-69ch"): (87.3, 66.6),             # Avenger 1600
    ("Chrysler UK", "ROOTES-1.6-100ch"): (87.3, 66.6),
    ("Rootes", "ROOTES-1.7-79ch"): (81.5, 82.5),                  # Rootes 1725
    ("Rootes", "ROOTES-1.7-93ch"): (81.5, 82.5),
    ("Hillman", "ROOTES-1.7-72ch"): (81.5, 82.5),
    # Lot 45 (décembre 2026) – 2e passe : Standard « 85 mm » 2 088 cm³ (Vanguard)
    ("Standard", "STANDARD-2.1-68ch"): (85.0, 92.0),
    ("Standard", "STANDARD-L4-2.1-63ch"): (85.0, 92.0),
    ("Standard", "STANDARD-L4-2.1-68ch"): (85.0, 92.0),
    # Lot 46 (décembre 2026) – 2e passe : Gardner LW (4,25 × 6 in)
    ("Gardner", "GARDNER-6LW-8.4-102ch"): (107.95, 152.4),
    # Lot 47 (décembre 2026) – 2e passe : Pontiac 316.6 (3,9375 × 3,25 in)
    ("Pontiac", "PONT-V8-5.2-208ch"): (100.0, 82.6),
    # Lot 48 (décembre 2026) – 2e passe : Packard Twin Six 1916 (3 × 5 in)
    ("Packard", "PACKARD-V12-7.0-89ch"): (76.2, 127.0),
    # Lot 49 (décembre 2026) – 2e passe : Talbot-Lago 4 litres (90 × 104,5)
    ("Talbot-Lago", "LAGO-L6-4.0-115ch"): (90.0, 104.5),
    ("Talbot-Lago", "LAGO-L6-4.0-140ch"): (90.0, 104.5),
    # Lot 50 (décembre 2026) – Mercedes OM 422 (V8) et OM 441 (V6), 128 × 142
    ("Mercedes-Benz", "MB-OM422-14.6D-280ch"): (128.0, 142.0),
    ("Mercedes-Benz", "MB-OM441-11.0D-360ch"): (128.0, 142.0),
    # Lot 51 (décembre 2026) – Mercedes OM 934 (= Deutz TCD 5.1), 110 × 135
    ("Mercedes-Benz", "MB-OM934-5.1D-231ch"): (110.0, 135.0),
    # Lot 52 (décembre 2026) – VW K70 1800 (1 807 cm³), 87 × 76
    ("Volkswagen", "K70-1.8-90ch"): (87.0, 76.0),
    ("Volkswagen", "K70-1.8-100ch"): (87.0, 76.0),
    # Lot 53 (décembre 2026) – Lincoln V8 « fork and blade » et 337 flathead
    ("Lincoln", "LINCOLN-V8-5.9-82ch"): (86.0, 127.0),            # 357,8 ci, 3,4 × 5 in
    ("Lincoln", "LINCOLN-V8-6.3-122ch"): (88.9, 127.0),           # 384,8 ci, 3,5 × 5 in
    ("Lincoln", "LINCOLN-V8-5.5-154ch"): (88.9, 111.1),           # 336,7 ci, 3,5 × 4,375 in
    # Lot 54 (décembre 2026) – Borgward Isabella 1 493 cm³, 75 × 84,5
    ("Borgward", "BORGWARD-1.5-60ch"): (75.0, 84.5),
    ("Borgward", "BORGWARD-1.5-75ch"): (75.0, 84.5),
    # Lot 55 (décembre 2026) – SsangYong G16DF (e-XGi160), 76 × 88
    ("SsangYong", "G16-1.6-128ch"): (76.0, 88.0),
    # Lot 56 (décembre 2026) – Peugeot 505 Turbo N9TE (bloc Simca 2 155 cm³), 91,7 × 81,6
    ("Peugeot", "N9TE-160ch"): (91.7, 81.6),
    ("Peugeot", "N9TE-200ch"): (91.7, 81.6),
    # Lot 57 (décembre 2026) – Lincoln Y-block 368 (4,00 × 3,66 in)
    ("Ford", "LINCOLN-Y-6.0-294ch"): (101.6, 92.9),
    # Lot 58 (décembre 2026) – GM 54° V6 LA3 3.2 (Cadillac CTS 2003), 87,5 × 88
    ("Cadillac", "GM-V6-3.2-223ch"): (87.5, 88.0),
    # Lot 59 (décembre 2026) – GM E-Turbo L3T 1.3T (1 341 cm³), 79 × 91,2
    ("Buick", "GM-1.3T-157ch"): (79.0, 91.2),
    # Lot 60 (décembre 2026) – Daewoo A13SMS (1 349 cm³) et B12S1 (1 150 cm³)
    ("Daewoo", "A13SMS_1.3"): (76.5, 73.4),
    ("Daewoo", "SOHC-1.2-72ch"): (68.5, 78.0),
    # Lot 61 (décembre 2026) – GM SGE LE2 1.4 Turbo SIDI, 74 × 81,3
    ("Opel", "SIDI-1.4T"): (74.0, 81.3),
    # Lot 62 (décembre 2026) – FPT Tector 7 (N67) 6,7 L, 104 × 132
    ("Iveco", "FPT-TECTOR7-286ch"): (104.0, 132.0),
    # Lot 63 (décembre 2026) – Cummins ISF2.8 (GAZelle), 94 × 100
    ("GAZ", "GAZ3302D"): (94.0, 100.0),
    # Lot 64 (décembre 2026) – ZMZ-66 V8 4 254 cm³ (GAZ-66), 92 × 80
    ("GAZ", "GAZ-66-V8-4.25-115ch"): (92.0, 80.0),
    # Lot 65 (décembre 2026) – Ford Y-block 272 (3,62 × 3,30 in)
    ("Mercury", "Y-Block-4.5"): (92.1, 83.8),
    # Lot 66 (décembre 2026) – Pontiac straight-8 268,4 ci (3,375 × 3,75 in) – source forum, à confirmer
    ("Pontiac", "PONT-I8-4.4-107ch"): (85.7, 95.25),
    ("Pontiac", "PONT-I8-4.4-129ch"): (85.7, 95.25),
    # Lot 67 (décembre 2026) – Rover IOE 2,6 L (2 625 cm³), 77,8 × 92,075
    ("Rover", "ROVER-PE-2.6-125ch"): (77.8, 92.075),
    ("Rover", "ROVER-PE-2.6-138ch"): (77.8, 92.075),
    # Lot 68 (décembre 2026) – Isuzu G161 1,6 L (1 584 cm³), 82 × 75
    ("Isuzu", "ISUZU-G161-1.6-68ch"): (82.0, 75.0),
    # Lot 69 (décembre 2026) – Chrysler B 350 (1958), 4,0625 × 3,375 in
    ("Chrysler", "B-V8-5.7-309ch"): (103.2, 85.7),
    # Lot 70 (décembre 2026) – Hongqi CA4GC20TD 2.0T (1 989 cm³), 82,5 × 93
    ("Hongqi", "CA4GC20TD"): (82.5, 93.0),
    ("Hongqi", "CA4GC20TD-31"): (82.5, 93.0),
    # Lot 71 (décembre 2026) – Geely JLC-4G15B (dérivé du JLC-4G15, 1 498 cm³), 77,8 × 78,8
    ("Geely", "JLC-4G15B"): (77.8, 78.8),
    # Lot 72 (décembre 2026) – DeSoto six 236,6 ci (3 7/16 × 4 1/4 in) et 250,6 ci (3 7/16 × 4 1/2 in)
    ("DeSoto", "DS-I6-3.9-101ch"): (87.3, 108.0),
    ("DeSoto", "DS-I6-3.9-110ch"): (87.3, 108.0),
    ("DeSoto", "DS-I6-4.1-118ch"): (87.3, 114.3),
    # Lot 73 (décembre 2026) – Nash six 234,8 ci (3 3/8 × 4 3/8 in)
    ("Nash", "NASH-L6-3.8-91ch"): (85.7, 111.1),
    ("Nash", "NASH-L6-3.8-114ch"): (85.7, 111.1),
    ("Nash", "NASH-L6-3.8-117ch"): (85.7, 111.1),
    ("Nash", "NASH-L6-3.8-127ch"): (85.7, 111.1),
    # Lot 74 (décembre 2026) – Nash six 252,6 ci (3 1/2 × 4 3/8 in)
    ("Nash", "NASH-L6-4.1-122ch"): (88.9, 111.1),
    ("Nash", "NASH-L6-4.1-142ch"): (88.9, 111.1),
    # Lot 75 (décembre 2026) – Graham six 217,8 ci (3 1/4 × 4 3/8 in), atmo et compresseur
    ("Graham", "GRAHAM-L6-3.6-91ch"): (82.55, 111.1),
    ("Graham", "GRAHAM-L6-3.6-94ch"): (82.55, 111.1),
    ("Graham", "GRAHAM-L6-3.6SC-114ch"): (82.55, 111.1),
    ("Graham", "GRAHAM-L6-3.6SC-118ch"): (82.55, 111.1),
    ("Graham", "GRAHAM-L6-3.6SC-126ch"): (82.55, 111.1),
    # Lot 76 (décembre 2026) – Studebaker Champion 169,6 ci (3 × 4 in)
    ("Studebaker", "STUDE-L6-2.8-81ch"): (76.2, 101.6),
    ("Studebaker", "STUDE-L6-2.8-86ch"): (76.2, 101.6),
    ("Studebaker", "STUDE-L6-2.8-91ch"): (76.2, 101.6),
    # Lot 77 (décembre 2026) – Studebaker Commander 226,2 ci (3 5/16 × 4 3/8 in)
    ("Studebaker", "STUDE-L6-3.7-91ch"): (84.1, 111.1),
    ("Studebaker", "STUDE-L6-3.7-95ch"): (84.1, 111.1),
    # Lot 78 (décembre 2026) – PACCAR PX-9 8,9 L, 114 × 145
    ("DAF", "PACCAR-PX9-8.9-355ch"): (114.0, 145.0),
    # Lot 79 (décembre 2026) – Mack E9 V8 998 ci (5 3/8 × 5 1/2 in)
    ("Mack", "MACK-E9-16.4-456ch"): (136.5, 139.7),
    # Lot 80 (décembre 2026) – Tucker 48, Franklin O-335 (4,5 × 3,5 in)
    ("Tucker", "TUCKER-B6-5.5-168ch"): (114.3, 88.9),
    # Lot 81 (décembre 2026) – Ford 1,5 L « Dragon » 3 cyl. (Morgan Super 3), 84 × 90
    ("Morgan", "Ford-1.5T-3W"): (84.0, 90.0),
    # Lot 82 (décembre 2026) – Austin D-Series 3 995 cm³, 87,3 × 111,1
    ("BMC", "AUSTIN-D-4.0-122ch"): (87.3, 111.1),
    # Lot 83 (décembre 2026) – Coventry Climax FWMV 1,5 L V8, 63 × 60
    ("Coventry Climax", "CLIMAX-FWMV-1.5-200ch"): (63.0, 60.0),
    # Lot 84 (décembre 2026) – Mercedes OM612 2 950 cm³ (C30 CDI AMG), 88 × 97
    ("Mercedes-AMG", "OM612-3.0-AMG-231ch"): (88.0, 97.0),
    # Lot 85 (décembre 2026) – Pierce-Arrow V12 462 ci (3,5 × 4 in)
    ("Pierce-Arrow", "PA-V12-7.6-152ch"): (88.9, 101.6),
    ("Pierce-Arrow", "PA-V12-7.6-177ch"): (88.9, 101.6),
    # Lot 86 (décembre 2026) – Pierce-Arrow straight-8 366 ci (3,5 × 4,75 in)
    ("Pierce-Arrow", "PA-L8-6.0-127ch"): (88.9, 120.65),
    # Lot 87 (décembre 2026) – Stutz straight-8 : 322 ci DV32 (3,375 × 4,5 in) et 287 ci (3,19 × 4,5 in)
    ("Stutz", "STUTZ-DV32-5.3-158ch"): (85.7, 114.3),
    ("Stutz", "STUTZ-L8-4.7-93ch"): (81.0, 114.3),
    # Lot 88 (décembre 2026) – Marmon Sixteen 491 ci (3 1/8 × 4 in)
    ("Marmon", "MARMON-V16-8.0-203ch"): (79.4, 101.6),
    # Lot 89 (décembre 2026) – Venturi 300 Atlantique, PRV 2 975 cm³ turbo, 93 × 73
    ("Venturi", "Venturi-300"): (93.0, 73.0),
    # Lot 90 (décembre 2026) – Willys six 161 ci (3 1/8 × 3 1/2 in)
    ("Willys", "WILLYS-L6-2.6-81ch"): (79.4, 88.9),
    # Lot 91 (décembre 2026) – Rolls-Royce Phantom IV, B80 straight-8 5 675 cm³ (3,5 × 4,5 in)
    ("Rolls-Royce", "RR-L8-5.7-166ch"): (88.9, 114.3),
    # Lot 92 (décembre 2026) – Rolls-Royce Silver Ghost 7 036 cm³ (4,5 × 4,5 in)
    ("Rolls-Royce", "RR-L6-7.0-81ch"): (114.3, 114.3),
    # Lot 93 (décembre 2026) – Duesenberg Model A straight-8 260 ci, 73 × 127
    ("Duesenberg", "DUESENBERG-L8-4.3-101ch"): (73.0, 127.0),
    # Lot 94 (décembre 2026) – Delahaye 175 six 4 455 cm³, 94 × 107
    ("Delahaye", "DELAHAYE-L6-4.5-140ch"): (94.0, 107.0),
    # Lot 95 (décembre 2026) – Delahaye V12 145/165 4 496 cm³, 75 × 84,7
    ("Delahaye", "DELAHAYE-V12-4.5-175ch"): (75.0, 84.7),
    ("Delahaye", "DELAHAYE-V12-4.5-245ch"): (75.0, 84.7),
    # Lot 96 (décembre 2026) – Horch 12 (600/670) V12 6 021 cm³, 80 × 100
    ("Horch", "HORCH-V12-6.0-120ch"): (80.0, 100.0),
    # Lot 97 (décembre 2026) – Hotchkiss six 3 015 cm³, 80 × 100
    ("Hotchkiss", "HOTCHKISS-L6-3.0-70ch"): (80.0, 100.0),
    # Lot 98 (décembre 2026) – Maybach DS8 Zeppelin V12 7 922 cm³, 92 × 100
    ("Maybach", "MAYBACH-V12-8.0-200ch"): (92.0, 100.0),
    ("Maybach", "Zeppelin-8.0-V12"): (92.0, 100.0),
    # Lot 99 (décembre 2026) – Maybach DS7 V12 6 971 cm³, 86 × 100
    ("Maybach", "MAYBACH-V12-7.0-150ch"): (86.0, 100.0),
    # Lot 100 (décembre 2026) – Reo Royale straight-8 358 ci (≈ 3,4 × 5 in)
    ("Reo", "REO-L8-5.9-127ch"): (86.0, 127.0),
    # Lot 101 (décembre 2026) – Marquette 1930 six 212,8 ci, 79,4 × 117,5
    ("Buick", "MARQUETTE-L6-3.5-68ch"): (79.4, 117.5),
    # Lot 102 (décembre 2026) – Oakland V8 1930-32, 251 ci (3,4375 × 3,375 in)
    ("Oakland", "OAKLAND-V8-4.1-86ch"): (87.3, 85.7),
    # Lot 103 (décembre 2026) – Wanderer W25K six 1 963 cm³ à compresseur, 70 × 85
    ("Wanderer", "WANDERER-L6-2.0C-85ch"): (70.0, 85.0),
    # Lot 104 (décembre 2026) – VinFast Lux (BMW N20B20, 1 997 cm³), 84 × 90,1
    ("VinFast", "VinFast-Lux-A2.0"): (84.0, 90.1),
    ("VinFast", "VinFast-Lux-SUV-2.0"): (84.0, 90.1),
    # Lot 105 (décembre 2026) – Cosworth DFR 3,5 l : 90 × 68,6 (grandprixengines.co.uk, Note 95)
    ("Cosworth", "F1-DFR-3.5-575ch"): (90.0, 68.6),
    ("Cosworth", "F1-DFR-3.5-590ch"): (90.0, 68.6),
    ("Cosworth", "F1-DFR-3.5-620ch"): (90.0, 68.6),
    # Lot 106 – Cosworth GMA V12 (T.50) 3 994 cm³ : 81,5 × 63,8 (fiche Cosworth/GMA)
    ("Cosworth", "GMA-V12-3.9-615ch"): (81.5, 63.8),
    ("Cosworth", "GMA-V12-3.9-617ch"): (81.5, 63.8),
    ("Cosworth", "GMA-V12-3.9-663ch"): (81.5, 63.8),
    ("Cosworth", "GMA-V12-3.9-735ch"): (81.5, 63.8),
    ("Cosworth", "GMA-V12-4.0-664ch"): (81.5, 63.8),
    # Lot 107 – Cosworth SCA 997 cm³ : 80,97 × 48,41 (grandprixengines.co.uk, Note 73)
    ("Cosworth", "F1-COSWORTH-SCA-1.0-115ch"): (80.97, 48.41),
    # Lot 108 – Cosworth YB 1 993 cm³ : 90,82 × 76,95 (RS Owners Club)
    ("Cosworth", "COSWORTH-YB-RALLYE-300ch"): (90.82, 76.95),
    ("Cosworth", "COSWORTH-YB-RALLYE-360ch"): (90.82, 76.95),
    # Lot 109 – BDA Escort RS1800 1 835 cm³ : 86,75 × 77,62 (Motor Sport 02/1976)
    ("Ford", "BDA-1.8-117ch"): (86.75, 77.62),
    # Lot 110 – BDT RS200 1 803 cm³ : 86 × 77,62 (evo / Wikipedia RS200)
    ("Ford", "BDT-1.8T-250ch"): (86.0, 77.62),
    ("Ford", "R-FORD-BDT-1.8T-350ch"): (86.0, 77.62),
    # Lot 111 – BDA rallye 2,0 (Escort RS1800 Gr.4, Hart) 1 977 cm³ : 90 × 77,62 (Motor Sport 01/1976)
    ("Ford", "BDA-1.8-RALLYE-200ch"): (90.0, 77.62),
    ("Ford", "BDA-1.8-RALLYE-250ch"): (90.0, 77.62),
    # Lot 112 – Corvette C5-R 7,0 l : 4 1/8 × 4,0 in (GM/Katech, Corvette Action Center)
    ("Chevrolet", "CHV-C5R-7.0-600ch"): (104.775, 101.6),
    ("Chevrolet", "CHV-C5R-7.0-610ch"): (104.775, 101.6),
    # Lot 113 – Corvette C8.R LT6.R 5,5 l : 104,25 × 80 (cotes LT6, Hagerty/EngineLabs)
    ("Chevrolet", "CHV-C8R-5.5-500ch"): (104.25, 80.0),
    ("Chevrolet", "CHV-C8R-5.5-600ch"): (104.25, 80.0),
    # Lot 114 – Koenigsegg V8 5,0 (Jesko) : 92 × 95,25 (fiche Koenigsegg)
    ("Koenigsegg", "KOENIGSEGG-V8-5.0TT-1625ch"): (92.0, 95.25),
    ("Koenigsegg", "KOENIGSEGG-V8-5.0TT-HYB-2300ch"): (92.0, 95.25),
    # Lot 115 – IH SV-345 : 3,875 × 3,656 in
    ("International Harvester", "IH-V8-5.6-159ch"): (98.425, 92.862),
    ("International Harvester", "IH-V8-5.6-200ch"): (98.425, 92.862),
    # Lot 116 – IH SV-392 : 4,125 × 3,656 in
    ("International Harvester", "IH-V8-6.4-238ch"): (104.775, 92.862),
    # Lot 117 – Lycoming BB V12 (Auburn 12) 391 ci : 3,125 × 4,25 in
    ("Lycoming", "LYCOMING-V12-6.4-162ch"): (79.4, 108.0),
    # Lot 118 – Packard Standard Eight 319,2 ci : 3,19 × 5 in (conceptcarz)
    ("Packard", "PACKARD-L8-5.2-91ch"): (81.0, 127.0),
    ("Packard", "PACKARD-L8-5.2-112ch"): (81.0, 127.0),
    ("Packard", "PACKARD-L8-5.2-122ch"): (81.0, 127.0),
    # Lot 119 – Mahindra mHawk100 3 cyl. 1 493 cm³ : 83 × 92 (auto-data)
    ("Mahindra", "MAH-MHAWK100-1.5D-78ch"): (83.0, 92.0),
    ("Mahindra", "MAH-MHAWK100-1.5D-100ch"): (83.0, 92.0),
    # Lot 120 – Honda RA271E/RA272E V12 1 495 cm³ : 58,1 × 47 (Honda)
    ("Honda", "HONDA-F1-V12-1.5-220ch"): (58.1, 47.0),
    ("Honda", "HONDA-F1-V12-1.5-230ch"): (58.1, 47.0),
    # Lot 121 – Honda RA273E V12 2 992 cm³ : 78 × 52,2 (Honda)
    ("Honda", "HONDA-F1-V12-3.0-420ch"): (78.0, 52.2),
    # Lot 122 – Fiat 806 (moteur 406) V12 1,5 l : 50 × 63 (Motor Sport 01/1951)
    ("Fiat", "FIAT-806-V12-1.5-187ch"): (50.0, 63.0),
    # Lot 123 – Fiat A.12 6 cyl. aviation : 160 × 180
    ("Fiat", "FIAT-A12-21.7-320ch"): (160.0, 180.0),
    # Lot 124 – Alfa Romeo Tipo 308 L8 2 991 cm³ : 69 × 100
    ("Alfa Romeo", "F1-ALFA-308-3.0C-295ch"): (69.0, 100.0),
    # Lot 125 – Alfa Romeo Tipo 316 V16 2 958 cm³ : 58 × 70
    ("Alfa Romeo", "F1-ALFA-316-3.0C-350ch"): (58.0, 70.0),
    # Lot 126 – Mercedes W165 V8 1,5 l à compresseur : 64 × 58 (supercars.net)
    ("Mercedes-Benz", "F1-MERCEDES-V8-1.5C-254ch"): (64.0, 58.0),
    # Lot 127 – Ferrari 375 F1 V12 4 493 cm³ : 80 × 74,5 (ferrari.com)
    ("Ferrari", "F1-V12-4.5-350ch"): (80.0, 74.5),
    # Lot 128 – Ferrari flat-12 3,0 l (312 PB / 312 B) : 80 × 49,6 (ferrari.com, supercars.net)
    ("Ferrari", "B12-3.0-COURSE-440ch"): (80.0, 49.6),
    # Lot 129 – Nissan VRH35Z 3 496 cm³ : 85 × 77
    ("Nissan", "VRH35-3.5TT-650ch"): (85.0, 77.0),
    ("Nissan", "VRH35-3.5TT-800ch"): (85.0, 77.0),
    # Lot 130 – Porsche 935 (930/72) 2 856 cm³ : 92,8 × 70,4 (supercars.net)
    ("Porsche", "PORSCHE-935-2.85T-590ch"): (92.8, 70.4),
    # Lot 131 – Porsche 935/78 « Moby Dick » 3 211 cm³ : 95,8 × 74,4 (stuttcars)
    ("Porsche", "PORSCHE-935-3.2TT-845ch"): (95.8, 74.4),
    # Lot 132 – Porsche 935/76 (1982) / 956 2 649 cm³ : 92,3 × 66 (source forum Pelican, à confirmer)
    ("Porsche", "PORSCHE-935-2.65TT-620ch"): (92.3, 66.0),
    # Lot 133 – Oldsmobile straight-8 240 ci (1932) : 3,00 × 4,25 in (Mac's Motor City Garage)
    ("Oldsmobile", "OLDS-L8-4.0-96ch"): (76.2, 107.95),
    # Lot 134 – Hudson Super Six 288,5 ci : 3,5 × 5 in
    ("Hudson", "HUDSON-L6-4.7-77ch"): (88.9, 127.0),
    # Lot 135 – Hudson six 212 ci : 3,0 × 5,0 in
    ("Hudson", "HUDSON-L6-3.5-89ch"): (76.2, 127.0),
    ("Hudson", "HUDSON-L6-3.5-97ch"): (76.2, 127.0),
    ("Hudson", "HUDSON-L6-3.5-103ch"): (76.2, 127.0),
    # Lot 136 – Hudson Eight (1930) : 2,75 × 4,5 in
    ("Hudson", "HUDSON-L8-3.5-81ch"): (69.85, 114.3),
    # Lot 137 – Great Wall GW4C20 / GW4C20A/B 1 967 cm³ : 82,5 × 92 (mymotorlist)
    ("Haval", "GW4C20B 2.0T"): (82.5, 92.0),
    # Lot 138 – Great Wall GW4G15 / GW4G15B 1 497 cm³ : 75 × 84,7
    ("Great Wall", "GW4G15"): (75.0, 84.7),
    ("Great Wall", "GW4G15-1.5T-150ch"): (75.0, 84.7),
    ("Haval", "GW4G15B 1.5T"): (75.0, 84.7),
    ("Haval", "GW4G15B 1.5T High"): (75.0, 84.7),
    # Lot 139 – Geely JLY-4G18 1 792 cm³ : 79 × 91,5 (mymotorlist ; chinapev donne 79 × 91,4)
    ("Geely", "JLY-4G18"): (79.0, 91.5),
    # Lot 140 – Daewoo Lanos A13SMS/A14SMS 1 349 cm³ : 76,5 × 73,4
    ("Daewoo", "SOHC-1.3-75ch"): (76.5, 73.4),
    ("Daewoo", "SOHC-1.4-75ch"): (76.5, 73.4),
    # Lot 141 – Lancia Delta S4 (Abarth 233 ATR 18S) 1 759 cm³ : 88,5 × 71,5
    ("Lancia", "LANCIA-1.8-S4-250ch"): (88.5, 71.5),
    # Lot 142 – Lancia Rally 037 (232 AR4) 1 995 cm³ : 84 × 90
    ("Abarth", "R-LANCIA-037-2.0C-310ch"): (84.0, 90.0),
    ("Abarth", "R-LANCIA-037-2.0C-325ch"): (84.0, 90.0),
    # Lot 143 – BMW P60B40 (M3 GTR) 3 997 cm³ : 94 × 72
    ("BMW", "BMW-P60-4.0-450ch"): (94.0, 72.0),
    # Lot 144 – BMW P66 4,0 l : 93 × 73,6
    ("BMW", "BMW-P66-4.0-DTM-500ch"): (93.0, 73.6),
    ("BMW", "BMW-P66-4.0TT-HYB-680ch"): (93.0, 73.6),
    # Lot 145 – BMW P86 V8 2,4 l F1 : 98 × 39,75
    ("BMW", "BMW-P86-2.4-F1-750ch"): (98.0, 39.75),
    # Lot 146 – BMW M49 6 cyl. 3 453 cm³ : 94 × 84 (BMW M)
    ("BMW", "BMW-M49-3.5-COURSE-430ch"): (94.0, 84.0),
    # Lot 147 – Aston Martin RB6 (DBR4) 2 493 cm³ : 83 × 76,8 (supercars.net)
    ("Aston Martin", "AM-L6-2.5-F1-250ch"): (83.0, 76.8),
    # Lot 148 – AMG M117 6,0 (« Hammer ») 5 953 cm³ : 100 × 94,8 (supercars.net)
    ("Mercedes-AMG", "M117-6.0-AMG-385ch"): (100.0, 94.8),
    # Lot 149 – Ford 351 Cleveland : 4,00 × 3,50 in
    ("Ford", "FORD-CLEVELAND-5.8-G4-470ch"): (101.6, 88.9),
    # Lot 150 – LaSalle Series 303 V8 (1927) : 3 1/8 × 4 15/16 in (Cadillac-LaSalle Club)
    ("Cadillac", "LASALLE-V8-5.0-76ch"): (79.4, 125.4),
    # Lot 151 – LaSalle V8 322 ci (1937-40) : 3 3/8 × 4 1/2 in (Cadillac-LaSalle Club)
    ("Cadillac", "LASALLE-V8-5.3-127ch"): (85.7, 114.3),
    ("Cadillac", "LASALLE-V8-5.3-132ch"): (85.7, 114.3),
    # Lot 152 – Peugeot SA35 V10 (905) 3 499 cm³ : 91 × 53,8
    ("Peugeot Sport", "SA35-3.5V10-650ch"): (91.0, 53.8),
    # Lot 153 – Peugeot A10 V10 3,0 l (1995) 2 998 cm³ : 91 × 46,1 (Wikipedia Peugeot V10)
    ("Peugeot", "F1-PEUGEOT-V10-3.0-760ch"): (91.0, 46.1),
    # Lot 154 – ERA (base Riley) 6 cyl. 1,5 l à compresseur : 57,5 × 95,2 (conceptcarz, ERA B-Type)
    ("ERA", "F1-ERA-L6-1.5C-180ch"): (57.5, 95.2),
    ("ERA", "F1-ERA-L6-1.5C-225ch"): (57.5, 95.2),
    ("ERA", "F1-ERA-L6-1.5C-260ch"): (57.5, 95.2),
    # Lot 155 – BRM V12 3,0 l (P101/P142) : 74,6 × 57,2 (Motor Sport, ultimatecarpage)
    ("BRM", "F1-BRM-V12-3.0-440ch"): (74.6, 57.2),
    ("BRM", "F1-BRM-V12-3.0-470ch"): (74.6, 57.2),
    # Lot 156 – Lamborghini LE3512 V12 3,5 l : 87 × 49
    ("Lamborghini", "LAMBO-F1-V12-3.5-680ch"): (87.0, 49.0),
    ("Lamborghini", "F1-LAMBO-V12-3.5-650ch"): (87.0, 49.0),
    ("Lamborghini", "F1-LAMBO-V12-3.5-700ch"): (87.0, 49.0),
    # Lot 157 – Yamaha OX99 V12 3,5 l : 84 × 52,6 (Wikipedia Yamaha F1 engine)
    ("Brabham", "YAMAHA-OX99-3.5-660ch"): (84.0, 52.6),
    ("Yamaha", "F1-YAMAHA-V12-3.5-700ch"): (84.0, 52.6),
    # Lot 158 – Yamaha V10 3,0 l (OX10/OX11) 2 996 cm³ : 90 × 47,1 (Wikipedia Yamaha F1 engine)
    ("Yamaha", "F1-YAMAHA-V10-3.0-700ch"): (90.0, 47.1),
    ("Yamaha", "F1-YAMAHA-V10-3.0-730ch"): (90.0, 47.1),
    # Lot 159 – Trabant P 50 (2 cyl. 2T, 499 cm³) : 66 × 73
    ("Sachsenring", "P50-0.5-2T-18ch"): (66.0, 73.0),
    ("Sachsenring", "P50-0.5-2T-20ch"): (66.0, 73.0),
    # Lot 160 – Trabant P 60 (594,5 cm³) : 72 × 73
    ("Sachsenring", "P60-0.6-2T-23ch"): (72.0, 73.0),
    ("Sachsenring", "P60-0.6-2T-26ch"): (72.0, 73.0),
    # Lot 161 – Auto Union 1000 / 1000 Sp (3 cyl. 2T, 981 cm³) : 74 × 76
    ("Auto Union", "AU-2T-1.0-44ch"): (74.0, 76.0),
    ("Auto Union", "AU-2T-1.0-50ch"): (74.0, 76.0),
    ("Auto Union", "AU-2T-1.0-55ch"): (74.0, 76.0),
    # Lot 162 – DKW F8 Reichsklasse (589 cm³) : 74 × 68,5
    ("DKW", "DKW-2T-0.6-18ch"): (74.0, 68.5),
    # Lot 163 – DKW / IFA F8 (690 cm³) : 76 × 76
    ("IFA", "DKW-2T-0.7-20ch"): (76.0, 76.0),
    ("IFA", "DKW-2T-0.7-22ch"): (76.0, 76.0),
    # Lot 164 – DKW 3=6 F91/F93 (896 cm³) : 71 × 76 (autoboom)
    ("DKW", "DKW-2T-0.9-34ch"): (71.0, 76.0),
    ("DKW", "DKW-2T-0.9-38ch"): (71.0, 76.0),
    ("DKW", "DKW-2T-0.9-40ch"): (71.0, 76.0),
    # Lot 165 – IFA F9 / Wartburg 311 (900 cm³) : 70 × 78 (forum Autosport, d'après W. Oswald – à confirmer)
    ("IFA", "IFA-0.9-2T-28ch"): (70.0, 78.0),
    ("IFA", "DKW-2T-0.9-28ch"): (70.0, 78.0),
    ("IFA", "DKW-2T-0.9-30ch"): (70.0, 78.0),
    # Lot 166 – Lloyd LP 400 (386 cm³) : 62 × 64
    ("Lloyd", "LLOYD-2T-0.4-13ch"): (62.0, 64.0),
    # Lot 167 – Lloyd LP 300 (293 cm³) : 54 × 64 (alésage du 400 moins 8 mm, même course)
    ("Lloyd", "LLOYD-2T-0.3-10ch"): (54.0, 64.0),
    # Lot 168 – Goliath GP 700 (688 cm³) : 74 × 80 (catalogue Automobil Revue)
    ("Goliath", "GOLIATH-2T-0.7-24ch"): (74.0, 80.0),
    ("Goliath", "GOLIATH-2T-0.7-29ch"): (74.0, 80.0),
    # Lot 169 – DeSoto FireDome Hemi 276 ci (Facel Vega FV) : 92 × 85 (ultimatecarpage)
    ("Facel Vega", "CHRYSLER-HEMI-4.5-182ch"): (92.0, 85.0),
    # Lot 170 – Benz Velo (1 cyl., 1 045 cm³, 3 ch) : 110 × 110 (auto.cz)
    ("Benz", "BENZ-1C-1.1-3ch"): (110.0, 110.0),
    # Lot 171 – Lycoming 8 cyl. 279,8 ci (Auburn 851/852) : 77,8 × 120,6 (ultimatecarpage, conceptcarz)
    ("Lycoming", "LYCOMING-L8-4.6-117ch"): (77.8, 120.6),
    ("Lycoming", "LYCOMING-L8-4.6SC-152ch"): (77.8, 120.6),
    # Lot 172 – Lycoming 8 cyl. 268,6 ci (Auburn 8-98/8-100) : 3 × 4 3/4 in (conceptcarz, arrondi 76 × 121)
    ("Lycoming", "LYCOMING-L8-4.4-66ch"): (76.2, 120.65),
    ("Lycoming", "LYCOMING-L8-4.4-69ch"): (76.2, 120.65),
    ("Lycoming", "LYCOMING-L8-4.4-86ch"): (76.2, 120.65),
    ("Lycoming", "LYCOMING-L8-4.4-99ch"): (76.2, 120.65),
    # Lot 173 – Pontiac 6 cyl. 239 ci (1941-54) : 3 9/16 × 4 in (conceptcarz : 90 × 102 arrondi)
    ("Pontiac", "PONT-I6-3.9-91ch"): (90.49, 101.6),
    ("Pontiac", "PONT-I6-3.9-167ch"): (90.49, 101.6),
    # Lot 174 – Pontiac 8 cyl. 248,9 ci (1937-54) : 3 1/4 × 3 3/4 in (conceptcarz)
    ("Pontiac", "PONT-I8-4.1-104ch"): (82.55, 95.25),
    # Lot 175 – Hongqi 8V100 (CA72/CA770, 5 655 cm³) : 100 × 90 (motor-car.net, carbaze, ultimatespecs)
    ("Hongqi", "HONGQI-V8-5.6-200ch"): (100.0, 90.0),
    ("Hongqi", "HONGQI-V8-5.6-220ch"): (100.0, 90.0),
    # Lot 176 – Lycoming 8 cyl. 298,6 ci (Auburn 8-88/120, Cord L-29) : 3 1/4 × 4 1/2 in (uniquecarsandparts, conceptcarz)
    ("Lycoming", "LYCOMING-L8-4.9-72ch"): (82.55, 114.3),
    ("Lycoming", "LYCOMING-L8-4.9-117ch"): (82.55, 114.3),
    ("Lycoming", "LYCOMING-L8-4.9-127ch"): (82.55, 114.3),
    ("Lycoming", "LYCOMING-L8-4.9-128ch"): (82.55, 114.3),
    # Lot 177 – Porsche Boxster S 987 3.2 280 ch (3 179 cm³) : 93 × 78 (auto-data.net)
    ("Porsche", "M97/20"): (93.0, 78.0),
    # Lot 178 – Porsche 962/70 IMSA 2,8 l (2 869 cm³, 680 ch) : 93 × 70,4 (conceptcarz)
    ("Porsche", "PORSCHE-962-2.8TT-680ch"): (93.0, 70.4),
    # Lot 179 – Porsche 935 (2018) = moteur 911 GT2 RS 991.2 (3 800 cm³) : 102 × 77,5 (Porsche Motorsport)
    ("Porsche", "PORSCHE-MA2-3.8TT-700ch"): (102.0, 77.5),
    # Lot 180 – Porsche 911 (GT3) RSR 4.0 997/991 (3 996 cm³) : 102,7 × 80,4 (ultimatecarpage, stuttcars)
    ("Porsche", "PORSCHE-RSR-4.0-485ch"): (102.7, 80.4),
    # Lot 181 – Porsche 3512 F1 V12 (3 499 cm³) : 76 × 64,3 (Wikipedia)
    ("Porsche", "F1-PORSCHE-V12-3.5-650ch"): (76.0, 64.3),
    # Lot 182 – Porsche Type 360 Cisitalia flat-12 (1 493 cm³) : 56 × 50,5 (Wikipedia)
    ("Porsche", "F1-PORSCHE-360-1.5C-385ch"): (56.0, 50.5),
    # Lot 183 – Honda S500 AS280E (531 cm³) : 54 × 58 (encycarpedia)
    ("Honda", "HONDA-S-0.5-44ch"): (54.0, 58.0),
    # Lot 184 – Toyota 3R (1 897 cm³) : 88 × 78 (sources : 88 / 87,8 × 78 ; 88 retenu, cohérent avec 1 897 cm³)
    ("Toyota", "TOY-R-1.9-90ch"): (88.0, 78.0),
    # Lot 185 – Toyota 2U flat-twin (790 cm³) : 83 × 73 (Wikipedia)
    ("Toyota", "TOY-2U-0.8-45ch"): (83.0, 73.0),
    # Lot 186 – Toyota V8 4,0 l (Century, moteur 5V, 3 994 cm³) : 87 × 84 (Wikipedia, automoli)
    ("Toyota", "TOY-3V-4.0-180ch"): (87.0, 84.0),
    # Lot 187 – Mercedes-Benz M123 (W123 250, 2 525 cm³) : 86 × 72,45 (Wikipedia, ultimatespecs)
    ("Mercedes-Benz", "M123-2.5-129ch"): (86.0, 72.45),
    ("Mercedes-Benz", "M123-2.5-140ch"): (86.0, 72.45),
    # Lot 188 – Mercedes-Benz 2,3 l 150 ch (M111 E23, 2 295 cm³) : 90,9 × 88,4 (Wikipedia)
    ("Mercedes-Benz", "MB-2.3-150ch"): (90.9, 88.4),
    # Lot 189 – Mercedes-Benz 3,2 l 6 cyl. (M104 E32 / M112 E32, 3 199 cm³) : 89,9 × 84 (Wikipedia)
    ("Mercedes-Benz", "MB-3.2-220ch"): (89.9, 84.0),
    # Lot 190 – PSA bicylindre 652 cm³ (Citroën Visa / LNA, moteur Peugeot) : 77 × 70 (autotitre, ultimatespecs)
    ("Peugeot", "VISA-652-34ch"): (77.0, 70.0),
    ("Peugeot", "VISA-652-36ch"): (77.0, 70.0),
    # Lot 191 – BMW M335 (BMW 335, 3 485 cm³) : 82 × 110 (Wikipedia, ultimatespecs)
    ("BMW", "BMW-L6-3.5-90ch"): (82.0, 110.0),
    # Lot 192 – Hanomag 2/10 PS « Kommissbrot » (1 cyl., 502 cm³) : 80 × 100 (Auto Bild)
    ("Hanomag", "HANOMAG-1C-0.5-10ch"): (80.0, 100.0),
    # Lot 193 – Daihatsu 1,3 l NR (fiche « 2NR-VE_1.3 » ; 1,3 l = 1NR-VE, 1 329 cm³) : 72,5 × 80,5 (Wikipedia, toyota-club)
    ("Daihatsu", "2NR-VE_1.3"): (72.5, 80.5),
    # Lot 194 – Hyundai 2,0 CRDi 185 ch (fiche « U2 » ; 185 ch = R 2.0 D4HA, 1 995 cm³) : 84 × 90 (Wikipedia, auto-data)
    ("Hyundai", "U2 2.0 CRDi"): (84.0, 90.0),
    # Lot 195 – Continental F226 / Kaiser-Frazer « Supersonic » 226 ci (3 707 cm³, 100 à 140 ch) :
    #           3,3125 × 4,375 in (alésage : catalogue Elgin F226 ; course : jeepfan 226 ; cohérent avec 226,2 ci)
    ("Continental", "CONTINENTAL-L6-3.7-101ch"): (84.14, 111.13),
    ("Continental", "CONTINENTAL-L6-3.7-114ch"): (84.14, 111.13),
    ("Continental", "CONTINENTAL-L6-3.7-117ch"): (84.14, 111.13),
    ("Continental", "CONTINENTAL-L6-3.7SC-142ch"): (84.14, 111.13),
    # Lot 196 – Vauxhall 30-98 OE (4 224 cm³) : 98 × 140 (Wikipedia, ultimatecarpage)
    ("Vauxhall", "VX-L4-4.2-114ch"): (98.0, 140.0),
    # Lot 197 – Vauxhall 30-98 E (4 525 cm³) : 98 × 150 (Wikipedia, Motor Sport 1946)
    ("Vauxhall", "VX-L4-4.5-91ch"): (98.0, 150.0),
    # Lot 198 – Vauxhall 4,0 l type D / Prince Henry (3 969 cm³) : 95 × 140
    #           (Motor Sport 1980 : D-Type alésage 95 mm, 4 litres ; course 140 mm avant l'allongement à 150 du type E)
    ("Vauxhall", "VX-L4-4.0-61ch"): (95.0, 140.0),
    ("Vauxhall", "VX-L4-4.0-76ch"): (95.0, 140.0),
    # Lot 199 – Ford 1,8 D Endura-DE / Lynx (1 753 cm³) : 82,5 × 82 (auto-data, manuel atelier Ford)
    ("Ford", "D-1.8-67ch"): (82.5, 82.0),
    # Lot 200 – Ford 1,6 D LT « Dagenham » (1 608 cm³) : 80 × 80
    #           (Commercial Motor 1988 : alésage porté de 80 à 82,5 mm pour le 1,8 ; course 80 : cohérente avec 1 608 cm³)
    ("Ford", "D-1.6-54ch"): (80.0, 80.0),
    # Lot 201 – Fiat 1,9 D (1 929 cm³, Uno / Tipo / Ducato) : 82,6 × 90 (auto-data, ultimatespecs)
    ("Fiat", "D-1.9-60ch"): (82.6, 90.0),
    ("Fiat", "D-1.9-72ch"): (82.6, 90.0),
    # Lot 202 – Perkins 4.203 (3 336 cm³) : 3,6 × 5 in (tractordata, fiches de révision)
    ("Perkins", "PERKINS-4.203-3.3D-70ch"): (91.44, 127.0),
    # Lot 203 – Perkins 4.108 (1 760 cm³) : 3,125 × 3,5 in (alésage du 4.107, course du 4.99 dont il dérive : Wikipedia ; cohérent avec 1 760 cm³)
    ("Perkins", "PERKINS-4.108-1.8D-52ch"): (79.38, 88.9),
    # Lot 204 – Kubota Z402 (2 cyl., 400 cm³) : 64 × 62,2 (Kubota, engine-specs)
    ("Kubota", "KUBOTA-Z402-5ch"): (64.0, 62.2),
    # Lot 205 – Lombardini LDW 502 (2 cyl., 505 cm³) : 72 × 62 (fiche Lombardini Marine)
    ("Lombardini", "LOMBARDINI-LDW502-5ch"): (72.0, 62.0),
    # Lot 206 – Iveco / FPT F1A 2,3 l (2 300 cm³) : 88 × 94 (manuel de réparation Iveco F1)
    ("Iveco", "IVECO-F1A-2.3D-116ch"): (88.0, 94.0),
    # Lot 207 – Volvo D12 (12,1 l) : 131 × 150 (mymotorlist, Volvo Penta)
    ("Volvo", "VOLVO-D12-12.1-420ch"): (131.0, 150.0),
    # Lot 208 – DAF XE 12,6 l (12 580 cm³) : 130 × 158 (mymotorlist)
    ("DAF", "DAF-XE-12.6-381ch"): (130.0, 158.0),
    # Lot 209 – Fiat FIRE 769 cm³ (156A4.000) : 65 × 58 (fiche FIRE Fiat Forum, Wikipedia)
    ("Fiat", "FIRE-0.75-34ch"): (65.0, 58.0),
    # Lot 210 – Nissan MA12S (1 235 cm³) : 71 × 78 (Wikipedia « Nissan MA engine »)
    ("Nissan", "MA12-57ch"): (71.0, 78.0),
    # Lot 211 – Peugeot XK 204 (1 130 cm³) : 75 × 64 (motor-car.net, automoli)
    ("Peugeot", "XK-53ch"): (75.0, 64.0),
    # Lot 212 – Peugeot XL 304 1,3 l : 78 × 67,5 (automoli, fiche 304 1.3 SLS / XL5 1 290 cm³ ;
    #           XL3 = 1 288 cm³ de la même famille – cote moins directe)
    ("Peugeot", "XL3-65ch"): (78.0, 67.5),
    ("Peugeot", "XL3-75ch"): (78.0, 67.5),
    # Lot 213 – Citroën Rosalie 8CV (1 452 cm³) : 68 × 100 (citroenet.org.uk)
    ("Citroën", "CIT-ROS-1.45-32ch"): (68.0, 100.0),
    # Lot 214 – Mitsubishi 3G82 (796 cm³, 45 ch, Towny/Minicab 800) : 65 × 80 (Wikipedia « Mitsubishi 3G8 engine »)
    ("Mitsubishi", "3G8-0.8-45ch"): (65.0, 80.0),
    # Lot 215 – Mazda PB (987 cm³, OHV) : 68 × 68 (Wikipedia « Mazda OHV engine »)
    ("Mazda", "MZ-PB-1.0-52ch"): (68.0, 68.0),
    # Lot 216 – Mazda MA (1 970 cm³) : 80 × 98 (Wikipedia « Mazda F engine », auto-data)
    ("Mazda", "MZ-MA-2.0-90ch"): (80.0, 98.0),
    # Lot 217 – Vauxhall Wyvern L/E (1 442 cm³, 35 ch) : 69,5 × 95 (Grace's Guide)
    ("Vauxhall", "VX-L4-1.4-35ch"): (69.5, 95.0),
    # Lot 218 – Vauxhall Velox L/E (2 275 cm³, 55 ch) : 69,5 × 100 (Grace's Guide, motor-car.net)
    ("Vauxhall", "VX-L6-2.3-55ch"): (69.5, 100.0),
    ("Vauxhall", "VX-L6-2.3-56ch"): (69.5, 100.0),
    # Lot 219 – MG XPAG (1 250 cm³) : 66,5 × 90 (alésage : MGOC Spares ; course 90 mm du « short-stroke » XPJM/XPAG :
    #           source historique moins formelle, cohérente avec 1 250 cm³)
    ("MG", "XPAG-1.3"): (66.5, 90.0),
    ("MG", "MG-XPAG-1.25-54ch"): (66.5, 90.0),
    # Lot 220 – Tata 1,4 l (1 405 cm³, Indica essence et diesel 475) : 75 × 79,5 (auto-data, automoli)
    ("Tata", "Indica-1.4"): (75.0, 79.5),
    ("Tata", "TATA-1.4-85ch"): (75.0, 79.5),
    ("Tata", "TATA-475-1.4D-53ch"): (75.0, 79.5),
    # Lot 221 – Morris Eight / Minor MM side-valve (918 cm³) : 57 × 90 (kfz-tech, MMOC)
    ("Morris", "MORRIS-L4-0.9-24ch"): (57.0, 90.0),
    # Lot 222 – Morris Oxford MO / Hindustan Fourteen side-valve (1 476 cm³) : 73,5 × 87 (Unique Cars and Parts)
    ("Hindustan Motors", "MORRIS-SV-1.5-41ch"): (73.5, 87.0),
    # Lot 223 – Moskvitch 400 (1 074 cm³) : 67,5 × 75 (auto-data)
    ("Moskvitch", "MZMA-1.1-26ch"): (67.5, 75.0),
    # Lot 224 – Subaru EK31 (356 cm³, 2T) : 61,5 × 60 (liste des moteurs Subaru, kfz-tech)
    ("Subaru", "EK31-0.36-16ch"): (61.5, 60.0),
    # Lot 225 – Fiat 100 633 cm³ (SEAT 600) : 60 × 56 (Wikipedia « Fiat 100 series engine »)
    ("SEAT", "SEAT-0.6-19ch"): (60.0, 56.0),
    # Lot 226 – Fiat-Abarth 750 (748 cm³) : 61 × 64 (Wikipedia « Fiat 100 series engine »)
    ("Abarth", "ABARTH-750-47ch"): (61.0, 64.0),
    ("Abarth", "ABARTH-750-57ch"): (61.0, 64.0),
    # Lot 227 – Daewoo / GM B10S S-TEC 1,0 (995 cm³) : 68,5 × 67,5 (Wikipedia S-TEC, auto-data)
    ("Daewoo", "SOHC-1.0-64ch"): (68.5, 67.5),
    ("Daewoo", "SOHC-1.0-67ch"): (68.5, 67.5),
    # Lot 228 – Rover Ten P1 (1 389 cm³) : 66,5 × 100 (Grace's Guide, Unique Cars and Parts)
    ("Rover", "ROVER-L4-1.4-39ch"): (66.5, 100.0),
    # Lot 229 – Rover IOE 2,0 l 4 cyl. (1 997 cm³, Rover 60) : 77,8 × 105 (Unique Cars and Parts)
    ("Rover", "ROVER-IOE-2.0-61ch"): (77.8, 105.0),
    #           ROVER-2.0-52ch : même bloc 2,0 l (Land Rover 52 ch) – rattachement moins direct
    ("Rover", "ROVER-2.0-52ch"): (77.8, 105.0),
    # Lot 230 – Alpina B7 Turbo (M30, 2 986 cm³) : 89 × 80 (supercars.net)
    ("Alpina", "ALPINA-M30-3.0T-300ch"): (89.0, 80.0),
    # Lot 231 – Dacia 1410 (1 397 cm³) : 76 × 77 (automoli, liste des moteurs Renault)
    ("Dacia", "DACIA-1.4-63ch"): (76.0, 77.0),
    # Lot 232 – Renault K4M (1 598 cm³) : 79,5 × 80,5 (Wikipedia « Renault K-Type engine »)
    ("Iran Khodro", "K4M850CNG"): (79.5, 80.5),
    # Lot 233 – Isuzu 4XF1 (1 809 cm³) : 80 × 90 (liste des moteurs Isuzu)
    ("Isuzu", "ISUZU-4XF1-1.8-142ch"): (80.0, 90.0),
    # Lot 234 – sources de forum (moins formelles), cohérentes avec la cylindrée :
    #   Holden Red 138 ci : 3,125 × 3,0 in ; Oldsmobile Viking V8 260 ci : 3,375 × 3,625 in
    ("Holden", "HOLDEN-RED-2.25-96ch"): (79.375, 76.2),
    ("Oldsmobile", "VIKING-V8-4.3-82ch"): (85.725, 92.075),
    # Lot 235 – Renault Frégate type 668 (1 996 cm³) : 85 × 88 ; Étendard 671 (2 141 cm³) : 88 × 88
    #           (techno-science.net / Wikipedia FR, ultimatespecs, planeterenault)
    ("Renault", "RENAULT-668-2.0-58ch"): (85.0, 88.0),
    ("Renault", "RENAULT-ETENDARD-2.1-77ch"): (88.0, 88.0),
    # Lot 236 – Renault Juvaquatre (1 003 cm³) : 58 × 95 (Wikipedia « Renault Juvaquatre »)
    ("Renault", "RENAULT-1.0-24ch"): (58.0, 95.0),
    # Lot 237 – Lancia Appia V4 (1 090 cm³) : 68 × 75 (conceptcarz, supercars.net)
    ("Lancia", "Lancia-Appia-1.1"): (68.0, 75.0),
    ("Lancia", "LANCIA-V4-1.1-38ch"): (68.0, 75.0),
    # Lot 238 – Citroën Rosalie 10CV (1 767 cm³) : 75 × 100 (citroenet) ;
    #           15CV 6 cyl. (2 650 cm³) : mêmes cylindres que le 10CV (Wikipedia « Citroën Rosalie »)
    ("Citroën", "CIT-ROS-1.8-36ch"): (75.0, 100.0),
    ("Citroën", "CIT-ROS-L6-2.65-56ch"): (75.0, 100.0),
    # Lot 239 – Opel 1,5 l OHV (1 488 cm³) : 80 × 74 (alt-opel.eu, fiche Rekord P2 1,5 ;
    #           même moteur 1 488 cm³ que l'Olympia 1,5 – rattachement moins direct pour les versions anciennes)
    ("Opel", "OPEL-1.5-36ch"): (80.0, 74.0),
    ("Opel", "OPEL-1.5-37ch"): (80.0, 74.0),
    ("Opel", "OPEL-1.5-40ch"): (80.0, 74.0),
    ("Opel", "OPEL-1.5-45ch"): (80.0, 74.0),
    # Lot 240 – Fiat 124 1,4 (1 438 cm³) : 80 × 71,5 (Wikipedia « Fiat 124 series engine » : alésage 80, course 71,5 de la série)
    ("Fiat", "FIAT-1.4-65ch"): (80.0, 71.5),
    ("Fiat", "FIAT-1.4-72ch"): (80.0, 71.5),
    # Lot 241 – Vauxhall 4 cyl. « short-stroke » 1 508 cm³ (Wyvern EIX, Victor F/FB, VX4/90 FB) : 79,37 × 76,2
    #           (Motor Sport 1962, Unique Cars and Parts, motorheritage.org.au)
    ("Vauxhall", "VX-L4-1.5-41ch"): (79.37, 76.2),
    ("Vauxhall", "VX-L4-1.5-56ch"): (79.37, 76.2),
    ("Vauxhall", "VX-L4-1.5-57ch"): (79.37, 76.2),
    ("Vauxhall", "VX-L4-1.5-72ch"): (79.37, 76.2),
    # Lot 242 – Vauxhall FB30 1 594 cm³ : alésage 81,6 (Motor Sport 1963), course 76,2 conservée
    ("Vauxhall", "VX-L4-1.6-60ch"): (81.6, 76.2),
    ("Vauxhall", "VX-L4-1.6-86ch"): (81.6, 76.2),
    # Lot 243 – Vauxhall 6 cyl. « short-stroke » 2 262 cm³ (Velox EIPV, Cresta) : 79,37 × 76,2 (motorheritage.org.au)
    ("Vauxhall", "VX-L6-2.3-65ch"): (79.37, 76.2),
    ("Vauxhall", "VX-L6-2.3-84ch"): (79.37, 76.2),
    # Lot 244 – Vauxhall 10-4 (1 203 cm³) : 63,5 × 95 (Wikipedia 12-4, amazingclassiccars)
    ("Vauxhall", "VX-L4-1.2-32ch"): (63.5, 95.0),
    # Lot 245 – Vauxhall Light Six ASY 1 530 cm³ : 57 × 100 ; ASX/14-6 1 781 cm³ : 61,5 × 100 (Wikipedia « Vauxhall Light Six »)
    ("Vauxhall", "VX-L6-1.5-42ch"): (57.0, 100.0),
    ("Vauxhall", "VX-L6-1.8-49ch"): (61.5, 100.0),
    # Lot 246 – Vauxhall Cadet (2 048 cm³) : 67,5 × 95,25 (Wikipedia « Vauxhall Cadet »)
    ("Vauxhall", "VX-L6-2.0-49ch"): (67.5, 95.25),
    # Lot 247 – BL S-series 1,6 (1 598 cm³) : 76,2 × 87,6 (auto-data, cararac)
    ("British Leyland", "BL-S-1.6-86ch"): (76.2, 87.6),
    ("British Leyland", "BL-S-1.6-104ch"): (76.2, 87.6),
    # Lot 248 – Crosley CoBra / CIBA (724 cm³) : 2,5 × 2,25 in (Mac's Motor City Garage, Crosley Auto Club)
    ("Crosley", "CROSLEY-CIBA-0.7-27ch"): (63.5, 57.15),
    ("Crosley", "CROSLEY-COBRA-0.7-27ch"): (63.5, 57.15),
    # Lot 249 – Borgward Hansa 1500 (1 498 cm³) : 72 × 92 (motor-car.net)
    ("Borgward", "BORGWARD-1.5-48ch"): (72.0, 92.0),
    # Lot 250 – Willys Whippet Four (134,2 ci) : 3 1/8 × 4 3/8 in (Mac's Motor City Garage, Wikipedia Go Devil)
    ("Willys", "WHIPPET-L4-2.2-30ch"): (79.375, 111.125),
    # Lot 252 – Rockne 6 (189,8 ci) : 3 1/8 × 4 1/8 in (Studebaker Drivers Club, forum – source moins formelle)
    ("Studebaker", "ROCKNE-L6-3.1-67ch"): (79.375, 104.775),
    # Lot 253 – Packard Single Eight (357,8 ci, 5 863 cm³) : 85,7 × 127 (Packard Eight, classiccars wiki ; conceptcarz)
    ("Packard", "PACKARD-L8-5.9-86ch"): (85.725, 127.0),
    # Lot 254 – Hanomag (de.wikipedia) : Rekord Typ 15 1 504 cm³ 71 × 95 ; Diesel D 19 1 910 cm³ 80 × 95 ;
    #           Sturm 2 252 cm³ 71 × 95 ; Garant/Kurier Typ 11 1 097 cm³ 63 × 88
    ("Hanomag", "HANOMAG-L4-1.5-32ch"): (71.0, 95.0),
    ("Hanomag", "HANOMAG-D19-1.9-35ch"): (80.0, 95.0),
    ("Hanomag", "HANOMAG-L6-2.3-50ch"): (71.0, 95.0),
    ("Hanomag", "HANOMAG-L4-1.1-23ch"): (63.0, 88.0),
    # Lot 255 – Tatra 87 V8 (2 969 cm³, 75 ch) : 75 × 84 ; Tatra 57 (1 155 cm³) : 70 × 75 (de.wikipedia)
    ("Tatra", "TATRA-V8-3.0-75ch"): (75.0, 84.0),
    ("Tatra", "TATRA-B4-1.2-18ch"): (70.0, 75.0),
    ("Tatra", "TATRA-B4-1.2-20ch"): (70.0, 75.0),
    # Lot 256 – SAIC 15S4C (1 498 cm³) : 75 × 84,8 (carsart, thecarspec – MG3 1.5 VTi-Tech)
    ("SAIC", "SAIC-1.5-106ch"): (75.0, 84.8),
    ("SAIC", "SAIC-M2-1.5"): (75.0, 84.8),
    # Lot 257 – Daihatsu CL diesel (993 cm³) : 76 × 73 (Wikipedia C-series, Commercial Motor 1983)
    ("Daihatsu", "CL-1.0TD-46ch"): (76.0, 73.0),
    ("Daihatsu", "DAIHATSU-CL-1.0D-37ch"): (76.0, 73.0),
    # Lot 258 – Subaru EN07 (658 cm³) : 56 × 66,8 (Wikipedia « Subaru EN engine »)
    ("Subaru", "EN07-0.66SC-64ch"): (56.0, 66.8),
    # Lot 259 – Suzuki 2T FB/L50 (359 cm³, 2 cyl.) et T5/LJ50 (539 cm³, 3 cyl.) : 61 × 61,5 (liste des moteurs Suzuki)
    ("Suzuki", "SZ-2T-0.36-25ch"): (61.0, 61.5),
    ("Suzuki", "SZ-2T-0.55-33ch"): (61.0, 61.5),
    # Lot 260 – Amilcar CC (903 cm³) : 55 × 95 (Motor Sport 1947, Unique Cars and Parts) ;
    #           CGS / CGSS (1 074 cm³) : 60 × 95 (Motor Sport 1947, conceptcarz, museo Nicolis) ;
    #           C6 (1 094 cm³, 6 cyl.) : 56 × 74 (goldenera.fi)
    ("Amilcar", "AMILCAR-0.9-18ch"): (55.0, 95.0),
    ("Amilcar", "AMILCAR-1.1-30ch"): (60.0, 95.0),
    ("Amilcar", "AMILCAR-1.1-35ch"): (60.0, 95.0),
    ("Amilcar", "AMILCAR-1.1-L6C-83ch"): (56.0, 74.0),
    # Lot 261 – Delage DI (2 121 cm³) : 75 × 120 (Wikipedia « Delage »)
    ("Delage", "DELAGE-2.1-30ch"): (75.0, 120.0),
    ("Delage", "DELAGE-2.1-38ch"): (75.0, 120.0),
    # Lot 262 – Salmson AL / Grand Sport (1 086 cm³) : 62,2 × 90 (motormarques.com)
    ("Salmson", "SALMSON-AL-1.1-18ch"): (62.2, 90.0),
    ("Salmson", "SALMSON-DOHC-1.1-33ch"): (62.2, 90.0),
    # Lot 263 – BMW 3/20 AM (782 cm³) : 56 × 80 (Wikipedia « BMW 3/20 » : course 80 ; « BMW 319 » : alésage 56 → 58) ;
    #           BMW 309 (845 cm³) : 58 × 80 (Wikipedia « BMW 319 », BMW Group Classic 845 cm³)
    ("BMW", "BMW-0.8-20ch"): (56.0, 80.0),
    ("BMW", "BMW-0.85-22ch"): (58.0, 80.0),
    # Lot 264 – Audi Typ K 14/50 (3 560 cm³) : 90 × 140 ; Typ M 18/70 (4 655 cm³) : 90 × 122 (Wikipedia, kfz-tech.de)
    ("Audi", "AUDI-K-3.6-50ch"): (90.0, 140.0),
    ("Audi", "AUDI-M-L6-4.7-70ch"): (90.0, 122.0),
    # Lot 265 – ALFA 20-30 ES Sport (4 250 cm³, 67 ch) : 102 × 130 (Unique Cars and Parts)
    ("Alfa Romeo", "ALFA-20HP-4.2-67ch"): (102.0, 130.0),
    # Lot 267 – Essex Four 1919-1923 : 3 3/8 × 5 in = 85,725 × 127 (forum HET Club – source secondaire, à confirmer)
    ("Hudson", "ESSEX-2.9-56ch"): (85.725, 127.0),
    # Lot 268 – ALFA 24 HP / 20-30 HP (4 084 cm³ réels, référentiel « 4.2 ») : 100 × 130 (Museo Storico Alfa Romeo, Wikipedia « ALFA 24 HP »)
    ("Alfa Romeo", "ALFA-20HP-4.2-49ch"): (100.0, 130.0),
    # Lot 269 – Alfa Romeo RL Normale (2 916 cm³ réels, « 3 litres ») : 75 × 110 (Stellantis Heritage : Sport alésage 76 au lieu de 75, course 110 ; carbaze)
    ("Alfa Romeo", "AR-RL-L6-3.0-56ch"): (75.0, 110.0),
    # Lot 270 – Borgward Hansa 1800 (1 758 cm³, 60 ch) : 78 × 92 (motor-car.net : alésage porté à 78 mm, course 92 inchangée)
    ("Borgward", "BORGWARD-1.8-60ch"): (78.0, 92.0),
    # Lot 271 – Hansa 1800 Diesel (1 758 cm³, 42 ch) : 78 × 92 — même cylindrée que l'essence, cote non publiée explicitement (à confirmer)
    ("Borgward", "BORGWARD-1.8D-42ch"): (78.0, 92.0),
    # Lot 272 – Hyundai Smartstream G1.6 T-GDi (1 598 cm³, i20 N / i30 N) : 75,6 × 89 (Kia owner's manual, Wikipedia « Hyundai Smartstream engine »)
    ("Hyundai_N", "G4LP 1.6 T-GDI"): (75.6, 89.0),
    # Lot 273 – Mercedes M176 4.0 V8 biturbo (3 982 cm³, S 560 / Maybach) : 83 × 92 (Wikipedia, Auto Bild, australiancar.reviews)
    ("Maybach", "S560-Maybach-4.0-V8-TT"): (83.0, 92.0),
    # Lot 274 – Great Wall GW4D20 2.0 diesel (1 996 cm³) : 83,1 × 92 (mymotorlist, manuel GW4D20 todomecanica)
    ("Great Wall", "GW4D20-2.0D-143ch"): (83.1, 92.0),
    # Lot 275 – Great Wall GW4C20 2.0 GDIT (1 967 cm³) : 82,5 × 92 (avtotachki, carsart Poer 2.0 GDIT)
    ("Haval", "GW4C20S 2.0T Sport"): (82.5, 92.0),
    # Lot 276 – FAW Hongqi CA4GC18TD 1.8T (1 796 cm³) : 82,5 × 84,1 (automoli Hongqi H5 CA4GC18TD-11 ; une autre fiche donne 84 × 90,
    #           incompatible avec 1 796 cm³ — à confirmer)
    ("Hongqi", "CA4GC18TD-32"): (82.5, 84.1),
    # Lot 277 – GM Small Gasoline Engine L3A 1.5 (1 490 cm³, Volt II) : 74 × 86,6 (Wikipedia « GM small gasoline engine », mymotorlist)
    ("Chevrolet", "VOLTEC-1.5-151ch"): (74.0, 86.6),
    # Lot 278 – Chery ACTECO SQRE4G16 1.6 (1 598 cm³, 126 ch) : 77 × 85,8 (fiche fabricant ACTECO E4G16C ; auto-data F4J16)
    ("Chery", "ACTECO_1.6L"): (77.0, 85.8),
    # Lot 279 – Geely JLE-4G18TDB 1.8T (1 799 cm³) : 82,5 × 84,2 — cote publiée pour la 1re génération JLE-4G18TD (mymotorlist),
    #           la TDB étant sa 2e génération de même cylindrée (à confirmer)
    ("Geely", "JLE-4G18TDB"): (82.5, 84.2),
    # Lot 280 – Lincoln KB V12 L-head 447,9 ci (7,3 l, 150 ch) : course 4,5 in = 114,3 ; alésage publié arrondi « 3,3 in » (conceptcarz) —
    #           3 1/4 in = 82,55 retenu car seul cohérent avec 447,9 ci (à confirmer)
    ("Lincoln", "LINCOLN-V12-7.3-152ch"): (82.55, 114.3),
    # Lot 281 – Fiat/Lancia Twin Cam 1,3 l (1 297 cm³, Lancia Beta 1300) : 76 × 71,5 (Wikipedia « Fiat Twin Cam engine », motor-car.net)
    ("Lancia", "FTC-1.3-75ch"): (76.0, 71.5),
    ("Lancia", "FTC-1.3-78ch"): (76.0, 71.5),
    ("Lancia", "FTC-1.3-82ch"): (76.0, 71.5),
    # Lot 282 – Tata 3.0 DICOR / 4SP TC (2 956 cm³) : 97 × 100 (homologation Tata Motors aggregate.tatamotors.com, 4SP TC73)
    ("Tata", "TATA-DICOR-3.0-85ch"): (97.0, 100.0),
    ("Tata", "TATA-DICOR-3.0-116ch"): (97.0, 100.0),
    # Lot 283 – Fiat 1.3 Multijet « Quadrajet » (1 248 cm³, Tata Indica Vista) : 69,6 × 82 (Wikipedia « Fiat JTD engine », carbaze)
    ("Tata", "Vista-1.3D"): (69.6, 82.0),
    # Lot 284 – Tata 1.4 DICOR (1 396 cm³) : bloc 475 de l'Indica, 75 × 79,5 (auto-data Indica 1.4 D ; forum Team-BHP « même bloc 475 ») — à confirmer
    ("Tata", "TATA-DICOR-1.4-70ch"): (75.0, 79.5),
    # Lot 285 – Mahindra 2.5 diesel NEF (2 498 cm³, Pik-Up) : 94 × 90 (carexpert.com.au) ; Bolero 2.5 / m2DiCR rattachés à la même famille 2.5 — à confirmer
    ("Mahindra", "Bolero-2.5-TDI"): (94.0, 90.0),
    ("Mahindra", "MAH-M2DICR-2.5D-63ch"): (94.0, 90.0),
    # Lot 286 – Land Rover 3.0 TDV6 306DT (2 993 cm³, 245 ch) : 84 × 90 (ultimatespecs, cars-data, avtotachki)
    ("Range Rover", "RangeRover-3.0-TDI"): (84.0, 90.0),
    # Lot 287 – GM SGE LV7 1.4 (1 399 cm³, VinFast Fadil) : 74 × 81,3 (Wikipedia « VinFast Fadil » : moteur LV7 ; « GM small gasoline engine »)
    ("VinFast", "VinFast-Fadil-1.4"): (74.0, 81.3),
    # Lot 288 – SGMW L2B / LAR 1.5 (1 485 cm³) : 74,7 × 84,7 (mymotorlist L2B, drom.ru LAR Wuling Hongguang)
    ("SGMW", "SGMW-L2B-1.5-107ch"): (74.7, 84.7),
    ("Wuling", "Wuling-Hongguang-1.5"): (74.7, 84.7),
    # Lot 289 – SGMW LL5 1.5T (1 451 cm³, Wuling Hongguang S3) : 73,8 × 84,7 (tableau des moteurs SGM(W), mjs.home.xs4all.nl)
    ("Wuling", "Wuling-Hongguang-S-1.5T"): (73.8, 84.7),
    # Lot 290 – Holden Starfire 1.9 (1 892 cm³) : 6 cyl. 173 ci (3,5 × 3 in) amputé de deux cylindres → 88,9 × 76,2
    #           (Wikipedia « Holden straight-six motor » ; Unique Cars and Parts, table HK–WB) ; une fiche Torana UC indique 93 × 69,8 — à confirmer
    ("Holden", "HOLDEN-STARFIRE-1.9-78ch"): (88.9, 76.2),
}


def cylindree_cm3(alesage, course, cylindres):
    return math.pi / 4 * alesage ** 2 * course * cylindres / 1000


def cotes_pour(motoriste, code, cylindree_l, cylindres, carburant=""):
    """(alésage, course, taux_compression, famille) ou None."""
    for (m, c), v in COTES.items():
        if m.casefold() == (motoriste or "").casefold() and c.casefold() == (code or "").casefold():
            return (v[0], v[1], v[2] if len(v) > 2 else None, "fiche")
    if not cylindree_l or not cylindres:
        return None
    marque = (motoriste or "").strip().casefold()
    texte = (code or "").upper().replace("_", "-")
    carb = (carburant or "")[:3].upper()
    cible = float(cylindree_l) * 1000
    meilleure = None
    for groupe, motif, rcarb, rcyl, d, c, famille in REGLES:
        if marque not in groupe or (rcyl and rcyl != cylindres) or (rcarb and carb and rcarb != carb):
            continue
        if not motif.search(texte):
            continue
        ecart = abs(cylindree_cm3(d, c, cylindres) - cible)
        if ecart <= max(60, cible * 0.025) and (meilleure is None or ecart < meilleure[0]):
            meilleure = (ecart, (d, c, None, famille))
    return meilleure[1] if meilleure else None


# ---------------------------------------------------------------------------
# Hors périmètre : moteurs pour lesquels aucune cote constructeur n'est publiée de façon fiable.
# Ils ne reçoivent AUCUNE valeur (rien n'est inventé) ; ils sont seulement exclus du décompte
# « cotes manquantes » pour que celui-ci ne mesure que les moteurs de série documentables.
# Un moteur présent dans COTES reste toujours couvert, même s'il correspond à un critère ci-dessous.
# ---------------------------------------------------------------------------
# « 8C » seul désigne aussi l'Alfa Romeo 8C (8 cylindres) : le 8C rotatif Mazda est codé « R-8C-… »
_HP_ROTATIF = re.compile(r"ROTARY|RENESIS|KKM|(^|-)R?(10A|12A|13A|13B|20B|26B)(-|$)|(^|-)R-8C(-|$)")
_HP_COURSE = re.compile(
    r"(^|-)(F1|NASCAR|WRC|DTM|GT3|GT4|GT500|GTE|GT1|LMP\d?|LMH|DPI|TCR|WTCC|BTCC|STW|INDY|CANAM|"
    r"RALLY1?|R5|R4|R2|S1600|S2000|KIT|COURSE|DAKAR|RAID|PISTES|ITC|G5|LC1|LC2|SPEED8|AMR1|VULCAN|"
    r"S7R|PP|GA|DKR|RA|RA302E|NGTC|XP20|HYPERCAR|LM|GT)(-|$)|^R-"
)
_HP_PREPARATEURS = {
    "cosworth", "judd", "hwa", "dallara", "menard", "mountune", "powertec", "ruf", "9ff",
    "brabus", "gemballa", "callaway", "peugeot sport", "citroën racing",
    # motoristes / constructeurs de compétition et hypercars confidentielles (cotes non publiées)
    "offenhauser", "gibson", "zytek", "aer", "osella", "gordini", "brabham", "radical", "ginetta",
    "koenigsegg", "ssc", "hennessey", "rezvani", "mazzanti", "spania gta", "czinger", "vector", "saleen",
}
# Prototypes Le Mans / IMSA / F1 nommés sans les mots-clés génériques ci-dessus
_HP_PROTOTYPES = re.compile(
    r"^(AUDI-R(8|10|15|18)-|ACURA-AR\d|VRX30A|TOY-R(36V|V10|VX)|LEXUS-RI4A|GENESIS-V8-3\.2TT|LAMBO-V8-3\.8TT-HYB|"
    r"CAD-V8-5\.5-HYB|CAD-NORTHSTAR-4\.0TT|CHV-C6R|BMW-P(48|58|63|65)-|ALP-V6-|ALP-V8-3\.0|ALP-GIBSON|"
    r"9X8|MHP8|BDT-E|CAT-FORD|FORD-CJ-|ROUSH-|AMG-ONE|PAGANI-M297-6\.0-R|LOTEC-|LOTUS-XHYBRID|"
    r"V6-3\.0TT-33|COSWORTH-|OLDS-V8-4\.4-300|BRABHAM-|JUDD-|MG-V64V-3\.0-RALLYE|CIT-DS-2\.2-RALLYE|"
    r"MZ-MX5CUP|SUZUKI-1\.3-(175|185|230)ch|VAZ-SAMARA-T3|353-SPORT|ROVER-V8-4\.5-TUSCAN|ROVER-TURBINE|"
    r"DUESENBERG-L8-1\.5C|FIAT-805-L8-2\.0C|AAC-L8-1\.5|BALLOT-2\.0-DOHC|BALLOT-L8-(3\.0|4\.9)|"
    r"RENAULT-C1J-1\.4T-B|AUDI-RSQ|ALP-CLEON-1\.8-G4|ALP-GORDINI-1\.0)"
)
HORS_PERIMETRE_LIBELLES = {
    "rotatif": "moteur rotatif (Wankel) : pas d'alésage × course",
    "preparateur": "préparateur / motoriste de compétition : cotes non publiées",
    "course": "moteur de compétition ou prototype : cotes non publiées",
    "ancien": "moteur ancien (< 10 ch/l, avant ~1920) : cotes rarement documentées",
}


def hors_perimetre(motoriste, code, cylindree_l=None, cylindres=None, carburant="", puissance_ch=None):
    """Code de la raison d'exclusion (clé de HORS_PERIMETRE_LIBELLES) ou None."""
    texte = (code or "").upper().replace("_", "-")
    if _HP_ROTATIF.search(texte):
        # Wankel à cotes de référence connues (R, e, b : data/wankel.py) : couvert, pas hors périmètre
        from .wankel import wankel_pour
        return None if wankel_pour(motoriste, code) else "rotatif"
    if (motoriste or "").strip().casefold() in _HP_PREPARATEURS:
        return "preparateur"
    if _HP_COURSE.search(texte) or _HP_PROTOTYPES.search(texte):
        return "course"
    carb = (carburant or "")[:3].upper()
    try:
        if carb == "ESS" and cylindree_l and puissance_ch and float(puissance_ch) / float(cylindree_l) < 10:
            return "ancien"
    except (TypeError, ValueError, ZeroDivisionError):
        pass
    return None
