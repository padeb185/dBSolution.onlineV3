"""
Taux de CO2 (g/km) des variantes lus sur les fiches de l'ADAC (Autokatalog, valeurs du constructeur).

FICHIER GÉNÉRÉ par Claude outputs/co2_adac/ajout_co2.py. Ne remplit que les variantes sans autre source :
les valeurs saisies (co2.py) et celles de la VCA (co2_vca.py) priment.
NEDC (« NEFZ ») jusqu'en 2018 environ, WLTP ensuite. Rien avant 1996 environ : pas de valeur officielle.
Dernier champ : adresse de la fiche.
"""

CO2_ADAC = {
    "Peugeot": [
        ("406", "D8", "1", "1.8 16v 110", 209, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/406/1generation/984725/"),
        ("406", "D8", "1", "2.0 16v 135", 219, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/406/1generation/984489/"),
        ("406", "D8", "1", "2.0 Turbo 147", 237, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/406/1generation/984491/"),
        ("406", "D8", "1", "3.0 V6 190", 260, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/406/1generation/984671/"),
        ("406", "D8", "1", "1.9 TD 90", 181, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/406/1generation/984011/"),
        ("406", "D8", "1", "2.1 TD 110", 186, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/406/1generation/984490/"),
        ("605", "Z6", "2", "2.0 16v 135", 225, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation-facelift/985338/"),
        ("605", "Z6", "2", "2.0 Turbo 147", 246, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation-facelift/983103/"),
        ("605", "Z6", "2", "3.0 V6 190", 260, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation-facelift/981402/"),
        ("605", "Z6", "2", "2.1 TD 110", 185, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation-facelift/981427/"),
        ("605", "Z6", "2", "2.5 TD 129", 205, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation-facelift/983107/"),
    ],
}
