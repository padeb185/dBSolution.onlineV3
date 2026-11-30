"""Référentiels pneus : un fichier par origine (michelin.py, pirelli.py, europeens.py, us.py, autres.py)
complétés par les relevés par dimension (releves.py). Les doublons entre sources sont fusionnés."""


def tous_les_pneus():
    from .autres import pneus_autres
    from .europeens import pneus_europeens
    from .michelin import pneus_michelin
    from .pirelli import pneus_pirelli
    from .releves import pneus_releves
    from .us import pneus_us
    vus, res = set(), []
    for d in (pneus_michelin() + pneus_pirelli() + pneus_europeens() + pneus_us() + pneus_autres()
              + pneus_releves()):
        cle = (d["manufacturier"], d["nom_type"].casefold(), d["pneus_largeur"], d["pneus_hauteur"],
               d["pneus_jante"], d["indice_charge"], d["indice_vitesse"], d["numero_oem"])
        if cle not in vus:
            vus.add(cle)
            res.append(d)
    return res
