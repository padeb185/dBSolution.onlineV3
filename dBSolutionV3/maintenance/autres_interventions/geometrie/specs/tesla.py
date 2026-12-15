# -*- coding: utf-8 -*-
"""
Tesla — valeurs de géométrie des manuels d'atelier publics (service.tesla.com, pages « Wheel Alignment »),
relues en décembre 2026. Model 3 / Model Y : valeurs « avec lest » (2 sacs de 68 kg sur les sièges avant), procédure
de référence de Tesla. Pincement par roue : positif = pincé (IN), négatif = ouvert (OUT).
"""
from . import Spec, limites, plage, pm

M3_2017 = "https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-F4CC6A2F-D7BE-4F76-ADED-F678050FC618.html"
M3_2024 = "https://service.tesla.com/docs/Model3/ServiceManual/2024/en-us/GUID-0E6A27EF-310C-4287-809B-CAD939F95581.html"
MY_2020 = "https://service.tesla.com/docs/ModelY/ServiceManual/en-us/GUID-F4CC6A2F-D7BE-4F76-ADED-F678050FC618.html"
MY_2025 = "https://service.tesla.com/docs/ModelY/ServiceManual/2025/en-us/GUID-0F747E8A-CCE5-4788-9F14-5008EC8FD846.html"
MS_2012 = "https://service.tesla.com/docs/ModelS/ServiceManual/en-us/GUID-FFAF5AFA-E818-4908-BF16-97F8122F36EB.html"
MS_PALL = "https://service.tesla.com/docs/ModelS/ServiceManual/Palladium/en-us/GUID-6537652C-5A32-4F97-95B9-A624A267EA2C.html"
MX_2015 = "https://service.tesla.com/docs/ModelX/ServiceManual/en-us/GUID-07919565-1729-4E99-84D7-1D1226032FB4.html"
MX_PALL = "https://service.tesla.com/docs/ModelX/ServiceManual/Palladium/en-us/GUID-2CFBF5EC-1987-4452-9165-C16227C37284.html"
CYBER = "https://service.tesla.com/docs/Cybertruck/ServiceManual/en-us/GUID-AD49F177-08D6-4B6E-BE24-4361D52F44C4.html"
AWD_S = r"\d+D\b|Grande Autonomie|Performance"   # transmission intégrale (Dual Motor)
LEST = ("Valeurs avec lest (2 × 68 kg sur les sièges avant) ; sans lest, voir le manuel. "
        "Pas d'angle de poussée publié pour ce modèle.")


def _m3y(phase, source, libelle, carr_av, carr_ar, variantes="", exclure=""):
    nom = "Model 3" if "Model3" in source else "Model Y"
    return Spec("Tesla", nom, nom, source, phase=phase, libelle=libelle,
                variantes=variantes, exclure=exclure, remarques=LEST,
                carrossage_av=pm(carr_av, 0.45), carrossage_ar=pm(carr_ar, 1.00), chasse=pm(5.70, 1.00),
                pincement_av=pm(-0.05, 0.15), pincement_ar=pm(0.20, 0.15),
                ecart_carrossage_av="0.60", ecart_carrossage_ar="0.80", ecart_chasse="1.00",
                ecart_pincement_av="0.10", ecart_pincement_ar="0.10")


