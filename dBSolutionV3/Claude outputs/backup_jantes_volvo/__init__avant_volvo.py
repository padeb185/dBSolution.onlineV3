"""Référentiel des jantes d'origine (une entrée par génération et par taille de jante)."""
from .origine_vag import JANTES as _VAG
from .origine_vag_2 import JANTES as _VAG_2
from .origine_vag_3 import JANTES as _VAG_3
from .origine_vag_4 import JANTES as _VAG_4
from .origine_vag_5 import JANTES as _VAG_5
from .origine_vag_6 import JANTES as _VAG_6
from .origine_audi import JANTES as _AUDI
from .origine_audi_2 import JANTES as _AUDI_2
from .origine_audi_3 import JANTES as _AUDI_3
from .origine_audi_4 import JANTES as _AUDI_4
from .origine_audi_s import JANTES as _AUDI_S
from .origine_audi_rs import JANTES as _AUDI_RS
from .origine_skoda_m import JANTES as _SKODA_M
from .origine_skoda_m2 import JANTES as _SKODA_M2
from .origine_seat_m import JANTES as _SEAT_M
from .origine_cupra import JANTES as _CUPRA
from .origine_peugeot_m import JANTES as _PEUGEOT_M
from .origine_peugeot_m2 import JANTES as _PEUGEOT_M2
from .origine_citroen_m import JANTES as _CITROEN_M
from .origine_citroen_m2 import JANTES as _CITROEN_M2
from .origine_renault_m import JANTES as _RENAULT_M
from .origine_renault_m2 import JANTES as _RENAULT_M2
from .origine_manquants_3 import JANTES as _MANQUANTS_3
from .origine_vw_m2 import JANTES as _VW_M2
from .origine_vw_m3 import JANTES as _VW_M3
from .origine_vw_m4 import JANTES as _VW_M4
from .origine_manquants_4 import JANTES as _MANQUANTS_4
from .origine_manquants_5 import JANTES as _MANQUANTS_5
from .origine_manquants_6 import JANTES as _MANQUANTS_6
from .origine_porsche import JANTES as _PORSCHE
from .origine_porsche_gt3 import JANTES as _PORSCHE_GT3
from .origine_dacia import JANTES as _DACIA
from .origine_bmw_m import JANTES as _BMW_M_MANQ
from .origine_bmw_m_manq import JANTES as _BMWM_MANQ
from .origine_mercedes_m import JANTES as _MERCEDES_M
from .origine_ford_m import JANTES as _FORD_M
from .origine_ford_m2 import JANTES as _FORD_M2
from .origine_ford_us_m import JANTES as _FORD_US_M
from .origine_opel_m import JANTES as _OPEL_M
from .origine_mini import JANTES as _MINI
from .origine_peugeot import JANTES as _PEUGEOT
from .origine_renault import JANTES as _RENAULT
from .origine_citroen import JANTES as _CITROEN
from .origine_bmw import JANTES as _BMW
from .origine_bmw_2 import JANTES as _BMW_2
from .origine_bmw_3 import JANTES as _BMW_3
from .origine_mercedes import JANTES as _MERCEDES
from .origine_mercedes_2 import JANTES as _MERCEDES_2
from .origine_mercedes_3 import JANTES as _MERCEDES_3
from .origine_mercedes_4 import JANTES as _MERCEDES_4
from .origine_mercedes_5 import JANTES as _MERCEDES_5
from .origine_amg import JANTES as _AMG
from .origine_amg_2 import JANTES as _AMG_2
from .origine_amg_3 import JANTES as _AMG_3
from .origine_ford import JANTES as _FORD
from .origine_ford_2 import JANTES as _FORD_2
from .origine_opel import JANTES as _OPEL
from .origine_opel_2 import JANTES as _OPEL_2
from .origine_opel_3 import JANTES as _OPEL_3
from .origine_ford_us import JANTES as _FORD_US
from .origine_ford_us_2 import JANTES as _FORD_US_2
from .origine_ford_us_3 import JANTES as _FORD_US_3
from .origine_ford_us_4 import JANTES as _FORD_US_4
from .origine_ford_us_5 import JANTES as _FORD_US_5
from .origine_abarth import JANTES as _ABARTH
from .origine_toyota import JANTES as _TOYOTA
from .origine_alfa_romeo import JANTES as _ALFA_ROMEO
from .origine_hyundai import JANTES as _HYUNDAI

JANTES_ORIGINE = _VAG + _VAG_2 + _VAG_3 + _VAG_4 + _VAG_5 + _VAG_6 + _AUDI + _AUDI_2 + _AUDI_3 + _AUDI_4 + _AUDI_S + _AUDI_RS + _SKODA_M + _SKODA_M2 + _SEAT_M + _CUPRA + _PEUGEOT_M + _PEUGEOT_M2 + _CITROEN_M + _CITROEN_M2 + _RENAULT_M + _RENAULT_M2 + _MANQUANTS_3 + _VW_M2 + _VW_M3 + _VW_M4 + _MANQUANTS_4 + _MANQUANTS_5 + _MANQUANTS_6 + _PORSCHE + _PORSCHE_GT3 + _DACIA + _BMW_M_MANQ + _BMWM_MANQ + _MERCEDES_M + _FORD_M + _FORD_M2 + _FORD_US_M + _OPEL_M + _MINI + _PEUGEOT + _RENAULT + _CITROEN + _BMW + _BMW_2 + _BMW_3 + _MERCEDES + _MERCEDES_2 + _MERCEDES_3 + _MERCEDES_4 + _MERCEDES_5 + _AMG + _AMG_2 + _AMG_3 + _FORD + _FORD_2 + _OPEL + _OPEL_2 + _OPEL_3 + _FORD_US + _FORD_US_2 + _FORD_US_3 + _FORD_US_4 + _FORD_US_5 + _ABARTH + _TOYOTA + _ALFA_ROMEO + _HYUNDAI

from ._arrieres import completer_arrieres  # noqa: E402

COMPLEMENTS_ARRIERE_INUTILISES = completer_arrieres(JANTES_ORIGINE)

from .origine_vauxhall import jantes_vauxhall  # noqa: E402

JANTES_ORIGINE += jantes_vauxhall(JANTES_ORIGINE)
