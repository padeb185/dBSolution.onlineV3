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

JANTES_ORIGINE = _VAG + _VAG_2 + _VAG_3 + _MINI + _PEUGEOT + _RENAULT + _CITROEN + _BMW + _BMW_2 + _BMW_3 + _MERCEDES + _MERCEDES_2
