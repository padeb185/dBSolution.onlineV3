"""Référentiel des jantes d'origine (une entrée par génération et par taille de jante)."""
from .origine_vag import JANTES as _VAG
from .origine_vag_2 import JANTES as _VAG_2
from .origine_vag_3 import JANTES as _VAG_3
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

JANTES_ORIGINE = _VAG + _VAG_2 + _VAG_3 + _MINI + _PEUGEOT + _RENAULT + _CITROEN + _BMW + _BMW_2 + _BMW_3 + _MERCEDES + _MERCEDES_2 + _MERCEDES_3 + _MERCEDES_4 + _MERCEDES_5 + _AMG + _AMG_2 + _AMG_3 + _FORD + _FORD_2 + _OPEL + _OPEL_2 + _OPEL_3 + _FORD_US
