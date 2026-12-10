"""Variables de gabarit liées au pays du tenant (Societe.pays)."""
from django.utils.functional import SimpleLazyObject


def pays_tenant(request):
    from core.pays import nom_pays, pays_societe, profil_pays

    return {
        "pays_tenant": SimpleLazyObject(lambda: pays_societe()),
        "pays_tenant_nom": SimpleLazyObject(lambda: nom_pays(pays_societe())),
        "profil_pays_tenant": SimpleLazyObject(lambda: profil_pays(pays_societe())),
        # Devise des montants (paie, comptabilité) : € ; £ au Royaume-Uni ; $ aux États-Unis
        "devise_tenant": SimpleLazyObject(lambda: _devise()),
        # Libellés, organismes et échéances de la paie du pays (utilisateurs/paie_pays.py)
        "regles_paie_tenant": SimpleLazyObject(lambda: _regles_paie()),
        # Pneus : charge en livres et dimensions US (pouces) pour les sociétés américaines…
        "imperial_tenant": SimpleLazyObject(lambda: _unites(request)["imperial"]),
        # Indice de vitesse en mph (impérial, ou distances en miles : Royaume-Uni…)
        "mph_tenant": SimpleLazyObject(lambda: _unites(request)["mph"]),
    }


def _devise():
    from core.pays import devise_pays
    return devise_pays()[1]


def _regles_paie():
    from core.pays import pays_societe
    from utilisateurs.paie_pays import regles_paie
    return regles_paie(pays_societe())


def _unites(request):
    """Unités des pneus : préférence de l'utilisateur (Mon compte), sinon pays de la société (États-Unis : impérial)."""
    if not hasattr(request, "_unites_pneus"):
        from core.pays import pays_societe
        from voiture.voiture_pneus.imperial import preferences_affichage
        user = getattr(request, "user", None)
        systeme = getattr(user, "systeme_mesure", "") if getattr(user, "is_authenticated", False) else ""
        distance = {"imperial": "mi", "metrique": "km"}.get(systeme or "", "")
        request._unites_pneus = preferences_affichage(pays_societe(), systeme, distance)
    return request._unites_pneus


def _imperial():
    """Compatibilité : impérial d'après le pays de la société seul."""
    from core.pays import pays_societe
    from voiture.voiture_pneus.imperial import imperial_par_defaut
    return imperial_par_defaut(pays_societe())


def modules_tenant(request):
    """{{ modules.location }} … : modules activés pour la société du tenant (societe/modules.py)."""
    from societe.modules import ModulesActifs

    def charger():
        from dBSolutionV3.middleware.modules_tenant import societe_de
        return ModulesActifs(societe_de(request))

    return {"modules": SimpleLazyObject(charger)}
