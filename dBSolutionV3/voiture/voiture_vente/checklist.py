"""
Check-list de l'état d'un véhicule d'occasion (Belgique) : annexe obligatoire au contrat de vente conclu entre un
professionnel et un consommateur – arrêté royal du 5 avril 2019 relatif aux contrats de vente de véhicules
automoteurs (Moniteur belge du 8 mai 2019, numac 2019040907), rubriques A à J, 113 points. Chaque point se coche
« bon état », « traces d'usure » ou « à réparer ».
"""
from django.utils.translation import gettext_lazy as _

RUBRIQUES = [
    ("A", _("Données d'identification"), [
        _("Plaquette du constructeur"), _("Frappe à froid sur le châssis"), _("Compteur kilométrique"),
        _("Certificat d'immatriculation"), _("Certificat de conformité (COC)"), _("Certificat de contrôle technique"),
        _("Carnet d'entretien")]),
    ("B", _("Organes"), [
        _("Moteur"), _("Boîte de vitesses"), _("Embrayage"), _("Transmission"), _("Soufflets"), _("Échappement"),
        _("Carburateur, système d'injection et pompe"), _("Batterie"), _("Radiateur"), _("Alternateur"),
        _("Démarreur"), _("Courroies d'entraînement d'accessoires"), _("Courroie de distribution"),
        _("Pompe à eau")]),
    ("C", _("Roues et pneumatiques"), [
        _("État des pneus"), _("Roue de secours"), _("Cric"), _("Kit de réparation des pneus")]),
    ("D", _("Éclairage et signalisation"), [
        _("Feux de croisement"), _("Feux de route"), _("Feux antibrouillard avant"), _("Feux additionnels"),
        _("Feux de position"), _("Feux indicateurs de direction"), _("Feux de détresse"),
        _("Feux arrière et feux stop"), _("Feu de plaque arrière"), _("Feux de brouillard arrière"),
        _("Feux de recul"), _("Catadioptres arrière"), _("Avertisseur sonore"),
        _("Tableau de bord : éclairage et témoins")]),
    ("E", _("Équipements"), [
        _("Essuie-glace avant"), _("Lave-glace avant"), _("Essuie-glace arrière"), _("Lave-glace arrière"),
        _("Rétroviseurs extérieurs"), _("Rétroviseur intérieur"), _("Sièges"), _("Ceintures"),
        _("Volant de direction"), _("Extincteur"), _("Trousse de secours"), _("Climatisation"),
        _("Installation audio"), _("Installation navigation"), _("Vitres électriques"), _("Verrouillage centralisé"),
        _("Toit ouvrant"), _("Support roue de secours"), _("Dispositif d'attelage"), _("Triangle de secours"),
        _("Système d'alarme"), _("Connexion Bluetooth")]),
    ("F", _("Vitrage - carrosserie"), [
        _("Pare-brise"), _("Vitrage portes"), _("Lunette arrière"), _("Capot"), _("Capot du coffre"), _("Ailes"),
        _("Portes"), _("Pare-chocs"), _("Boucliers"), _("Caisse - Cabine (véhicule utilitaire)")]),
    ("G", _("Freins - Direction"), [
        _("Frein de service"), _("Frein de stationnement"), _("Réservoir de liquide de freins"), _("Maître-cylindre"),
        _("Assistance de freinage (servo)"), _("Assistance de direction (servo)"), _("État des canalisations"),
        _("Réservoir de direction assistée"), _("Plaquettes de freins"), _("Disques de freins"),
        _("Étriers de frein"), _("Correcteur - Répartiteur de freinage"), _("Câble du frein de stationnement"),
        _("Crémaillère - boîtier de direction"), _("Biellette - timonerie de direction"),
        _("Rotules - articulations de direction"), _("Systèmes antiblocage (ABS)"),
        _("Programme de stabilisation électronique (ESP)"), _("Système Start/stop")]),
    ("H", _("Liaisons au sol - Essieux"), [
        _("Train avant"), _("Train arrière"), _("Ressorts"), _("Sphères"), _("État des amortisseurs"),
        _("Fusées de roue"), _("Moyeux de roue"), _("Roulements de roue"), _("Triangles"),
        _("Tirants de suspension"), _("Silentblocs"), _("Rotules"), _("Barre(s) stabilisatrice(s)"),
        _("Silentblocs de traverses")]),
    ("I", _("Structure - Carrosserie"), [
        _("Longeron - traverse"), _("Plancher"), _("Berceaux"), _("Passages de roue"), _("Montants"), _("Coque"),
        _("Châssis"), _("Soubassement")]),
    ("J", _("Pollution"), [_("Test émissions à l'échappement")]),
]


def rubriques_numerotees():
    """[(lettre, titre, [(numéro, libellé), …])] : numérotation continue de 1 à 113."""
    resultat, n = [], 0
    for lettre, titre, points in RUBRIQUES:
        numerotes = []
        for libelle in points:
            n += 1
            numerotes.append((n, libelle))
        resultat.append((lettre, titre, numerotes))
    return resultat
