"""
État de la licence d'une société à une date donnée.

    libre         facturation non active : aucune limite (tenants existants, internes…)
    essai         période d'essai jusqu'à la date de fin
    active        payée jusqu'à la date de fin
    grace         date de fin dépassée (ou paiement refusé) : accès normal encore `jours_grace` jours
    lecture_seule délai de grâce dépassé : consultation seulement, rien n'est supprimé
    sans_date     facturation active mais aucune date de fin : à payer (pas de blocage)
"""
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Optional

LIBRE, ESSAI, ACTIVE, GRACE, LECTURE_SEULE, SANS_DATE = "libre", "essai", "active", "grace", "lecture_seule", "sans_date"


@dataclass
class EtatLicence:
    code: str
    date_fin: Optional[date] = None
    fin_grace: Optional[date] = None
    jours_restants: Optional[int] = None      # jusqu'à la date de fin (négatif : dépassée)
    paiement_refuse: bool = False
    renouvellement_auto: bool = False

    @property
    def lecture_seule(self):
        return self.code == LECTURE_SEULE

    @property
    def a_payer(self):
        return self.code in (GRACE, LECTURE_SEULE, SANS_DATE) or self.paiement_refuse


def calculer(facturation_active, date_fin, en_essai=False, paiement_refuse=False, renouvellement_auto=False,
             jours_grace=14, aujourd_hui=None):
    aujourd_hui = aujourd_hui or date.today()
    if not facturation_active:
        return EtatLicence(LIBRE, date_fin)
    if date_fin is None:
        return EtatLicence(SANS_DATE, paiement_refuse=paiement_refuse, renouvellement_auto=renouvellement_auto)
    fin_grace = date_fin + timedelta(days=int(jours_grace or 0))
    restants = (date_fin - aujourd_hui).days
    if aujourd_hui <= date_fin:
        code = ESSAI if en_essai else ACTIVE
    elif aujourd_hui <= fin_grace:
        code = GRACE
    else:
        code = LECTURE_SEULE
    return EtatLicence(code, date_fin, fin_grace, restants, paiement_refuse, renouvellement_auto)


def etat_societe(societe, aujourd_hui=None):
    """État de la licence d'une société (objet Societe) ; LIBRE sans licence enregistrée."""
    from .models import StatutPaiementLicence, TarifLicence
    licence = getattr(societe, "licence", None) if getattr(societe, "pk", None) else None
    if licence is None:
        return EtatLicence(LIBRE)
    return calculer(licence.facturation_active, licence.fin(), en_essai=getattr(societe, "on_trial", False),
                    paiement_refuse=licence.statut_paiement == StatutPaiementLicence.ECHEC,
                    renouvellement_auto=licence.renouvellement_auto,
                    jours_grace=TarifLicence.courant().jours_grace, aujourd_hui=aujourd_hui)
