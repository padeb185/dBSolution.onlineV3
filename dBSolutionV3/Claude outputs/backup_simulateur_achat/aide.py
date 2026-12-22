# -*- coding: utf-8 -*-
"""Aide des pages générales (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

AIDE = {
    "confidentialite_app": {
        "but": _("Politique de confidentialité de l'application : données traitées, finalités, durées de conservation et vos droits."),
        "etapes": [_("Pour exercer vos droits (accès, rectification, suppression), utilisez le contact indiqué.")],
    },
}