SPECS = [
    # Model 3 2017–2023 (suspension à ressorts ; mêmes angles Performance et non-Performance)
    _m3y("1", M3_2017, "avec lest", -0.50, -1.00),
    # Model 3 2024+ « Highland » : carrossage avant spécifique à la Performance
    _m3y("2", M3_2024, "avec lest", -0.50, -1.00, exclure=r"Performance"),
    _m3y("2", M3_2024, "Performance, avec lest", -0.90, -1.00, variantes=r"Performance"),
    # Model Y 2020–2024
    _m3y("1", MY_2020, "avec lest", -0.50, -1.00, exclure=r"Performance"),
    _m3y("1", MY_2020, "Performance, avec lest", -0.80, -1.32, variantes=r"Performance"),
    # Model Y 2025+ « Juniper » (Standard et Premium / Performance)
    _m3y("2", MY_2025, "Standard et Premium, avec lest", -0.50, -1.00, exclure=r"Performance"),
    _m3y("2", MY_2025, "Performance, avec lest", -0.80, -1.32, variantes=r"Performance"),

    # Model S 2012–2021 (phases 1 et 2) : suspension pneumatique ou à ressorts ; pas d'angle de poussée publié
    *[Spec("Tesla", "Model S", "Model S", MS_2012, phase=ph, libelle="suspension pneumatique",
           carrossage_av=pm(-0.75, 0.45), carrossage_ar=pm(-1.75, 1.00), chasse=pm(4.00, 0.50),
           pincement_av=plage(-0.20, 0.10, -0.05), pincement_ar=plage(0.05, 0.35, 0.20),
           ecart_carrossage_av="0.30", ecart_chasse="0.20", ecart_pincement_ar="0.20") for ph in ("1", "2")],
    *[Spec("Tesla", "Model S", "Model S", MS_2012, phase=ph, libelle="suspension à ressorts, propulsion",
           exclure=AWD_S,
           carrossage_av=pm(-0.53, 0.45), carrossage_ar=pm(-1.25, 1.00), chasse=pm(3.70, 0.50),
           pincement_av=plage(-0.13, 0.17, 0.02), pincement_ar=plage(0.04, 0.34, 0.19),
           ecart_carrossage_av="0.30", ecart_chasse="0.20", ecart_pincement_ar="0.20",
           a_verifier=["Limite haute de pincement arrière : 0,34° en décimal, valeur en minutes différente dans le manuel."])
      for ph in ("1", "2")],
    *[Spec("Tesla", "Model S", "Model S", MS_2012, phase=ph, libelle="suspension à ressorts, transmission intégrale",
           variantes=AWD_S,
           carrossage_av=pm(-0.70, 0.45), carrossage_ar=pm(-1.25, 1.00), chasse=pm(3.90, 0.50),
           pincement_av=plage(-0.17, 0.13, -0.02), pincement_ar=plage(0.04, 0.34, 0.19),
           ecart_carrossage_av="0.30", ecart_chasse="0.20", ecart_pincement_ar="0.20",
           a_verifier=["Limite haute de pincement arrière : 0,34° en décimal, valeur en minutes différente dans le manuel."])
      for ph in ("1", "2")],

    # Model S « Palladium » (2021+), sans Track Package
    Spec("Tesla", "Model S", "Model S", MS_PALL, phase="3", libelle="sans Track Package",
         remarques="Track Package : carrossage avant −1,0° (−0,8 à −1,5°), chasse 5,00° ± 0,30° : voir le manuel.",
         carrossage_av=pm(-0.75, 0.45), carrossage_ar=pm(-1.75, 1.00), chasse=pm(4.90, 0.50),
         pincement_av=plage(-0.20, 0.10, -0.05), pincement_ar=plage(0.05, 0.35, 0.20), poussee=limites(0.25),
         ecart_carrossage_av="0.30", ecart_carrossage_ar="0.80", ecart_chasse="0.20",
         ecart_pincement_av="0.10", ecart_pincement_ar="0.20"),

    # Model X 2015–2021 (manuel d'atelier 2015-2020) ; pas d'angle de poussée publié
    Spec("Tesla", "Model X", "Model X", MX_2015, phase="1", libelle="suspension pneumatique",
         carrossage_av=pm(-0.75, 0.45), carrossage_ar=pm(-1.50, 1.00), chasse=pm(4.20, 0.50),
         pincement_av=pm(0.00, 0.15), pincement_ar=pm(0.20, 0.15),
         ecart_carrossage_av="0.20", ecart_chasse="0.20", ecart_pincement_av="0.10", ecart_pincement_ar="0.10"),
    # Model X « Palladium » (2021+)
    Spec("Tesla", "Model X", "Model X", MX_PALL, phase="2",
         carrossage_av=pm(-0.85, 0.35), carrossage_ar=pm(-1.95, 1.00), chasse=pm(4.30, 0.50),
         poussee=limites(0.25),
         ecart_carrossage_av="0.20", ecart_carrossage_ar="0.80", ecart_chasse="0.20",
         ecart_pincement_av="0.10", ecart_pincement_ar="0.10",
         a_verifier=["Pincement nominal non publié depuis la révision de juillet 2026 (limites ± 0,15° par roue)."]),

    # Cybertruck : suspension pneumatique (AWD, Cyberbeast) ou à ressorts (Long Range RWD)
    Spec("Tesla", "Cybertruck", "Cybertruck", CYBER, phase="1", libelle="suspension pneumatique", exclure=r"RWD",
         carrossage_av=pm(-0.50, 0.45), carrossage_ar=pm(-1.00, 1.00), chasse=pm(3.60, 1.00),
         pincement_av=pm(-0.05, 0.10), pincement_ar=pm(0.20, 0.05), poussee=limites(0.25),
         ecart_carrossage_av="0.60", ecart_carrossage_ar="0.80", ecart_chasse="1.00",
         ecart_pincement_av="0.10", ecart_pincement_ar="0.10",
         a_verifier=["Une version de la page indique −0,70° ± 0,45° de carrossage avant (écarts 0,30° / 0,20°) : "
                     "contrôler la révision en vigueur."]),
    Spec("Tesla", "Cybertruck", "Cybertruck", CYBER, phase="1", libelle="suspension à ressorts", variantes=r"RWD",
         carrossage_av=pm(-0.37, 0.45), carrossage_ar=pm(-0.95, 1.00), chasse=pm(3.45, 1.00),
         pincement_av=pm(-0.04, 0.15), pincement_ar=pm(0.19, 0.15), poussee=limites(0.25),
         ecart_carrossage_av="0.60", ecart_carrossage_ar="0.80", ecart_chasse="1.00",
         ecart_pincement_av="0.10", ecart_pincement_ar="0.20"),
]
