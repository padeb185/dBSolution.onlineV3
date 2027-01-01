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
        ("308", "T9", "2", "GT 1.2 PureTech 130", 125, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/308/2generation-facelift/313815/"),
        ("308", "T9", "2", "GT 1.5 BlueHDi 130", 120, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/308/2generation-facelift/313819/"),
        ("5008", "P87", "1", "2.0 BlueHDi 150", 118, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/5008/2generation/283023/"),
        ("Partner", "K9", "2", "1.5 BlueHDi 100", 136, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/partner/3generation-facelift/336730/"),
        ("Partner", "K9", "2", "1.5 BlueHDi 130", 141, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/partner/3generation-facelift/336737/"),
        ("Rifter", "K9", "2", "1.5 BlueHDi 130", 151, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/rifter/1generation-facelift/333882/"),
        ("Traveller", "K0", "2", "2.0 BlueHDi 180", 192, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/traveller/1generation-facelift/334846/"),
        ("807", "EB", "1", "2.0 HDi 163", 155, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/807/1generation-facelift/223910/"),
        ("4008", "4008", "1", "1.6 HDi 115", 129, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/4008/1generation/232562/"),
        ("4008", "4008", "1", "1.8 HDi 150", 147, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/4008/1generation/232563/"),
        ("Boxer", "250", "2", "2.2 BlueHDi 180", 213, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/boxer/2generation-facelift-2/337987/"),
    ],
    "Renault": [
        ("Mégane", "BA", "1", "1.4 75", 180, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/megane/i/983959/"),
        ("Mégane", "BA", "1", "1.6 90", 172, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/megane/i/983962/"),
        ("Mégane", "BA", "1", "1.9 D 65", 179, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/megane/i/984746/"),
        ("Mégane", "BA", "1", "1.9 dTi 100", 139, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/megane/i/983968/"),
        ("Twingo", "C06", "1", "1.2 60", 143, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/twingo/i/255517/"),
        ("Twingo", "CN0", "1", "1.5 dCi 65", 113, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/twingo/ii/223351/"),
        ("Twingo", "CN0", "1", "1.5 dCi 75", 94, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/twingo/ii/226162/"),
        ("Twingo", "CN0", "1", "1.5 dCi 85", 104, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/twingo/ii/218742/"),
        ("Kangoo", "KC", "1", "1.9 D 55", 168, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/kangoo/i/985603/"),
        ("Mégane", "B9A", "1", "1.5 dCi 90", 95, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/megane/iv/251507/"),
        ("Fluence", "L38", "1", "1.6 16v 110", 157, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/fluence/1generation/224354/"),
        ("Fluence", "L38", "1", "2.0 16v 140", 182, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/fluence/1generation/224359/"),
        ("Fluence", "L38", "1", "1.5 dCi 90", 115, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/fluence/1generation/224361/"),
        ("Fluence", "L38", "1", "1.5 dCi 110", 120, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/fluence/1generation/232872/"),
        ("Scénic", "JFA", "1", "Hybrid Assist 1.5 dCi 110", 92, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/scenic/iv/269188/"),
        ("Scénic", "JFA", "1", "1.7 Blue dCi 150", 141, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/scenic/iv/293764/"),
        ("Talisman", "L2M", "2", "1.8 TCe 225", 166, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/talisman/1generation-facelift/313341/"),
        ("Talisman", "L2M", "2", "2.0 Blue dCi 200", 146, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/talisman/1generation-facelift/313344/"),
        ("Espace", "RFC", "2", "2.0 Blue dCi 160", 168, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/espace/v-facelift/310536/"),
        ("Espace", "RFC", "2", "2.0 Blue dCi 200", 168, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/espace/v-facelift/310539/"),
        ("Austral", "HCB", "1", "1.3 TCe mhev 140", 139, "WLTP", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/austral/1generation/325914/"),
        ("Clio", "57", "3", "1.9 D 65", 165, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/clio/i-facelift/981364/"),
        ("Laguna", "B56", "1", "1.8 90", 207, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/laguna/i/982919/"),
        ("Laguna", "B56", "1", "2.0 16V 140", 217, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/laguna/i/983416/"),
        ("Laguna", "B56", "1", "2.2 D 83", 190, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/laguna/i/983415/"),
        ("Laguna", "B56", "1", "2.2 dT 113", 192, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/laguna/i/984378/"),
        ("Latitude", "L70", "1", "2.0 dCi 175", 170, "NEDC", "https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/latitude/1generation/226301/"),
    ],
}
