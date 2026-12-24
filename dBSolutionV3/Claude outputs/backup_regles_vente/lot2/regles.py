"""
Règles de vente d'un véhicule d'occasion, par pays (et par Région en Belgique) : aide-mémoire affiché dans la
vente et alertes sur les documents à remettre (Car-Pass, contrôle technique…).

    regles_vente("BE", vente)   ->  {"pays", "titre", "region", "regles": [...], "sources": [...]}
    alertes_regles(vente, "BE") ->  [("attention" | "info", message), ...]   (jamais bloquant)
    autres_pays("BE")           ->  règles des autres pays documentés

Le pays est celui de la société qui vend (pays d'immatriculation du véhicule). En Belgique, la Région qui compte
pour le contrôle technique « occasion » est celle de l'ACHETEUR : elle est déduite du code postal de son adresse.

Sources lues le 24 décembre 2026 (liens dans SOURCES) : Touring, Vlaanderen.be, be.brussels, belgium.be,
Wikifin, service-public.gouv.fr, economie.gouv.fr (DGCCRF), ADAC, RDW, ANWB, guichet.public.lu.
⚠ Aide-mémoire, pas un avis juridique : les règles changent (Flandre : 1er janvier 2027) ; à vérifier auprès de
l'administration compétente avant une vente.
"""
import re
from datetime import date

from django.utils.translation import gettext_lazy as _

FLANDRE, WALLONIE, BRUXELLES = "VLG", "WAL", "BRU"
REGIONS = {FLANDRE: _("Région flamande"), WALLONIE: _("Région wallonne"), BRUXELLES: _("Région de Bruxelles-Capitale")}

# Flandre : fin du contrôle technique « occasion » obligatoire pour les véhicules déjà immatriculés en Belgique
FIN_CT_OCCASION_FLANDRE = date(2027, 1, 1)

# Codes postaux belges par Région (plages par province)
_PLAGES = (
    (1000, 1299, BRUXELLES),
    (1300, 1499, WALLONIE),     # Brabant wallon
    (1500, 3999, FLANDRE),      # Brabant flamand, Anvers, Limbourg
    (4000, 7999, WALLONIE),     # Liège, Namur, Hainaut, Luxembourg
    (8000, 9999, FLANDRE),      # Flandre occidentale, Flandre orientale
)


def region_belge(code_postal):
    """Région d'un code postal belge (VLG, WAL, BRU) ou None."""
    try:
        cp = int(str(code_postal).strip())
    except (TypeError, ValueError):
        return None
    for debut, fin, region in _PLAGES:
        if debut <= cp <= fin:
            return region
    return None


def region_acheteur(vente):
    """Région belge de l'acheteur, d'après le code postal de son adresse ; None si étranger ou introuvable."""
    if (getattr(vente, "acheteur_pays", "") or "BE").upper() != "BE":
        return None
    codes = re.findall(r"(?<!\d)(\d{4})(?!\d)", getattr(vente, "acheteur_adresse", "") or "")
    for code in reversed(codes):                    # le code postal suit la rue : on part de la fin
        region = region_belge(code)
        if region:
            return region
    return None


