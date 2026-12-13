"""Référentiel des jantes d'origine (une entrée par génération et par taille de jante)."""
from .origine_vag import JANTES as _VAG
from .origine_vag_2 import JANTES as _VAG_2
from .origine_vag_3 import JANTES as _VAG_3
from .origine_mini import JANTES as _MINI

JANTES_ORIGINE = _VAG + _VAG_2 + _VAG_3 + _MINI
