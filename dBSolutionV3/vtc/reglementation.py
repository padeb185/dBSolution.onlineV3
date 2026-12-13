"""
Documents VTC par pays (pays de la société, core.pays).

Seuls les intitulés des documents sont propres au pays : aucune durée de validité n'est imposée,
la date d'expiration est celle indiquée sur chaque document. « obligatoire » sert à signaler
un document manquant dans les alertes ; « AUTRE » permet tout document libre.

Sources (déc. 2026) :
- FR : livrets VTC des préfectures (carte professionnelle, formation continue, aptitude médicale,
  registre des exploitants REVTC, signalétique, assurance transport de personnes à titre onéreux,
  contrôle technique, garantie financière).
- BE : Région de Bruxelles-Capitale, ordonnance du 9 juin 2022 (certificat de capacité,
  autorisation d'exploiter, vignette d'identification) ; Wallonie et Flandre ont leurs propres licences.
- DE : PBefG § 49 (Mietwagengenehmigung), Fahrerlaubnis zur Fahrgastbeförderung (P-Schein).
- NL : Kiwa Register (vergunning taxivervoer, chauffeurskaart, ondernemerskaart), RDW (blauw kenteken),
  BCT / CDT.
"""
from django.utils.translation import gettext_lazy as _

CHAUFFEUR, VEHICULE, EXPLOITANT = "CHAUFFEUR", "VEHICULE", "EXPLOITANT"

CIBLES = [
    (CHAUFFEUR, _("Chauffeur")),
    (VEHICULE, _("Véhicule")),
    (EXPLOITANT, _("Exploitant (société)")),
]

AUTRE = "AUTRE"

# (code, cible, libellé, obligatoire)
COMMUNS = [
    ("PERMIS", CHAUFFEUR, _("Permis de conduire"), True),
    ("APTITUDE_MEDICALE", CHAUFFEUR, _("Aptitude médicale"), False),
    ("ASSURANCE_VEHICULE", VEHICULE, _("Assurance du véhicule (transport de personnes à titre onéreux)"), True),
    ("CONTROLE_TECHNIQUE", VEHICULE, _("Contrôle technique"), False),
    ("IMMATRICULATION", VEHICULE, _("Certificat d'immatriculation"), False),
    ("RC_PRO", EXPLOITANT, _("Assurance responsabilité civile professionnelle"), True),
]

PAR_PAYS = {
    "FR": [
        ("CARTE_VTC", CHAUFFEUR, _("Carte professionnelle de conducteur VTC"), True),
        ("FORMATION_CONTINUE", CHAUFFEUR, _("Attestation de formation continue"), True),
        ("APTITUDE_MEDICALE", CHAUFFEUR, _("Attestation préfectorale d'aptitude médicale"), True),
        ("CONTROLE_TECHNIQUE", VEHICULE, _("Contrôle technique annuel"), True),
        ("SIGNALETIQUE", VEHICULE, _("Signalétique VTC (vignette)"), True),
        ("REGISTRE", EXPLOITANT, _("Inscription au registre des exploitants VTC (REVTC)"), True),
        ("GARANTIE_FINANCIERE", EXPLOITANT, _("Justificatif de garantie financière"), False),
    ],
    "BE": [
        ("CERTIFICAT_CAPACITE", CHAUFFEUR, _("Certificat de capacité de chauffeur"), True),
        ("VIGNETTE", VEHICULE, _("Vignette d'identification du véhicule"), True),
        ("AUTORISATION", EXPLOITANT, _("Autorisation d'exploiter (licence régionale)"), True),
    ],
    "DE": [
        ("P_SCHEIN", CHAUFFEUR, _("Fahrerlaubnis zur Fahrgastbeförderung (P-Schein)"), True),
        ("ZULASSUNG_MIETWAGEN", VEHICULE, _("Zulassungsbescheinigung Teil I (Mietwagen)"), False),
        ("GENEHMIGUNG", EXPLOITANT, _("Genehmigung Mietwagenverkehr (§ 49 PBefG)"), True),
    ],
    "NL": [
        ("CHAUFFEURSKAART", CHAUFFEUR, _("Chauffeurskaart taxi (Kiwa)"), True),
        ("CHAUFFEURSDIPLOMA", CHAUFFEUR, _("Chauffeursdiploma taxi (CBR)"), False),
        ("APTITUDE_MEDICALE", CHAUFFEUR, _("Medische verklaring"), False),
        ("KENTEKEN_TAXI", VEHICULE, _("Kenteken taxi (plaque bleue, RDW)"), True),
        ("REGISTRATIE_RITTEN", VEHICULE, _("Boordcomputer taxi (BCT) / Centrale Database Taxivervoer (CDT)"), False),
        ("VERGUNNING", EXPLOITANT, _("Vergunning voor taxivervoer (Kiwa, P-nummer)"), True),
        ("ONDERNEMERSKAART", EXPLOITANT, _("Ondernemerskaart"), False),
    ],
}

# Pays sans liste propre : intitulés génériques
GENERIQUES = [
    ("LICENCE_CHAUFFEUR", CHAUFFEUR, _("Licence / carte professionnelle du chauffeur"), True),
    ("LICENCE_VEHICULE", VEHICULE, _("Licence / autorisation du véhicule"), False),
    ("LICENCE_EXPLOITANT", EXPLOITANT, _("Licence / autorisation de l'exploitant"), True),
]

AUTRE_DOC = (AUTRE, None, _("Autre document"), False)


def documents_pays(code_pays):
    """Liste ordonnée [(code, cible, libellé, obligatoire)] : communs, remplacés ou complétés par le pays."""
    propres = PAR_PAYS.get((code_pays or "").upper(), GENERIQUES)
    par_code = {d[0]: d for d in COMMUNS}
    for d in propres:
        par_code[d[0]] = d
    ordre = [d[0] for d in propres] + [d[0] for d in COMMUNS if d[0] not in {p[0] for p in propres}]
    return [par_code[c] for c in ordre]


def documents_cible(code_pays, cible):
    return [d for d in documents_pays(code_pays) if d[1] == cible]


def choix_types(code_pays, cible=None):
    """Choix (code, libellé) du champ « type de document » (+ « Autre document »)."""
    docs = documents_pays(code_pays) if cible is None else documents_cible(code_pays, cible)
    return [(d[0], d[2]) for d in docs] + [(AUTRE, AUTRE_DOC[2])]


def libelle_type(code_pays, code):
    for d in documents_pays(code_pays):
        if d[0] == code:
            return d[2]
    for d in COMMUNS + GENERIQUES + [x for v in PAR_PAYS.values() for x in v]:
        if d[0] == code:
            return d[2]
    return AUTRE_DOC[2] if code == AUTRE else code


def obligatoires(code_pays, cible):
    return [d for d in documents_cible(code_pays, cible) if d[3]]


def nom_registre(code_pays):
    """Intitulé du numéro d'inscription de l'exploitant."""
    return {
        "FR": _("N° d'inscription au registre VTC (REVTC)"),
        "BE": _("N° d'autorisation d'exploiter"),
        "DE": _("Genehmigungsnummer (§ 49 PBefG)"),
        "NL": _("Personenvervoernummer (P-nummer)"),
    }.get((code_pays or "").upper(), _("N° de licence / d'inscription de l'exploitant"))


def dict_cibles():
    return dict(CIBLES)