SOURCES = {
    "touring_carpass": ("Touring – Car-Pass et contrôle technique occasion 2026-2027", "https://www.touring.be/fr/node/6162"),
    "touring_immat": ("Touring – Immatriculer une voiture d'occasion", "https://www.touring.be/fr/node/6163"),
    "vlaanderen": ("Vlaanderen.be – Tweedehandskeuring",
                   "https://www.vlaanderen.be/technische-keuring-van-voertuigen/keuring-van-tweedehandsvoertuigen-bij-verkoop-tweedehandskeuring"),
    "brussels": ("be.brussels – Contrôle technique", "https://be.brussels/fr/transport-mobilite/permis-de-conduire-et-immatriculation/controle-technique"),
    "belgium": ("belgium.be – Acheter un véhicule d'occasion",
                "https://www.belgium.be/fr/mobilite/vehicules/acheter_ou_vendre_un_vehicule/acheter_d_occasion"),
    "wikifin": ("Wikifin – Achat d'une voiture d'occasion",
                "https://www.wikifin.be/fr/budget-payer-emprunter-et-assurer/achat-et-financement-dune-voiture/les-choix-faire-lors-de-2"),
    "service_public": ("service-public.gouv.fr – Vendre ou donner son véhicule", "https://www.service-public.gouv.fr/particuliers/vosdroits/F12004"),
    "dgccrf": ("DGCCRF – Achat d'un véhicule d'occasion : obligations du vendeur", "https://www.economie.gouv.fr/node/22173"),
    "adac_maengel": ("ADAC – Gewährleistung und Sachmängelhaftung",
                     "https://www.adac.de/rund-ums-fahrzeug/auto-kaufen-verkaufen/gebrauchtwagenkauf/fahrzeugmaengel/"),
    "adac_vertrag": ("ADAC – Kaufvertrag", "https://www.adac.de/rund-ums-fahrzeug/auto-kaufen-verkaufen/gebrauchtwagenkauf/kfz-kaufvertrag/"),
    "rdw": ("RDW – Een voertuig verkopen", "https://www.rdw.nl/kopen-of-verkopen/een-voertuig-verkopen"),
    "anwb": ("ANWB – Overdracht en vrijwaringsbewijs", "https://www.anwb.nl/auto/verkopen/overdracht"),
    "guichet_vente": ("guichet.lu – Vendre un véhicule immatriculé au Luxembourg",
                      "https://guichet.public.lu/fr/citoyens/transport/transports-individuels/vehicule-motorise/vendre-retirer-vehicule/vendre-vehicule-luxembourg.html"),
    "guichet_achat": ("guichet.lu – Achat d'un véhicule d'occasion immatriculé au Luxembourg",
                      "https://guichet.public.lu/fr/citoyens/transport/transports-individuels/vehicule-motorise/immatriculer-vehicule/acheter-vehicule-luxembourg.html"),
}


def _r(titre, texte, sources, region=None):
    return {"titre": titre, "texte": texte, "sources": sources, "region": region}


