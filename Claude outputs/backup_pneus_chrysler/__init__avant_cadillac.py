"""Référentiels pneus : un fichier par origine (michelin.py, pirelli.py, europeens.py, us.py, autres.py)
complétés par les relevés par dimension (releves.py) et les tailles des relevés de prix (prix.py) ;
les pneus Michelin et Pirelli homologués Porsche (porsche_michelin.py, porsche_pirelli.py), Ferrari (ferrari.py) et groupe Volkswagen – Audi, VW, SEAT, Cupra, Skoda (vag.py), Lamborghini et Bentley (lamborghini_bentley.py), listes officielles MINI (mini.py) et BMW (bmw.py), monte d'origine sourcée Abarth, Peugeot, Renault, Mercedes, Cupra, BYD, Toyota et Chrysler (abarth.py, peugeot.py, renault.py, mercedes.py, cupra.py, byd.py, toyota.py, chrysler.py), liste officielle Tesla (tesla.py) passent en premier (modèles indiqués), précédés des pneus ZR « (Y) » > 300 km/h (zr.py). Les doublons entre sources sont fusionnés."""


def tous_les_pneus():
    from .autres import pneus_autres
    from .europeens import pneus_europeens
    from .ferrari import pneus_ferrari
    from .lamborghini_bentley import pneus_lamborghini_bentley
    from .michelin import pneus_michelin
    from .pirelli import pneus_pirelli
    from .porsche_michelin import pneus_porsche
    from .porsche_pirelli import pneus_porsche_pirelli
    from .prix import pneus_prix
    from .releves import pneus_releves
    from .us import pneus_us
    from .vag import pneus_vag
    from .mini import pneus_mini
    from .bmw import pneus_bmw
    from .abarth import pneus_abarth
    from .peugeot import pneus_peugeot
    from .renault import pneus_renault
    from .mercedes import pneus_mercedes
    from .cupra import pneus_cupra
    from .byd import pneus_byd
    from .tesla import pneus_tesla
    from .toyota import pneus_toyota
    from .chrysler import pneus_chrysler
    from .zr import pneus_zr
    zr = pneus_zr()
    # une taille documentée « (Y) » (> 300 km/h) fait passer les « Y » identiques des autres sources en « ZR Y »
    cles_zr = {(d["manufacturier"], d["nom_type"].casefold(), d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"],
                d["indice_charge"]) for d in zr}
    vus, res = set(), []
    for d in (zr + pneus_porsche() + pneus_porsche_pirelli() + pneus_ferrari() + pneus_lamborghini_bentley() + pneus_vag() + pneus_mini() + pneus_bmw() + pneus_abarth() + pneus_peugeot() + pneus_renault() + pneus_mercedes() + pneus_cupra() + pneus_byd() + pneus_tesla() + pneus_toyota() + pneus_chrysler() + pneus_michelin() + pneus_pirelli() + pneus_europeens() + pneus_us() + pneus_autres()
              + pneus_releves() + pneus_prix()):
        if d["indice_vitesse"] == "Y" and (d["manufacturier"], d["nom_type"].casefold(), d["pneus_largeur"],
                                           d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"]) in cles_zr:
            d = {**d, "indice_vitesse": "ZR Y"}
        cle = (d["manufacturier"], d["nom_type"].casefold(), d["pneus_largeur"], d["pneus_hauteur"],
               d["pneus_jante"], d["indice_charge"], d["indice_vitesse"], d["numero_oem"])
        if cle not in vus:
            vus.add(cle)
            res.append(d)
    return res
