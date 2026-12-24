"""
Règles de vente d'un véhicule d'occasion, par pays (et par Région en Belgique) : aide-mémoire affiché dans la
vente et alertes sur les documents à remettre (Car-Pass, contrôle technique…).

    regles_vente("BE", vente)   ->  {"pays", "titre", "region", "regles": [...], "sources": [...]}
    alertes_regles(vente, "BE") ->  [("attention" | "info", message), ...]   (jamais bloquant)
    autres_pays("BE")           ->  règles des autres pays documentés

Le pays retenu est le PAYS D'IMMATRICULATION du véhicule (exemplaire.pays), à défaut celui de la société qui
vend : ce sont les formalités de ce pays qui s'appliquent au transfert. En Belgique, la Région qui compte
pour le contrôle technique « occasion » est celle de l'ACHETEUR : elle est déduite du code postal de son adresse.

Sources lues le 24 décembre 2026 (liens dans SOURCES) : Touring, Vlaanderen.be, be.brussels, belgium.be,
Wikifin, service-public.gouv.fr, economie.gouv.fr (DGCCRF), ADAC, RDW, ANWB, guichet.public.lu, DGT (Espagne),
ACI (Italie), gov.uk, ch.ch / Kanton Zürich / TCS (Suisse), WKO / ÖAMTC (Autriche), gov.pt (Portugal).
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


SOURCES.update({
    "dgt_vente": ("DGT – Notificación de venta", "https://sede.dgt.gob.es/es/vehiculos/notificacion-de-venta/"),
    "dgt_transfert": ("DGT – Cambio de titularidad", "https://sede.dgt.gob.es/es/vehiculos/transferencias-de-vehiculos"),
    "aci": ("ACI – Passaggio di proprietà", "https://aci.gov.it/pratica-auto/passaggio-di-proprieta-informazioni-utili/"),
    "govuk_vente": ("GOV.UK – Tell DVLA you've sold a vehicle", "https://www.gov.uk/sold-bought-vehicle"),
    "govuk_vendeur": ("GOV.UK – Selling a vehicle", "https://www.gov.uk/responsibilities-selling-vehicle"),
    "ch_ch": ("ch.ch – Plaques et permis de circulation", "https://www.ch.ch/de/kennzeichen-hinterlegen/"),
    "zh": ("Kanton Zürich – Fahrzeug wechseln", "https://www.zh.ch/de/mobilitaet/fahrzeuge-kontrollschilder/fahrzeugwechsel.html"),
    "tcs": ("TCS – Auto verkaufen: Unterlagen",
            "https://www.tcs.ch/de/testberichte-ratgeber/ratgeber/fahrzeug-kaufen-verkaufen/autoverkauf-unterlagen.php"),
    "wko": ("WKO – Verkauf von Gebrauchtwagen und Gewährleistung",
            "https://www.wko.at/handel/fahrzeughandel/verkauf-von-gebrauchtwagen-und-gewaehrleistung"),
    "oeamtc": ("ÖAMTC – Autokauf", "https://www.oeamtc.at/thema/autokauf/"),
    "gov_pt": ("gov.pt – Registar um automóvel", "https://www2.gov.pt/pt/servicos/registar-veiculo-automovel-servico-automovel-online"),
})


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
    "ES": (_("Espagne"), [
        _r(_("Notification de vente et changement de titulaire"),
           _("Après la signature du contrat, l'acheteur doit faire le changement de titulaire dans les 30 jours. Le "
             "vendeur a intérêt à notifier la vente à la DGT sans attendre : à partir de la notification, les "
             "sanctions liées au véhicule ne lui sont plus imputées."),
           ["dgt_vente"]),
        _r(_("Véhicule transférable et contrat"),
           _("Le véhicule doit être en situation d'« alta », à jour des impôts locaux et des sanctions qui le "
             "concernent. Contrat signé sur chaque page par les deux parties (ou facture si le vendeur est une "
             "entreprise), avec l'heure de remise du véhicule. L'acheteur justifie l'impôt sur les transmissions "
             "(ITP) avant le changement de titulaire."),
           ["dgt_vente", "dgt_transfert"]),
    ]),
    "IT": (_("Italie"), [
        _r(_("Transfert de propriété (passaggio di proprietà)"),
           _("La signature du vendeur sur l'acte de vente doit être authentifiée ; dans les 60 jours qui suivent, "
             "l'acheteur demande le Documento Unico mis à jour au guichet télématique de l'automobiliste (STA). Si "
             "la signature est authentifiée au STA du PRA, la demande se fait aussitôt."),
           ["aci"]),
    ]),
    "GB": (_("Royaume-Uni"), [
        _r(_("Log book (V5C) et DVLA"),
           _("Le vendeur remet à l'acheteur le volet vert « new keeper » du V5C et déclare la vente à la DVLA "
             "(service en ligne, avec le numéro de référence à 11 chiffres du V5C). Pour une vente à un "
             "professionnel, le log book complet lui est remis."),
           ["govuk_vente", "govuk_vendeur"]),
        _r(_("Taxe du véhicule"),
           _("La taxe n'est pas transférée avec le véhicule : le nouveau détenteur doit le taxer avant de rouler "
             "(ou le déclarer hors route)."),
           ["govuk_vente"]),
    ]),
    "CH": (_("Suisse"), [
        _r(_("Permis de circulation et plaques"),
           _("Le vendeur fait annuler le permis de circulation auprès du service cantonal des automobiles et remet "
             "l'original annulé à l'acheteur. Il garde ses plaques pour un autre véhicule, ou les rend ou les dépose "
             "s'il n'en immatricule pas un autre (délai de 14 jours cité par plusieurs cantons). Les modalités "
             "varient selon le canton."),
           ["zh", "ch_ch", "tcs"]),
        _r(_("Contrat de vente"),
           _("Un contrat écrit est recommandé : données complètes du véhicule, prix, date de remise et défauts "
             "connus."),
           ["tcs"]),
    ]),
    "AT": (_("Autriche"), [
        _r(_("Garantie légale (Gewährleistung)"),
           _("Deux ans à compter de la remise. Pour une vente à un particulier, elle peut être ramenée à un an si la "
             "première immatriculation date de plus d'un an ; elle ne peut être exclue qu'envers un acheteur "
             "professionnel."),
           ["wko"]),
        _r(_("Documents"),
           _("Contrat de vente ou facture, document d'homologation (Typenschein) et rapport § 57a (« Pickerl ») "
             "valide et positif si le véhicule y est soumis : l'acheteur en a besoin pour l'immatriculation. Un "
             "Pickerl valide ne garantit pas l'état du véhicule au jour de la vente."),
           ["oeamtc"]),
    ]),
    "PT": (_("Portugal"), [
        _r(_("Enregistrement de la propriété"),
           _("Le nouveau propriétaire enregistre le véhicule à son nom dans les 60 jours de la vente, en ligne ou "
             "au guichet (Requerimento de Registo Automóvel signé et Documento Único Automóvel) ; passé ce délai, "
             "une amende est due."),
           ["gov_pt"]),
    ]),
}


# ---------------------------------------------------------------------------------------------------
# États-Unis et Canada : les règles relèvent de chaque État / province.
# Subdivision lue sur l'exemplaire : etat_us (États-Unis), region_plaque (Canada).
# Lot 1 (24/12/2026) : Californie, Texas, Floride, New York ; Ontario, Québec, Colombie-Britannique, Alberta.
# ---------------------------------------------------------------------------------------------------
SOURCES.update({
    "ca_dmv_nrl": ("California DMV – Notice of Transfer and Release of Liability",
                   "https://www.dmv.ca.gov/portal/vehicle-registration/notice-of-transfer-and-release-of-liability/"),
    "ca_dmv_transfert": ("California DMV – Title transfer", "https://www.dmv.ca.gov/portal/dmv-virtual-office/title-transfer/"),
    "ca_dmv_changement": ("California DMV – Change vehicle ownership", "https://www.dmv.ca.gov/portal/?p=6544"),
    "txdmv": ("TxDMV – Buying or selling a vehicle", "https://www.txdmv.gov/motorists/buying-or-selling-a-vehicle"),
    "flhsmv": ("FLHSMV – Selling a vehicle", "https://www.flhsmv.gov/dmv/protect.html"),
    "flhsmv_guide": ("FLHSMV – Buying / selling a vehicle (guide)", "https://www.flhsmv.gov/pdf/consumer/buying_selling_vehicle.pdf"),
    "ny_dmv": ("New York DMV – Buy, sell or transfer vehicle ownership", "https://dmv.ny.gov/titles/buy-or-sell-vehicle-transfer-ownership"),
    "ny_dmv_plaques": ("New York DMV – Transfer a registration", "https://dmv.ny.gov/registration/how-to-transfer-a-registration-to-another-vehicle"),
    "ny_dmv_acheteur": ("New York DMV – Let the buyer be aware", "https://dmv.ny.gov/brochure/let-buyer-be-aware"),
    "ontario": ("Ontario.ca – Buy or sell a used vehicle", "https://ontario.ca/page/buy-or-sell-used-vehicle-ontario"),
    "ontario_uvip": ("Ontario.ca – Used vehicle information package", "https://www.ontario.ca/page/used-vehicle-information-package"),
    "saaq": ("SAAQ – Transférer un véhicule entre particuliers",
             "https://saaq.gouv.qc.ca/blob/saaq/documents/publications/transferer-vehicule-entre-particulier.pdf"),
    "saaq_commercants": ("SAAQ – Manuel du commerçant", "https://saaq.gouv.qc.ca/blob/saaq/documents/saaqclic_commercants/manuel_commercant.pdf"),
    "icbc": ("ICBC – Selling a used vehicle", "https://www.icbc.com/vehicle-registration/sell-vehicle/Pages/Selling-a-used-vehicle.aspx"),
    "alberta_bos": ("Alberta.ca – Standard bill of sale", "https://www.alberta.ca/standard-bill-sale"),
    "alberta_pro": ("Alberta.ca – Comprehensive bill of sale", "https://www.alberta.ca/comprehensive-bill-sale"),
    "alberta_achat": ("Alberta.ca – Buying a vehicle from a private seller", "https://www.alberta.ca/buying-vehicle-private-seller"),
})

REGLES["US"] = (_("États-Unis"), [])
REGLES["CA"] = (_("Canada"), [])

SUBDIVISIONS = {
    "US": {
        "CA": ("California", [
            _r(_("Déclaration de cession (NRL)"),
               _("Le vendeur déclare la cession à la DMV (Notice of Transfer and Release of Liability) dans les "
                 "5 jours calendrier : il n'est alors plus tenu des infractions postérieures à la vente."),
               ["ca_dmv_nrl"]),
            _r(_("Titre et contrôle antipollution"),
               _("Titre signé par le vendeur ; l'acheteur le dépose à la DMV dans les 10 jours. Un certificat smog de "
                 "moins de 90 jours est demandé pour la plupart des véhicules (exemptés : essence de 1975 et "
                 "antérieurs, diesel de 1997 et antérieurs)."),
               ["ca_dmv_transfert", "ca_dmv_changement"]),
        ]),
        "TX": ("Texas", [
            _r(_("Titre et notification de vente"),
               _("Le véhicule doit être mis au nom de l'acheteur dans les 30 jours de la vente (demande de titre "
                 "Form 130-U portant le prix). Le vendeur dépose une Vehicle Transfer Notification dans les 30 jours "
                 "pour ne plus répondre des amendes et péages de l'acheteur."),
               ["txdmv"]),
            _r(_("Plaques"),
               _("Le vendeur peut retirer ses plaques : les reporter sur un autre véhicule, les garder, ou les "
                 "rendre inutilisables."),
               ["txdmv"]),
        ]),
        "FL": ("Florida", [
            _r(_("Avis de vente et plaque"),
               _("La loi impose au vendeur de déposer l'avis de vente HSMV 82050. La plaque appartient au vendeur, "
                 "pas au véhicule : il la retire et peut la reporter sur un autre véhicule."),
               ["flhsmv", "flhsmv_guide"]),
            _r(_("Titre"),
               _("Kilométrage reporté sur le titre le jour de la vente ; transfert du titre dans les 30 jours "
                 "calendrier, sous peine de pénalité. Une vente privée n'est pas possible tant qu'un gage (lien) "
                 "grève le véhicule."),
               ["flhsmv", "flhsmv_guide"]),
        ]),
        "NY": ("New York", [
            _r(_("Titre et acte de vente"),
               _("Le vendeur remplit et signe la partie « transfert » du certificat de titre et signe un acte de "
                 "vente (Vehicle Bill of Sale MV-912), même pour un don. La déclaration de dommages au dos du titre "
                 "est obligatoire quel que soit l'âge du véhicule, avec la déclaration du kilométrage."),
               ["ny_dmv", "ny_dmv_acheteur"]),
            _r(_("Plaques"),
               _("Après la vente, le vendeur reporte ses plaques sur un autre de ses véhicules ou les rend à la DMV."),
               ["ny_dmv_plaques"]),
        ]),
    },
    "CA": {
        "ON": ("Ontario", [
            _r(_("Trousse d'information (UVIP)"),
               _("Le vendeur est légalement tenu de remettre à l'acheteur la trousse d'information sur le véhicule "
                 "d'occasion (UVIP) ; les concessionnaires inscrits à l'OMVIC en sont dispensés."),
               ["ontario_uvip"]),
            _r(_("Acte de vente et permis"),
               _("Acte de vente signé (nom du vendeur, nom et adresse de l'acheteur, date, prix) et partie "
                 "« véhicule » du permis avec la demande de transfert remplie au dos. Un certificat de normes de "
                 "sécurité peut être exigé pour l'immatriculation."),
               ["ontario"]),
        ]),
        "QC": ("Québec", [
            _r(_("Transfert de propriété à la SAAQ"),
               _("Entre particuliers, le transfert se fait dans un point de service de la SAAQ ou en ligne dans "
                 "SAAQclic (véhicule de promenade de moins de 25 ans) ; un commerçant ne peut pas le faire à leur "
                 "place. Le vendeur ne remet pas le véhicule avant que l'acheteur ait accepté le transfert : il "
                 "reste responsable des infractions tant que le véhicule est à son nom."),
               ["saaq", "saaq_commercants"]),
            _r(_("Conditions"),
               _("Le véhicule ne doit être lié à aucune contravention impayée. Une vérification mécanique par un "
                 "mandataire est requise si le véhicule n'a pas le droit de circuler ou a été remisé un an ou plus."),
               ["saaq"]),
        ]),
        "BC": ("British Columbia", [
            _r(_("Formulaire de transfert (APV9T)"),
               _("Vendeur et acheteur remplissent le Transfer/Tax Form (APV9T), signatures originales sur les quatre "
                 "pages, et le déposent chez un courtier Autoplan avec la partie « registration » signée du "
                 "document APV250, que le vendeur détache et remet à l'acheteur."),
               ["icbc"]),
            _r(_("Plaques"),
               _("Le vendeur retire ses plaques : elles restent la propriété d'ICBC et lui sont rendues si elles ne "
                 "servent plus."),
               ["icbc"]),
        ]),
        "AB": ("Alberta", [
            _r(_("Acte de vente (bill of sale)"),
               _("Un acte de vente est nécessaire pour transférer la propriété : noms et adresses du vendeur et de "
                 "l'acheteur, NIV, marque, modèle, style, couleur et année, prix, signatures des deux parties. Une "
                 "entreprise automobile doit remettre un « comprehensive bill of sale » plus détaillé."),
               ["alberta_bos", "alberta_pro"]),
            _r(_("Vérifications conseillées à l'acheteur"),
               _("Rapport d'information sur le véhicule et recherche de privilèges auprès d'un agent de registre."),
               ["alberta_achat"]),
        ]),
    },
}


# Lot 2 (24/12/2026) : Pennsylvanie, Ohio, Géorgie, Caroline du Nord ; Manitoba, Nouvelle-Écosse, Terre-Neuve-et-
# Labrador. Illinois et Saskatchewan laissés de côté : aucune page officielle lue.
SOURCES.update({
    "penndot": ("PennDOT – Buying or selling a vehicle",
                "https://www.pa.gov/agencies/dmv/vehicle-services/title-and-registration/buying-or-selling-a-vehicle.html"),
    "ohio_bmv": ("Ohio BMV – Vehicle titles", "https://bmv.ohio.gov/titles-new.aspx"),
    "georgia": ("Georgia.gov – Sell a motor vehicle", "https://georgia.gov/sell-motor-vehicle"),
    "georgia_dor": ("Georgia DOR – Responsibilities of sellers and buyers", "https://dor.georgia.gov/responsibilities-sellers-and-buyers"),
    "ncdmv": ("NCDMV – Title transfers", "https://www.ncdot.gov/dmv/title-registration/vehicle/Pages/title-transfer.aspx"),
    "mpi": ("Manitoba Public Insurance – Buy or sell a vehicle", "https://www.mpi.mb.ca/Pages/buy-sell-vehicle.aspx"),
    "mpi_immat": ("Manitoba Public Insurance – Registration", "https://mpi.mb.ca/topic/registration"),
    "ns_rmv": ("Nova Scotia Registry of Motor Vehicles – Vehicle transfer", "https://novascotia.ca/sns/rmv/registration/vetrans.asp"),
    "ns_inspection": ("Nova Scotia RMV – Vehicle (safety) inspections", "https://novascotia.ca/snsmr/rmv/registration/safeinsp.asp"),
    "nl": ("Newfoundland and Labrador – Transferring a personal vehicle",
           "https://www.gov.nl.ca/motorregistration/vehicle-ownership/vehicle-transfer/"),
})
SUBDIVISIONS["US"].update({
    "PA": ("Pennsylvania", [
        _r(_("Titre : signature certifiée devant un agent agréé"),
           _("Le vendeur signe et écrit son nom en toutes lettres sur le titre, et sa signature doit être "
             "notariée ou vérifiée ; le transfert d'un titre de Pennsylvanie se fait chez un agent agréé PennDOT, "
             "où vendeur et acheteur ont intérêt à se rendre ensemble. Le kilométrage est porté sur le titre."),
           ["penndot"]),
        _r(_("Plaque"),
           _("Après le transfert, le vendeur retire la plaque : elle n'est jamais remise à l'acheteur, et elle est "
             "renvoyée à PennDOT s'il ne la reporte pas sur un autre véhicule."),
           ["penndot"]),
    ]),
    "OH": ("Ohio", [
        _r(_("Titre : signature notariée"),
           _("Le vendeur remplit la partie « assignment of ownership » au dos du titre et fait notarier sa "
             "signature, puis remet le titre à l'acheteur. Les titres sont délivrés par les bureaux des Clerks of "
             "Courts, pas par le BMV ; des frais de retard s'appliquent si l'acheteur ne demande pas le titre dans "
             "les 30 jours."),
           ["ohio_bmv"]),
    ]),
    "GA": ("Georgia", [
        _r(_("Transfert et annulation de l'immatriculation"),
           _("Le vendeur doit à la fois transférer la propriété (formulaire au dos du titre : nom et adresse de "
             "l'acheteur, date, kilométrage, signature) et annuler son immatriculation. Un acte de vente (Form T-7) "
             "sert de preuve. L'acheteur a 7 jours pour faire titrer et immatriculer le véhicule."),
           ["georgia", "georgia_dor"]),
        _r(_("Plaque"),
           _("La plaque reste au vendeur : il la garde, la reporte sur un autre véhicule ou la rend pour annulation."),
           ["georgia"]),
    ]),
    "NC": ("North Carolina", [
        _r(_("Titre notarié et déclarations"),
           _("Le dos du titre est rempli par le vendeur et l'acheteur, et un titre de Caroline du Nord doit être "
             "notarié. Il porte le nom et l'adresse de l'acheteur, la date de vente, la signature du vendeur, le "
             "kilométrage (si requis) et la déclaration de dommages."),
           ["ncdmv"]),
    ]),
})
SUBDIVISIONS["CA"].update({
    "MB": ("Manitoba", [
        _r(_("Document de transfert, acte de vente et inspection"),
           _("Vendeur et acheteur remplissent le Transfer of Ownership Document (au dos de l'immatriculation), le "
             "vendeur fournit un acte de vente signé par les deux parties, et l'acheteur a besoin d'un certificat "
             "d'inspection valide pour immatriculer le véhicule."),
           ["mpi", "mpi_immat"]),
    ]),
    "NS": ("Nova Scotia", [
        _r(_("Certificat d'immatriculation et avis de vente"),
           _("Le propriétaire signe comme vendeur au dos du certificat d'immatriculation, remplit la partie 1 "
             "(Transfer of Title Certificate of Sale) pour l'acheteur, et renvoie aussitôt l'avis de vente signé au "
             "Registry of Motor Vehicles. L'acheteur immatricule le véhicule dans les 30 jours."),
           ["ns_rmv"]),
        _r(_("Inspection de sécurité"),
           _("En vente privée, le véhicule doit porter une inspection valide, délivrée au nom du vendeur dans les "
             "30 jours qui précèdent la vente."),
           ["ns_inspection"]),
    ]),
    "NL": ("Newfoundland and Labrador", [
        _r(_("Avis de vente et transfert"),
           _("Le vendeur avise Motor Registration dans les 10 jours de la vente (avis au dos du permis "
             "d'immatriculation ou en ligne) ; l'acheteur fait le transfert dans le même délai. Sont demandés le "
             "permis d'immatriculation du vendeur, un acte de vente et un certificat d'inspection de sécurité, "
             "valable 30 jours."),
           ["nl"]),
    ]),
})


# Lot 3 (24/12/2026) : Michigan, New Jersey, Virginie, Washington, Arizona ; Nouveau-Brunswick.
# Illinois (site officiel fermé aux robots), Saskatchewan et Île-du-Prince-Édouard : aucune page officielle lue.
SOURCES.update({
    "mi_sos": ("Michigan SOS – Buying, selling or leasing", "https://www.michigan.gov/sos/vehicle/buying-selling-or-leasing"),
    "mi_faq": ("Michigan SOS – Titles FAQ", "https://www.michigan.gov/sos/faqs/vehicles/titles"),
    "nj_mvc": ("New Jersey MVC – Transferring vehicle ownership", "https://www.nj.gov/mvc/vehicles/transowner.htm"),
    "va_dmv": ("Virginia DMV – Buying / selling a vehicle", "https://www.dmv.virginia.gov/vehicles/buy-sell"),
    "va_dmv_avis": ("Virginia DMV – Report a vehicle sold", "https://dmv.virginia.gov/online-services/report-vehicle"),
    "wa_dol": ("Washington DOL – Sell a vehicle", "https://dol.wa.gov/node/305"),
    "az_mvd": ("Arizona MVD – Selling your vehicle",
               "https://azdot.gov/mvd/services/vehicle-services/buying-and-selling-your-vehicle/selling-your-vehicle"),
    "az_avis": ("Arizona MVD – Sold Notice (form 46-8502)", "https://apps.azdot.gov/files/mvd/mvd-forms-lib/46-8502.pdf"),
    "nb_bos": ("New Brunswick – Bill of sale (PVTB-102)",
               "https://www2.gnb.ca/content/dam/gnb/Departments/fin/pdf/Taxes-Impots/pvt-tpv/PVTB-102.pdf"),
})
SUBDIVISIONS["US"].update({
    "MI": ("Michigan", [
        _r(_("Titre et transfert"),
           _("Le vendeur remplit sa partie du titre : kilométrage, nom, adresse et signature, nom et adresse de "
             "l'acheteur. Le titre reste à son nom tant que l'acheteur ne l'a pas fait transférer (délai de "
             "15 jours pour l'acheteur) : le mieux est d'accompagner l'acheteur dans un bureau du Secretary of "
             "State, sinon de garder une copie recto verso du titre rempli."),
           ["mi_sos", "mi_faq"]),
    ]),
    "NJ": ("New Jersey", [
        _r(_("Titre, acte de vente et plaques"),
           _("Le vendeur signe sa partie au dos du titre et le remet à l'acheteur, avec un acte de vente (nom et "
             "adresse de l'acheteur, date, kilométrage, prix). Il retire ses plaques et les rend à une agence, sauf "
             "report sur un autre de ses véhicules. L'acheteur a 10 jours ouvrables pour le transfert."),
           ["nj_mvc"]),
    ]),
    "VA": ("Virginia", [
        _r(_("Titre, plaques et déclaration à la DMV"),
           _("Section A du titre : nom et signature de tous les propriétaires, nom et adresse de l'acheteur, "
             "kilométrage et prix. Le vendeur retire ses plaques avant de remettre le véhicule, puis déclare la "
             "vente à la DMV (obligation légale) et prévient son assureur."),
           ["va_dmv", "va_dmv_avis"]),
    ]),
    "WA": ("Washington", [
        _r(_("Déclaration de vente (Report of Sale)"),
           _("Le vendeur est légalement tenu de déposer un Report of Sale dans les 5 jours de la vente : il le "
             "dégage des frais et responsabilités causés par le nouveau propriétaire. Il signe le titre et, sauf "
             "si le prix et la date y figurent, un acte de vente signé par les deux parties."),
           ["wa_dol"]),
        _r(_("Plaques"),
           _("Le vendeur doit retirer ses plaques ; il peut les reporter sur un véhicule du même type ou les rendre. "
             "L'acheteur ne peut pas les utiliser."),
           ["wa_dol"]),
    ]),
    "AZ": ("Arizona", [
        _r(_("Titre, avis de vente et plaque"),
           _("Le vendeur signe le dos du titre et le remet à l'acheteur (ou fait le transfert en ligne), dépose un "
             "avis de vente (Sold Notice) dans les 10 jours, et retire la plaque avant que l'acheteur ne prenne le "
             "véhicule : il la garde et peut la reporter sur un autre véhicule."),
           ["az_mvd", "az_avis"]),
    ]),
})
SUBDIVISIONS["CA"].update({
    "NB": ("New Brunswick", [
        _r(_("Acte de vente"),
           _("Un acte de vente est exigé pour tout transfert de propriété. En vente privée, il porte le NIV, la "
             "marque et le modèle, le nom du vendeur, le nom de l'acheteur et la signature du vendeur."),
           ["nb_bos"]),
    ]),
})


# Lot 4 (24/12/2026) : Massachusetts, Tennessee, Indiana, Missouri, Maryland, Wisconsin.
SOURCES.update({
    "ma_rmv": ("Mass.gov – Buy or sell a vehicle using an E-Title transfer",
               "https://www.mass.gov/info-details/buy-or-sell-a-vehicle-using-an-e-title-transfer"),
    "ma_rmv_titre": ("Mass.gov – Registration and title for a vehicle purchased from an individual",
                     "https://www.mass.gov/how-to/apply-for-a-registration-and-title-for-a-vehicle-purchased-from-an-individual"),
    "tn_plaques": ("Tennessee DOR – Vehicle License Plates Cancellation",
                   "https://www.tn.gov/content/dam/tn/revenue/documents/forms/titlereg/VS-09162021Fill-in.pdf"),
    "tn_odometre": ("Tennessee DOR – Odometer Disclosure Statement",
                    "https://www.tn.gov/content/dam/tn/revenue/documents/forms/titlereg/f1317001Fill-in.pdf"),
    "in_bmv": ("Indiana BMV – Buying and selling", "https://secure.in.gov/bmv/titles/buying-and-selling"),
    "in_faq": ("IN.gov – Selling a vehicle: filling out the title",
               "https://faqs.in.gov/hc/en-us/articles/4409233249812-I-m-selling-a-vehicle-What-do-I-need-to-fill-out-the-title"),
    "mo_dor": ("Missouri DOR – Selling a vehicle", "https://dor.mo.gov/motor-vehicle/selling-a-vehicle.html"),
    "mo_avis": ("Missouri DOR – Notice of Sale", "https://dor.mo.gov/motor-vehicle/notice-of-sale.html"),
    "md_mva": ("Maryland MVA – Selling a vehicle",
               "https://mva.maryland.gov/title-registration/buying-selling-or-gifting-vehicle/selling-vehicle"),
    "md_mva_achat": ("Maryland MVA – Titling a vehicle bought from a private party",
                     "https://mva.maryland.gov/title-registration/title-vehicle/titling-private-party-purchase-maryland"),
    "wi_dmv": ("Wisconsin DMV – Selling your vehicle", "https://wisconsindot.gov/Pages/dmv/vehicles/sll-jnk-vhcl/sellyourvehicle.aspx"),
    "wi_avis": ("Wisconsin DMV – Seller notification", "https://wisconsindot.gov/pages/online-srvcs/other-servs/seller-notify.aspx"),
})
SUBDIVISIONS["US"].update({
    "MA": ("Massachusetts", [
        _r(_("Transfert et plaques"),
           _("Le vendeur déclare le kilométrage lors du transfert, retire ses plaques, puis annule son "
             "immatriculation ou la reporte sur un autre véhicule. Avec le transfert électronique du titre, il se "
             "fait payer avant de « libérer » le véhicule, ce qui transfère la propriété ; l'opération entière doit "
             "être bouclée en 5 jours."),
           ["ma_rmv", "ma_rmv_titre"]),
    ]),
    "TN": ("Tennessee", [
        _r(_("Immatriculation et kilométrage"),
           _("L'immatriculation du véhicule prend fin dès que le propriétaire en transfère le titre ; un formulaire "
             "permet de faire annuler une plaque partie avec le véhicule vendu. Vendeur et acheteur déclarent le "
             "kilométrage (obligation fédérale et de l'État)."),
           ["tn_plaques", "tn_odometre"]),
    ]),
    "IN": ("Indiana", [
        _r(_("Titre et plaque"),
           _("Tous les propriétaires signent et écrivent leur nom dans la partie « vendeur » du titre ; le vendeur "
             "y porte aussi le kilométrage, la date, le prix et l'identité de l'acheteur. Il retire sa plaque, qu'il "
             "peut reporter sur un autre de ses véhicules (pas de restitution au BMV). L'acheteur demande le titre "
             "dans les 45 jours."),
           ["in_bmv", "in_faq"]),
    ]),
    "MO": ("Missouri", [
        _r(_("Avis de vente et titre"),
           _("Le vendeur déclare la vente au Department of Revenue dans les 30 jours (Notice of Sale, Form 5049, ou "
             "Bill of Sale, Form 1957). Vendeurs et acheteurs écrivent leur nom et signent au dos du titre. Les "
             "plaques sont retirées avant que l'acheteur ne prenne le véhicule, même périmées."),
           ["mo_dor", "mo_avis"]),
        _r(_("Inspections"),
           _("Un certificat d'inspection de sécurité de moins de 60 jours est demandé, ainsi qu'un contrôle "
             "d'émissions de moins de 60 jours à St. Louis et dans les comtés voisins concernés."),
           ["mo_dor"]),
    ]),
    "MD": ("Maryland", [
        _r(_("Titre, acte de vente et plaques"),
           _("Le vendeur doit détenir un titre du Maryland à son nom ; il inscrit au dos le nom et l'adresse de "
             "l'acheteur et le prix. Un acte de vente signé par les deux parties est recommandé et parfois exigé "
             "de l'acheteur. Les plaques restent au vendeur."),
           ["md_mva"]),
        _r(_("Inspection de sécurité"),
           _("L'acheteur doit présenter un certificat d'inspection de sécurité du Maryland pour faire titrer le "
             "véhicule."),
           ["md_mva_achat"]),
    ]),
    "WI": ("Wisconsin", [
        _r(_("Titre, plaques et notification du vendeur"),
           _("Le vendeur signe et date le titre et y porte les mentions demandées (kilométrage, prix, date). Il "
             "retire ses plaques, sauf pour certains camions lourds et les cyclomoteurs. Pour une vente entre "
             "particuliers, il notifie la vente à la DMV dans les 30 jours (identité de l'acheteur, prix, date)."),
           ["wi_dmv", "wi_avis"]),
    ]),
})


# Lot 5 (24/12/2026) : Colorado, Minnesota, Caroline du Sud, Alabama, Louisiane, Kentucky.
SOURCES.update({
    "co_dmv": ("Colorado DMV – Buying and selling", "https://dmv.colorado.gov/buying-and-selling"),
    "mn_dvs": ("Minnesota DVS – Buying or selling a motor vehicle",
               "https://assets.dps.mn.gov/files/dvs/BuyingorSellingMotorVehicle_Just_the_Facts.pdf"),
    "mn_dvs_titre": ("Minnesota DVS – Vehicle title transfers", "https://dps.mn.gov/divisions/dvs/pages/dvs-content-detail.aspx?pageid=636"),
    "mn_courts": ("Minnesota Judicial Branch – Car title problems", "https://mncourts.gov/help-topics/car-title-problems"),
    "sc_dmv": ("SCDMV – Buying or selling a car", "https://dmv.sc.gov/vehicle-owners/buying-or-selling-a-car"),
    "al_dor": ("Alabama DOR – License plate when a vehicle is sold",
               "https://www.revenue.alabama.gov/faqs/when-i-sell-or-otherwise-dispose-of-my-vehicle-does-the-license-plate-remain-on-the-vehicle"),
    "la_omv": ("Louisiana OMV – Notice of Vehicle Transfer FAQ", "https://expresslane.dps.louisiana.gov/Notice_of_Transfer/VT_FAQ.aspx"),
    "la_omv_titre": ("Louisiana OMV – Vehicles", "https://expresslane.la.gov/omv/vehicles"),
    "ky_drive": ("Drive.ky.gov – Vehicle titling", "https://drive.ky.gov/Vehicles/Pages/Vehicle-Titling.aspx"),
})
SUBDIVISIONS["US"].update({
    "CO": ("Colorado", [
        _r(_("Titre, plaques et déclaration facultative"),
           _("Le vendeur remet à l'acheteur le certificat de titre du Colorado. Il garde ses plaques et les retire "
             "du véhicule : elles sont liées au propriétaire inscrit. Dans les 5 jours, il peut déclarer le "
             "transfert en ligne (Report Release of Liability) ; c'est facultatif."),
           ["co_dmv"]),
    ]),
    "MN": ("Minnesota", [
        _r(_("Titre et déclaration de vente"),
           _("Le transfert se fait sur le certificat de titre dans les 10 jours de la vente. Le vendeur remplit et "
             "détache le talon « Record of Sale » du titre et déclare la vente à DVS, par courrier ou en ligne."),
           ["mn_dvs", "mn_dvs_titre"]),
        _r(_("Plaques"),
           _("Particularité du Minnesota : les plaques appartiennent au véhicule et restent dessus à la vente."),
           ["mn_courts"]),
    ]),
    "SC": ("South Carolina", [
        _r(_("Titre et plaque"),
           _("Le dos du titre est rempli avec l'acheteur et le vendeur dont le nom figure sur le titre. Le vendeur "
             "qui ne reporte pas sa plaque sur un autre véhicule doit la rendre ; une plaque ne passe pas d'une "
             "personne à une autre."),
           ["sc_dmv"]),
    ]),
    "AL": ("Alabama", [
        _r(_("Plaques"),
           _("Le titulaire retire ses plaques à la vente du véhicule ; il peut souvent les reporter sur un véhicule "
             "acquis ensuite (à voir avec le bureau qui délivre les plaques)."),
           ["al_dor"]),
    ]),
    "LA": ("Louisiana", [
        _r(_("Avis de transfert et plaques"),
           _("Le vendeur dépose en ligne un avis de transfert (Notice of Vehicle Transfer). Après cet avis, il "
             "détruit les plaques d'une voiture ordinaire ; les plaques de camion et de remorque peuvent rester "
             "sur le véhicule, et les plaques personnalisées être conservées."),
           ["la_omv"]),
        _r(_("Acte de vente notarié"),
           _("Un acte de vente ou une facture notariés, décrivant complètement le véhicule, sont exigés quand la "
             "cession portée sur le titre n'indique pas la date, le prix et les signatures de l'acheteur et du "
             "vendeur."),
           ["la_omv_titre"]),
    ]),
    "KY": ("Kentucky", [
        _r(_("Titre signé devant notaire, au bureau du County Clerk"),
           _("Le titre et l'immatriculation se demandent au bureau du County Clerk, avec le formulaire TC 96-182 "
             "rempli et le titre cédé ; les signatures doivent être notariées."),
           ["ky_drive"]),
    ]),
})


# Lot 6 (24/12/2026) : Oregon, Oklahoma, Connecticut, Utah, Iowa, Nevada.
SOURCES.update({
    "or_dmv": ("Oregon DMV – Buying or selling a vehicle", "https://www.oregon.gov/odot/dmv/pages/vehicle/buysell.aspx"),
    "or_dmv_acte": ("Oregon DMV – Vehicle Bill of Sale (form 735-501)", "https://www.oregon.gov/odot/forms/dmv/501fill.pdf"),
    "ok_titres": ("Service Oklahoma – Vehicle titles", "https://oklahoma.gov/service/all-services/auto-vehicle/vehicle-titles.html"),
    "ok_avis": ("Service Oklahoma – Notice of Transfer of Ownership (form 773)",
                "https://oklahoma.gov/content/dam/service-oklahoma/Documents/mv-forms/2023/773%20Notice%20of%20Transfer%20of%20Ownership%20of%20a%20Vehicle%20R01-2023.pdf"),
    "ok_oac": ("Oklahoma Administrative Code 710:60 – Motor vehicles",
               "https://oklahoma.gov/content/dam/ok/en/tax/documents/resources/rules-and-policies/motor-vehicle-policy/Chapter60-MotorVehicles.pdf"),
    "ct_dmv": ("Connecticut DMV – Sell your vehicle", "https://portal.ct.gov/dmv/vehicle-services/sell-vehicle"),
    "ut_dmv": ("Utah DMV – Responsibilities of buyer and seller",
               "https://dmv.utah.gov/other-services-overview/buying-selling/responsibilities/"),
    "ia_dot": ("Iowa DOT – How to sell a vehicle", "https://iowadot.gov/registration-plates/buy-sell-vehicles/how-sell-vehicle"),
    "nv_dmv": ("Nevada DMV – Private party vehicle registration", "https://dmv.nv.gov/regprivate.htm"),
    "nv_dmv_guide": ("Nevada DMV – Car seller's guide", "https://dmv.nv.gov/pdfforms/Guides/SellingGuide.pdf"),
})
SUBDIVISIONS["US"].update({
    "OR": ("Oregon", [
        _r(_("Déclaration de vente dans les 10 jours"),
           _("Le vendeur déclare la vente à DMV dans les 10 jours (en ligne sur DMV2U). Il reste toutefois inscrit "
             "comme propriétaire jusqu'à ce que l'acheteur transfère le titre. Il peut retirer ses plaques avant "
             "la vente."),
           ["or_dmv", "or_dmv_acte"]),
        _r(_("Titre et acte de vente"),
           _("L'acheteur reçoit le titre, sur lequel tous les propriétaires et créanciers inscrits ont renoncé à "
             "leurs droits. Si le nom du vendeur ne figure pas sur le titre, il faut un acte de vente (bill of "
             "sale) avec au moins le numéro de série, la renonciation, le nom et la signature du vendeur et la date."),
           ["or_dmv"]),
    ]),
    "OK": ("Oklahoma", [
        _r(_("Titre cédé devant notaire"),
           _("Le transfert demande un certificat de titre de l'Oklahoma correctement cédé et notarié ; pour un "
             "titre électronique, c'est l'acte de vente (formulaire 718) qui est notarié."),
           ["ok_titres"]),
        _r(_("Plaque et avis de transfert"),
           _("Depuis le 1er juillet 2019, la plaque reste à son propriétaire et ne suit plus le véhicule. L'avis "
             "de transfert (formulaire 773) est facultatif et ne vaut pas transfert du titre."),
           ["ok_oac", "ok_avis"]),
    ]),
    "CT": ("Connecticut", [
        _r(_("Titre, acte de vente, plaques"),
           _("Le vendeur remplit et signe le dos du certificat de titre et le remet à l'acheteur avec un acte de "
             "vente (formulaire H-31 ou acte libre : nom et adresse des parties, description du véhicule, prix, "
             "date, signature du vendeur). Il retire ses plaques et annule son immatriculation auprès de DMV."),
           ["ct_dmv"]),
    ]),
    "UT": ("Utah", [
        _r(_("Acte de vente et plaques"),
           _("DMV recommande un acte de vente : il prouve la cession pour le vendeur et le prix pour l'acheteur. "
             "Le vendeur retire sa plaque, sauf si les plaques sont vendues avec le véhicule ; à défaut, il peut "
             "répondre des infractions commises avec sa plaque."),
           ["ut_dmv"]),
    ]),
    "IA": ("Iowa", [
        _r(_("Titre, déclarations et plaques"),
           _("Le vendeur signe le dos du titre, y inscrit le nom et l'adresse de l'acheteur et la date de vente, "
             "et remet à l'acheteur les déclarations de kilométrage et de dommages. Il retire ses plaques et les "
             "rend au bureau du county treasurer. Il peut déposer l'avis de vente (formulaire 411107) auprès d'un "
             "county treasurer."),
           ["ia_dot"]),
    ]),
    "NV": ("Nevada", [
        _r(_("Titre obligatoire, plaques, déclaration de revente"),
           _("Le vendeur doit fournir le titre : un acte de vente seul ne suffit pas. Il remplit et garde un acte "
             "de vente (formulaire VP 104), conserve ses plaques (à rendre ou à reporter sur un autre véhicule) "
             "et dépose sur MyDMV l'annulation de l'immatriculation et la déclaration de revente."),
           ["nv_dmv", "nv_dmv_guide"]),
    ]),
})


# Lot 7 (24/12/2026) : Arkansas, Mississippi, Kansas, Nouveau-Mexique, Nebraska, Idaho.
SOURCES.update({
    "ar_avis": ("Arkansas DFA – Notice of Transfer of Ownership of a Motor Vehicle",
                "https://www.dfa.arkansas.gov/wp-content/uploads/NoticeofTransferOwnership.pdf"),
    "ar_dfa": ("Arkansas DFA – Online services (Transfer Vehicle Ownership)",
               "https://www.dfa.arkansas.gov/online-services/citizens/"),
    "ms_dor": ("Mississippi DOR – Motor vehicle titles", "https://www.dor.ms.gov/motor-vehicle-titles"),
    "ms_dor_faq": ("Mississippi DOR – Motor vehicle FAQ", "https://www.dor.ms.gov/motor-vehicle/motor-vehicle-frequently-asked-questions"),
    "ks_dov": ("Kansas Division of Vehicles – Titling FAQ", "https://www.ksrevenue.gov/dovtitlefaq.html"),
    "ks_acte": ("Kansas Department of Revenue – Bill of Sale (TR-312)", "https://www.ksrevenue.gov/pdf/tr312.pdf"),
    "nm_avis": ("New Mexico MVD – Notice of Vehicle Sold (MVD-10048)",
                "https://www.mvd.newmexico.gov/wp-content/uploads/2020/12/mvd10048.pdf"),
    "nm_mvd": ("New Mexico MVD – Register your vehicle", "https://www.mvd.newmexico.gov/vehicles/vehicle-registration/register-your-vehicle/"),
    "nm_acte": ("New Mexico MVD – Bill of Sale (MVD-10009)", "https://www.mvd.newmexico.gov/wp-content/uploads/2020/12/MVD10009-1.pdf"),
    "ne_dmv": ("Nebraska DMV – Title manual", "https://dmv.nebraska.gov/sites/default/files/doc/dvr/county/TitleManual.pdf"),
    "id_dmv": ("Idaho DMV – Vehicle titles", "https://itd.idaho.gov/dmv/registrations-plates-titles/vehicle-titles/"),
    "id_acte": ("Idaho Transportation Department – Bill of Sale (ITD 3738)", "https://itd.idaho.gov/wp-content/uploads/2025/03/3738.pdf"),
    "id_presse": ("Idaho Transportation Department – News release (vehicle sales)",
                  "https://apps.itd.idaho.gov/Apps/MediaManagerMVC/pressrelease/Preview/4900"),
})
SUBDIVISIONS["US"].update({
    "AR": ("Arkansas", [
        _r(_("Titre endossé et avis de transfert facultatif"),
           _("Le vendeur endosse et remet le certificat de titre à l'acheteur. Il peut, s'il le souhaite, notifier "
             "la vente à l'Office of Motor Vehicle (avis de transfert, par courrier, sur place ou en ligne)."),
           ["ar_avis", "ar_dfa"]),
    ]),
    "MS": ("Mississippi", [
        _r(_("Titre et plaque"),
           _("Le titre est cédé au nouveau propriétaire : le vendeur remplit toute la cession, sauf le nom et la "
             "signature de l'acheteur. Il retire la plaque une fois le titre cédé et le véhicule remis, et la rend "
             "au bureau du Tax Collector du comté ; une plaque ne se reporte pas sur un autre véhicule."),
           ["ms_dor", "ms_dor_faq"]),
    ]),
    "KS": ("Kansas", [
        _r(_("Titre cédé, acte de vente, plaque"),
           _("La propriété se transfère par la cession du titre, que le vendeur remplit entièrement sauf le nom et "
             "la signature de l'acheteur ; si le titre n'a pas de case pour le prix, un acte de vente (formulaire "
             "TR-12) s'y ajoute. Seuls les véhicules de 35 ans et plus peuvent être cédés par simple acte de "
             "vente. Le vendeur retire sa plaque une fois le titre cédé et le véhicule livré."),
           ["ks_dov", "ks_acte"]),
    ]),
    "NM": ("New Mexico", [
        _r(_("Titre, plaque et avis de vente"),
           _("Le certificat de titre, avec la cession remplie et signée par l'ancien propriétaire, est la pièce "
             "principale ; un acte de vente (MVD-10009) n'est exigé que si la cession ne figure pas sur le titre. "
             "Le vendeur retire la plaque avant de transférer le véhicule et notifie la vente à MVD (Notice of "
             "Vehicle Sold, MVD-10048)."),
           ["nm_mvd", "nm_acte", "nm_avis"]),
    ]),
    "NE": ("Nebraska", [
        _r(_("Titre cédé obligatoire"),
           _("Nul ne peut vendre un véhicule à moteur sans remettre à l'acheteur un certificat de titre "
             "correctement cédé."),
           ["ne_dmv"]),
    ]),
    "ID": ("Idaho", [
        _r(_("Décharge de responsabilité dans les 5 jours"),
           _("Le vendeur dépose une décharge de responsabilité (Release of Liability, payante) dans les 5 jours "
             "de la remise du véhicule. Il fournit un titre à son nom, cédé à l'acheteur ; si le titre n'a pas de "
             "case pour le prix, un acte de vente l'indique."),
           ["id_dmv", "id_acte"]),
        _r(_("Plaques"),
           _("Les plaques appartiennent au vendeur, qui les retire et peut les reporter sur un autre véhicule "
             "(sauf plaques noir et blanc des véhicules tout-terrain)."),
           ["id_presse"]),
    ]),
})


# Lot 8 (24/12/2026) : Virginie-Occidentale, Hawaï, New Hampshire, Maine, Montana, Rhode Island.
SOURCES.update({
    "wv_dmv": ("West Virginia DMV – Titles", "https://dmv.wv.gov/titles"),
    "wv_dmv_faq": ("West Virginia DMV – FAQ", "https://dmv.wv.gov/faq"),
    "hi_honolulu": ("City and County of Honolulu – Vehicle ownership transfer", "https://www.honolulu.gov/csd/vehicle-ownership-transfer/"),
    "hi_avis": ("City and County of Honolulu – Notice of Transfer (CS-L(MVR) 53)",
                "https://www.honolulu.gov/csd/wp-content/uploads/sites/6/2023/09/CS-LMVR53-fillable-form.pdf"),
    "hi_maui": ("County of Maui – Ownership transfer (seller)", "https://www.mauicounty.gov/1553/Ownership-Transfer---Seller"),
    "nh_dmv": ("New Hampshire DMV – Purchasing or selling a titled vehicle",
               "https://www.dmv.nh.gov/vehicles-boats-or-titles/purchasing-or-selling-titled-vehicle"),
    "me_bmv": ("Maine BMV – Register a passenger vehicle", "https://www.maine.gov/sos/bmv/vehicles/register-a-passenger-vehicle"),
    "mt_mvd": ("Montana MVD – Tips for selling a vehicle", "https://mvdmt.gov/tips-for-selling-a-vehicle/"),
    "mt_mvd_faq": ("Montana MVD – FAQ", "https://mvdmt.gov/faqs/"),
    "mt_mca": ("Montana Code Annotated 61-3-334 – Duty to remove plates",
               "https://leg.mt.gov/bills/mca/title_0610/chapter_0030/part_0030/section_0340/0610-0030-0030-0340.html"),
    "ri_dmv": ("Rhode Island DMV – FAQ", "https://dmv.ri.gov/faq"),
})
SUBDIVISIONS["US"].update({
    "WV": ("West Virginia", [
        _r(_("Titre signé, acte de vente notarié dans un cas"),
           _("Entre particuliers, le titre est signé au profit de l'acheteur. Un acte de vente notarié s'y ajoute "
             "quand le prix payé est inférieur à la moitié de la valeur basse de référence du véhicule. Si le titre "
             "porte deux noms reliés par « AND », les deux propriétaires doivent signer."),
           ["wv_dmv_faq", "wv_dmv"]),
    ]),
    "HI": ("Hawaii", [
        _r(_("Avis de transfert dans les 10 jours"),
           _("Le vendeur remet à l'acheteur le certificat de titre endossé et le certificat d'immatriculation, puis "
             "dépose un avis de transfert (Notice of Transfer) dans les 10 jours auprès du service du comté où le "
             "véhicule était immatriculé ; à défaut, amende jusqu'à 100 $. La démarche se fait par comté "
             "(Honolulu, Hawaï, Maui, Kauai)."),
           ["hi_honolulu", "hi_avis", "hi_maui"]),
    ]),
    "NH": ("New Hampshire", [
        _r(_("Titre signé à la vente, sauf véhicule dispensé de titre"),
           _("Le titre du New Hampshire est signé au profit de l'acheteur au moment de la vente. Pour un véhicule "
             "dispensé de titre, le vendeur fournit un acte de vente en règle, avec un certificat d'immatriculation "
             "du New Hampshire (en cours ou expiré) ou un titre valable."),
           ["nh_dmv"]),
    ]),
    "ME": ("Maine", [
        _r(_("Acte de vente signé et titre"),
           _("Pour immatriculer un véhicule acheté à un particulier, l'acheteur présente un acte de vente signé "
             "et, pour un véhicule de 25 ans ou moins, le titre signé par l'ancien propriétaire à son profit."),
           ["me_bmv"]),
    ]),
    "MT": ("Montana", [
        _r(_("Vendeur inscrit au titre, gages levés"),
           _("Seul le propriétaire inscrit au certificat de titre (ou un marchand agréé) peut vendre ; tous les "
             "propriétaires signent le titre et les gages doivent être levés avant la vente. Depuis le "
             "2 octobre 2025, la signature du titre n'a plus à être notariée."),
           ["mt_mvd", "mt_mvd_faq"]),
        _r(_("Plaques"),
           _("Le vendeur retire immédiatement ses plaques au transfert : elles lui appartiennent. L'acheteur en "
             "obtient de nouvelles au bureau du County Treasurer."),
           ["mt_mca", "mt_mvd"]),
    ]),
    "RI": ("Rhode Island", [
        _r(_("Titre, acte de vente, plaques"),
           _("Pour un véhicule de 2001 ou plus récent, le vendeur remet le titre signé au dos (vendeur et "
             "acheteur, avec le kilométrage). Il remet aussi un acte de vente indiquant année, marque, modèle, "
             "numéro de série, couleur et prix. Il annule ses plaques en les rapportant ou en les envoyant à DMV."),
           ["ri_dmv"]),
    ]),
})


# Lot 9 (24/12/2026) : Delaware, Dakota du Sud, Dakota du Nord, Alaska, Vermont, Wyoming, District de Columbia.
SOURCES.update({
    "de_dmv": ("Delaware DMV – Vehicle titling (transfer)", "https://dmv.de.gov/VehicleServices/titles/index.shtml?dc=ve_title_transfer"),
    "de_dmv_conseils": ("Delaware DMV – Tips for privately selling a Delaware titled vehicle",
                        "https://dmv.de.gov/VehicleServices/titles/pdfs/TipsforPrivatelySellingaDelawareTitledVehicle.pdf"),
    "sd_dor": ("South Dakota DOR – Motor vehicle", "https://dor.sd.gov/individuals/motor-vehicle/"),
    "sd_dor_services": ("South Dakota DOR – Online services", "https://dor.sd.gov/online-services/"),
    "sd_news": ("State of South Dakota – News (report of sale)",
                "https://news.sd.gov/news?id=news_kb_article_view&sys_id=ed6685441b9469506e4aa97ae54bcb28"),
    "nd_faq": ("North Dakota – Transportation FAQ", "https://www.nd.gov/faq/transportation-faq"),
    "ak_dmv": ("Alaska DMV – Selling a vehicle in Alaska", "https://dmv.alaska.gov/vehicle-services/selling-a-vehicle-in-alaska/"),
    "ak_dmv_ligne": ("Alaska DMV – Report the sale or transfer of a vehicle", "https://online.dmv.alaska.gov/dos/VehicleTransfer/VehicleTransfer"),
    "vt_manuel": ("Vermont DMV – Driver's manual", "https://dmv.vermont.gov/sites/dmv/files/documents/VN-007-Drivers_Manual.pdf"),
    "vt_titre": ("Vermont DMV – Title", "https://dmv.vermont.gov/tax-title/vehicle-title"),
    "wy_loi": ("Wyoming Legislature – Enrolled Act SF0039 (2025), certificates of title", "https://www.wyoleg.gov/2025/Enroll/SF0039.pdf"),
    "wy_statuts": ("Wyoming Statutes – Title 31, certificates of title",
                   "https://statutes.wyoleg.gov/NXT/gateway.dll/2026%20Wyoming%20Statutes/2026%20Titles/1677/1681/1682"),
    "dc_dmv": ("DC DMV – Selling a vehicle", "https://dmv.dc.gov/page/selling-vehicle"),
    "dc_dmv_plaques": ("DC DMV – Tag surrender", "https://dmv.dc.gov/service/tag-surrender"),
})
SUBDIVISIONS["US"].update({
    "DE": ("Delaware", [
        _r(_("Titre signé et déclaration de vente du vendeur"),
           _("Vendeur et acheteur signent le titre (tous les vendeurs si le titre porte « AND »). Le vendeur "
             "remplit la déclaration de vente (Seller's Report of Sale, partie détachable au bas du titre) avec le "
             "nom et l'adresse de l'acheteur, la date et l'heure de la vente, et l'envoie à DMV. DMV recommande de "
             "faire le transfert ensemble dans un de ses bureaux."),
           ["de_dmv"]),
        _r(_("Plaque (acheteur hors de l'État)"),
           _("Quand le véhicule est vendu à un acheteur d'un autre État, la plaque est retirée et rendue à DMV."),
           ["de_dmv_conseils"]),
    ]),
    "SD": ("South Dakota", [
        _r(_("Plaques au vendeur et déclaration de vente"),
           _("Les plaques restent à leur propriétaire. Le vendeur déclare la vente (report of sale, formulaire "
             "1024 ou portail en ligne), dans les 15 jours de la vente selon l'État."),
           ["sd_dor", "sd_news"]),
        _r(_("Titre, acte de vente et permis du vendeur"),
           _("En plus du titre, le vendeur devrait remettre un acte de vente. Il dispose de 45 jours pour "
             "remettre le titre et peut imprimer pour l'acheteur un permis de circulation (seller's permit) "
             "valable 45 jours."),
           ["sd_dor", "sd_dor_services"]),
    ]),
    "ND": ("North Dakota", [
        _r(_("Titre, kilométrage, déclaration de dommages"),
           _("Le vendeur signe et date la partie 1 du titre, avec le nom de l'acheteur, le prix et la date. Le "
             "kilométrage est exigé pour un véhicule de moins de 10 ans, et la déclaration de dommages (SFN 18609) "
             "pour un véhicule de moins de 9 ans."),
           ["nd_faq"]),
        _r(_("Plaques"),
           _("Le vendeur retire les plaques ; le véhicule est alors considéré comme non immatriculé."),
           ["nd_faq"]),
    ]),
    "AK": ("Alaska", [
        _r(_("Titre remis à la livraison et avis de vente"),
           _("Le vendeur remet le titre signé à l'acheteur à la livraison du véhicule (tous les propriétaires "
             "signent si le titre porte « AND »). Il doit notifier le transfert à DMV : avis de vente (Notice of "
             "Vehicle Sale) attaché au bas du titre, ou déclaration en ligne."),
           ["ak_dmv", "ak_dmv_ligne"]),
    ]),
    "VT": ("Vermont", [
        _r(_("Acte de vente, titre, kilométrage, plaques"),
           _("Le vendeur remet un acte de vente (nom de l'acheteur, signature du vendeur, date, année, marque, "
             "numéro de série, prix) et signe le dos du titre avec le nom et l'adresse du nouveau propriétaire, le "
             "kilométrage et la date. La déclaration de kilométrage est signée par les deux parties pour les "
             "véhicules de 2011 et plus récents. Il retire ses plaques."),
           ["vt_manuel"]),
        _r(_("Véhicule de 2009 ou plus ancien"),
           _("Pas de titre obligatoire : le certificat d'immatriculation du Vermont vaut preuve de propriété ; le "
             "vendeur le remet à l'acheteur avec un acte de vente signé."),
           ["vt_titre"]),
    ]),
    "WY": ("Wyoming", [
        _r(_("Cession du titre devant notaire"),
           _("La cession et la garantie de titre, avec l'état des gages, sont signées et datées par le "
             "propriétaire devant un officier notarial, puis remises à l'acheteur. Le titre se demande au bureau "
             "du County Clerk."),
           ["wy_loi", "wy_statuts"]),
    ]),
    "DC": ("District of Columbia", [
        _r(_("Plaques et titre"),
           _("Le vendeur retire ses plaques (tags) et les rend à DC DMV s'il ne les reporte pas sur un autre "
             "véhicule, avant de résilier son assurance pour éviter des frais. Il remet à l'acheteur le titre "
             "correctement signé."),
           ["dc_dmv", "dc_dmv_plaques"]),
    ]),
})


def subdivision(vente, pays):
    """Code de l'État (États-Unis) ou de la province (Canada) d'immatriculation du véhicule, ou ""."""
    ex = getattr(vente, "exemplaire", None)
    if ex is None:
        return ""
    champ = "etat_us" if pays == "US" else "region_plaque"
    return (getattr(ex, champ, "") or "").upper()


def pays_immatriculation(vente):
    """Code ISO du pays d'immatriculation du véhicule vendu (exemplaire.pays porte le nom : « Belgique ») ou ""."""
    nom = getattr(getattr(vente, "exemplaire", None), "pays", "") or ""
    if not nom:
        return ""
    if len(nom) == 2 and nom.upper() in REGLES:
        return nom.upper()
    try:
        from voiture.voiture_exemplaire.models import NomPays
        for membre in NomPays:
            if membre.value == nom:
                return membre.name
    except Exception:
        pass
    return ""