REGLES = {
    "BE": (_("Belgique"), [
        _r(_("Car-Pass (fédéral)"),
           _("Vente d'une voiture ou d'une camionnette d'occasion immatriculée en Belgique : le vendeur remet à "
             "l'acheteur un Car-Pass valide, daté de deux mois au plus le jour de la vente. L'obligation ne joue pas "
             "quand l'acheteur est un professionnel du secteur automobile."),
           ["touring_carpass"]),
        _r(_("Contrôle technique « occasion » – jusqu'au 31 décembre 2026"),
           _("Pour une vente en Belgique à un particulier, le contrôle technique « occasion » est obligatoire dans "
             "les trois Régions. Après un contrôle favorable, le vendeur reçoit le certificat de visite, le rapport "
             "occasion, le Car-Pass et la demande d'immatriculation ; le Car-Pass et la demande d'immatriculation "
             "valent deux mois au maximum."),
           ["touring_carpass", "wikifin"]),
        _r(_("Région flamande – à partir du 1er janvier 2027"),
           _("Le contrôle « occasion » n'est plus obligatoire pour un véhicule déjà immatriculé en Belgique et "
             "immatriculé au nom d'un acheteur qui réside (ou a son siège) en Flandre. C'est le domicile de "
             "l'acheteur qui compte, pas celui du vendeur. Il reste obligatoire pour les véhicules importés ; un "
             "contrôle volontaire avant la vente reste possible (contrôle périodique anticipé). Le Car-Pass reste "
             "obligatoire."),
           ["vlaanderen", "touring_immat"], FLANDRE),
        _r(_("Région wallonne"),
           _("Acheteur domicilié en Wallonie : le contrôle technique « occasion » reste obligatoire avant "
             "l'immatriculation à son nom, y compris après le 1er janvier 2027."),
           ["touring_immat"], WALLONIE),
        _r(_("Région de Bruxelles-Capitale"),
           _("Acheteur domicilié à Bruxelles : le contrôle technique « occasion » reste obligatoire avant "
             "l'immatriculation à son nom, y compris après le 1er janvier 2027. Vérifiez aussi que le véhicule est "
             "admis dans la zone de basses émissions (LEZ) si l'acheteur compte y circuler."),
           ["touring_immat", "brussels"], BRUXELLES),
        _r(_("Documents à remettre à l'acheteur"),
           _("Facture, demande d'immatriculation (formulaire rose) portant l'attestation du contrôle technique, "
             "certificat de visite, rapport occasion et Car-Pass. L'acheteur doit introduire sa demande "
             "d'immatriculation dans les deux mois."),
           ["belgium", "wikifin"]),
    ]),
    "FR": (_("France"), [
        _r(_("Contrôle technique"),
           _("Voiture particulière, camionnette ou camping-car (3,5 t au plus) de plus de 4 ans vendu à un "
             "particulier : le contrôle technique doit dater de moins de 6 mois. Il n'est pas exigé pour un véhicule "
             "de moins de 4 ans, ni pour une vente à un professionnel de l'automobile. Le procès-verbal se remet "
             "avant la conclusion de la vente."),
           ["service_public", "dgccrf"]),
        _r(_("Certificat de situation administrative"),
           _("À fournir obligatoirement à l'acheteur, daté de moins de 15 jours (absence de gage et d'opposition)."),
           ["service_public"]),
        _r(_("Certificat et déclaration de cession"),
           _("Certificat de cession (Cerfa 15776) rempli et signé avec l'acheteur le jour de la vente ; déclaration "
             "de cession à faire dans les 15 jours. Certificat d'immatriculation barré, daté et signé, remis à "
             "l'acheteur."),
           ["service_public", "dgccrf"]),
    ]),
    "DE": (_("Allemagne"), [
        _r(_("Garantie légale (Sachmängelhaftung)"),
           _("Deux ans par défaut. Un vendeur professionnel peut la ramener à un an pour un véhicule d'occasion "
             "vendu à un particulier, mais ne peut pas l'exclure. Le professionnel doit signaler de lui-même les "
             "dommages d'accident."),
           ["adac_maengel"]),
        _r(_("Documents et déclaration de vente"),
           _("Zulassungsbescheinigung Teil I et Teil II : l'ADAC conseille de ne remettre la Teil II qu'après "
             "paiement complet. Déclaration de vente à envoyer au service d'immatriculation et à l'assureur."),
           ["adac_vertrag"]),
    ]),
    "NL": (_("Pays-Bas"), [
        _r(_("Transfert d'immatriculation (tenaamstelling)"),
           _("Le vendeur doit disposer de la kentekencard et du code de tenaamstelling complet. Une fois le "
             "véhicule mis au nom de l'acheteur, le vendeur reçoit le vrijwaringsbewijs, seule preuve reconnue "
             "qu'il n'est plus tenu des obligations du titulaire (APK, assurance, taxe, amendes). Un garage "
             "reconnu par la RDW effectue lui-même le transfert."),
           ["rdw", "anwb"]),
    ]),
    "LU": (_("Luxembourg"), [
        _r(_("Document-facture"),
           _("Un document-facture (ou contrat de vente) identifiant le véhicule est indispensable ; l'acheteur en a "
             "besoin pour immatriculer le véhicule."),
           ["guichet_vente"]),
        _r(_("Certificat d'immatriculation et plaques"),
           _("À la cession, la validité du certificat d'immatriculation expire de plein droit ; le vendeur le remet à "
             "la SNCA dans les 5 jours ouvrables et retire les plaques d'immatriculation."),
           ["guichet_vente", "guichet_achat"]),
    ]),
}


