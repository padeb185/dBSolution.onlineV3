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
]
REGLES = [(groupe, re.compile(motif), carb, cyl, d, c, famille) for groupe, motif, carb, cyl, d, c, famille in R]

COTES = {
    # ("Volkswagen", "EA888-2.0TSI-245ch"): (82.5, 92.8, 9.3),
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
        if ecart <= max(55, cible * 0.025) and (meilleure is None or ecart < meilleure[0]):
            meilleure = (ecart, (d, c, None, famille))
    return meilleure[1] if meilleure else None