def _ligne(r, region=None, libelle_region=None):
    return {
        "titre": r["titre"], "texte": r["texte"],
        "region": libelle_region or REGIONS.get(r["region"]),
        "concerne": region is not None and r["region"] == region,
        "sources": [{"libelle": SOURCES[s][0], "url": SOURCES[s][1]} for s in r["sources"]],
    }


def _presenter(pays, region=None, code_subdivision=None):
    """Fiche d'un pays. États-Unis / Canada : règles de l'État ou de la province donnés, sinon de tous ceux
    qui sont documentés (chaque règle porte alors le nom de l'État)."""
    titre, regles = REGLES[pays]
    fiche = {"pays": pays, "titre": titre, "regles": [_ligne(r, region) for r in regles]}
    if pays in SUBDIVISIONS:
        etats = SUBDIVISIONS[pays]
        fiche["subdivisions"] = [nom for nom, _regles in etats.values()]
        if code_subdivision in etats:
            nom, regles_etat = etats[code_subdivision]
            fiche["subdivision"] = nom
            fiche["regles"] += [_ligne(r) for r in regles_etat]
        elif code_subdivision is None:
            for nom, regles_etat in etats.values():
                fiche["regles"] += [_ligne(r, libelle_region=nom) for r in regles_etat]
        else:
            fiche["subdivision_manquante"] = code_subdivision or True
    return fiche