def _presenter(pays, region=None):
    titre, regles = REGLES[pays]
    lignes = []
    for r in regles:
        lignes.append({
            "titre": r["titre"], "texte": r["texte"],
            "region": REGIONS.get(r["region"]), "concerne": region is not None and r["region"] == region,
            "sources": [{"libelle": SOURCES[s][0], "url": SOURCES[s][1]} for s in r["sources"]],
        })
    return {"pays": pays, "titre": titre, "regles": lignes}


def regles_vente(pays, vente=None):
    """Règles du pays de la société ; None si le pays n'est pas documenté."""
    pays = (pays or "").upper()
    if pays not in REGLES:
        return None
    region = region_acheteur(vente) if (pays == "BE" and vente is not None) else None
    fiche = _presenter(pays, region)
    fiche["region"] = REGIONS.get(region)
    return fiche


def autres_pays(pays):
    pays = (pays or "").upper()
    return [_presenter(p) for p in REGLES if p != pays]


def _annees(depuis, jusque):
    if not depuis or not jusque:
        return None
    return jusque.year - depuis.year - ((jusque.month, jusque.day) < (depuis.month, depuis.day))


def alertes_regles(vente, pays):
    """Alertes sur les documents exigés par le pays de la société (niveaux « attention » et « info »)."""
    A = []
    pays = (pays or "").upper()
    particulier = getattr(vente, "type_acheteur", "") == "PARTICULIER"
    jour = getattr(vente, "date_vente", None) or date.today()
    acheteur_pays = (getattr(vente, "acheteur_pays", "") or pays).upper()
    ex = getattr(vente, "exemplaire", None)

    if pays == "BE" and acheteur_pays == "BE":
        if particulier and not vente.doc_car_pass:
            A.append(("attention", _("Car-Pass non coché : il est obligatoire pour une vente à un particulier et doit "
                                     "dater de deux mois au plus.")))
        if not particulier and not vente.doc_car_pass:
            A.append(("info", _("Car-Pass : obligatoire sauf si l'acheteur est un professionnel du secteur automobile.")))
        if particulier and not vente.doc_controle_technique:
            region = region_acheteur(vente)
            if jour < FIN_CT_OCCASION_FLANDRE:
                A.append(("attention", _("Contrôle technique « occasion » non coché : il est obligatoire pour une "
                                         "vente en Belgique jusqu'au 31 décembre 2026.")))
            elif region == FLANDRE:
                A.append(("info", _("Acheteur en Région flamande : depuis le 1er janvier 2027, le contrôle « occasion » "
                                    "n'est plus obligatoire pour un véhicule déjà immatriculé en Belgique (il le "
                                    "reste pour un véhicule importé).")))
            elif region in (WALLONIE, BRUXELLES):
                A.append(("attention", _("Contrôle technique « occasion » non coché : il reste obligatoire pour un "
                                         "acheteur domicilié en %(region)s.") % {"region": REGIONS[region]}))
            else:
                A.append(("attention", _("Contrôle technique « occasion » non coché : il reste obligatoire si "
                                         "l'acheteur réside en Wallonie ou à Bruxelles (code postal de l'acheteur "
                                         "non reconnu).")))
    elif pays == "FR" and acheteur_pays == "FR":
        age = _annees(getattr(ex, "date_mise_en_circulation", None), jour)
        if particulier and not vente.doc_controle_technique and (age is None or age >= 4):
            A.append(("attention", _("Contrôle technique non coché : pour un véhicule de plus de 4 ans vendu à un "
                                     "particulier, il doit dater de moins de 6 mois.")))
        A.append(("info", _("France : certificat de situation administrative de moins de 15 jours à remettre, et "
                            "déclaration de cession à faire dans les 15 jours.")))
    elif pays == "LU":
        A.append(("info", _("Luxembourg : certificat d'immatriculation à remettre à la SNCA dans les 5 jours "
                            "ouvrables après la cession ; retirez les plaques.")))
    return A