def regles_vente(pays, vente=None):
    """Règles du pays d'immatriculation du véhicule (à défaut `pays`, celui de la société) ; None si non documenté."""
    immat = pays_immatriculation(vente) if vente is not None else ""
    pays = (immat or pays or "").upper()
    if pays not in REGLES:
        return None
    region = region_acheteur(vente) if (pays == "BE" and vente is not None) else None
    code = (subdivision(vente, pays) if vente is not None else "") if pays in SUBDIVISIONS else None
    fiche = _presenter(pays, region, code)
    fiche["region"] = REGIONS.get(region)
    fiche["par_immatriculation"] = bool(immat)
    return fiche


def autres_pays(pays, vente=None):
    pays = ((pays_immatriculation(vente) if vente is not None else "") or pays or "").upper()
    return [_presenter(p) for p in REGLES if p != pays]


def _annees(depuis, jusque):
    if not depuis or not jusque:
        return None
    return jusque.year - depuis.year - ((jusque.month, jusque.day) < (depuis.month, depuis.day))


def alertes_regles(vente, pays):
    """Alertes sur les documents exigés par le pays de la société (niveaux « attention » et « info »)."""
    A = []
    pays = (pays_immatriculation(vente) or pays or "").upper()      # formalités du pays d'immatriculation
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
