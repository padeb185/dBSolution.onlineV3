import 'package:material_ui/material_ui.dart';

import '../l10n/langue.dart';
import '../l10n/unites.dart';
import '../widgets/format.dart';
import '../widgets/icone_couleur.dart';
import 'paiement.dart';
import 'pays.dart';

/// Type de champ d'un formulaire générique.
enum TypeChamp { texte, entier, decimal, date, booleen, choix, image, fichier }

/// Description d'un champ (nom côté API, libellé, type, options).
class Champ {
  const Champ(this.nom, this.libelle, this.type,
      {this.obligatoire = false, this.choix = const {}, this.aide, this.suffixe, this.parDefaut, this.choixDistants,
      this.recherche = false});

  final String nom;
  final String libelle;
  final TypeChamp type;
  final bool obligatoire;

  /// Pour TypeChamp.choix : {code API: libellé}
  final Map<String, String> choix;
  final String? aide;
  final String? suffixe;
  final dynamic parDefaut;

  /// Pour TypeChamp.choix : liste chargée depuis l'API ([{code, libelle}], libellés traduits par le serveur)
  final String? choixDistants;

  /// Pour TypeChamp.choix : champ de saisie qui filtre la liste sur les premières lettres
  /// (une valeur absente de la liste reste acceptée telle que saisie)
  final bool recherche;

  bool get estFichier => type == TypeChamp.image || type == TypeChamp.fichier;
}

/// Ressource de l'API rattachée à un véhicule (pleins, entretiens…) : liste + formulaire génériques.
class Ressource {
  const Ressource({
    required this.chemin,
    required this.titre,
    required this.titreNouveau,
    required this.titreModifier,
    required this.texteVide,
    required this.texteSupprimer,
    required this.icone,
    required this.champs,
    required this.titreLigne,
    required this.sousTitreLigne,
    this.montantLigne,
    this.params = const {},
    this.iconeLigne,
    this.modifiable,
    this.bronze = false,
    this.image,
  });

  /// Icône en couleurs (assets/icones/<image>.png), sinon [icone]
  final String? image;

  Widget iconeCouleur({double taille = 24}) =>
      image == null ? Icon(icone, size: taille) : IconeCouleur(image!, taille: taille, repli: icone);

  final String chemin; // ex. "pleins"
  final String titre; // ex. "Pleins"
  final String titreNouveau; // ex. "Nouveau plein"
  final String titreModifier; // ex. "Modifier le plein"
  final String texteVide; // ex. "Aucun plein pour l'instant."
  final String texteSupprimer; // ex. "Supprimer ce plein ?"
  final IconData icone;
  final List<Champ> champs;
  /// Lignes de la liste (unités du véhicule : km / mi, L / gal)
  final String Function(Map<String, dynamic>, Unites) titreLigne;
  final String Function(Map<String, dynamic>, Unites) sousTitreLigne;
  final String Function(Map<String, dynamic>)? montantLigne;
  /// Paramètres supplémentaires de la liste (ex. historique=1)
  final Map<String, String> params;
  /// Icône propre à une ligne (sinon l'icône de la ressource)
  final IconData Function(Map<String, dynamic>)? iconeLigne;
  /// Une ligne venant d'une autre ressource (plein, entretien…) ne se modifie pas ici
  final bool Function(Map<String, dynamic>)? modifiable;
  /// Réservée aux formules payantes (Bronze minimum)
  final bool bronze;
}

/// Essieu des disques et plaquettes remplacés (prévision d'entretien)
Map<String, String> get essieux => {
  'avant': t('Avant'),
  'arriere': t('Arrière'),
  'les_deux': t('Avant et arrière'),
};

Map<String, String> get typesEntretien => {
  'revision': t('Révision / entretien périodique'),
  'vidange': t('Vidange'),
  'pneus': t('Pneus'),
  'freins': t('Freins'),
  'distribution': t('Distribution'),
  'batterie': t('Batterie'),
  'climatisation': t('Climatisation'),
  'controle_technique': t('Contrôle technique'),
  'carrosserie': t('Carrosserie'),
  'reparation': t('Réparation'),
  'autre': t('Autre'),
};

Map<String, String> get typesDocument => {
  'assurance': t('Assurance'),
  'controle_technique': t('Contrôle technique'),
  'carte_grise': t('Certificat d\'immatriculation (carte grise)'),
  'coc': t('Certificat de conformité (COC)'),
  'facture_achat': t('Facture d\'achat'),
  'autre': t('Autre'),
};

Map<String, String> get categoriesDepense => {
  'taxe': t('Taxe de circulation / vignette'),
  'assurance': t('Assurance'),
  'parking': t('Parking / péage'),
  'lavage': t('Lavage'),
  'accessoire': t('Accessoires / équipements'),
  'amende': t('Amende'),
  'financement': t('Crédit / leasing'),
  'adblue': t('AdBlue'),
  'autre': t('Autre'),
};

/// Carburants d'un plein (code API → libellé)
Map<String, String> get carburants => {
  'sp95': t('Essence SP95 (E5)'),
  'sp95_e10': t('Essence SP95-E10'),
  'sp98': t('Essence SP98 (Super Plus)'),
  'sp102': t('Essence 102 (Ultimate 102)'),
  'diesel': t('Diesel (B7)'),
  'diesel_premium': t('Diesel premium (Diesel+)'),
  'hvo': t('HVO (diesel renouvelable, XTL)'),
  'e85': t('Éthanol E85 (superéthanol)'),
  'gpl': t('GPL (LPG)'),
  'gnc': t('GNC (CNG)'),
  'electricite': t('Électricité'),
};


/// Carburant proposé pour un nouveau plein, d'après l'énergie du véhicule.
String carburantParDefaut(String? energie) => switch (energie) {
      'diesel' => 'diesel',
      'gpl' => 'gpl',
      'gnc' => 'gnc',
      // Véhicule électrique : ses recharges sont à part (ressource « recharges »)
      _ => 'sp95',
    };

/// Carburants proposés pour un plein (la recharge électrique est à part)
Map<String, String> get carburantsPlein =>
    {for (final e in carburants.entries) if (e.key != 'electricite') e.key: e.value};

/// Carburant restant dans le réservoir au moment du plein
Map<String, String> get niveauxCarburant => {
  '3/4': '¾',
  '1/2': '½',
  '1/4': '¼',
  'reserve': t('Réserve'),
  'fin_reserve': t('Fin de réserve'),
};

/// Batterie restante au moment de la recharge
Map<String, String> get niveauxBatterie => {
  '3/4': '¾',
  '1/2': '½',
  '1/4': '¼',
  'minimum': t('Au minimum'),
};

Map<String, String> get lieuxRecharge => {
  'domicile': t('Domicile'),
  'travail': t('Travail'),
  'borne': t('Borne publique (AC)'),
  'rapide': t('Borne rapide (DC)'),
};

Map<String, String> get energies => {
  'essence': t('Essence'),
  'diesel': t('Diesel'),
  'hybride': t('Hybride'),
  'phev': t('Hybride rechargeable'),
  'electrique': t('Électrique'),
  'gpl': t('GPL'),
  'gnc': t('GNC'),
};

Ressource get pleins => Ressource(
  chemin: 'pleins',
  titre: t('Pleins'),
  titreNouveau: t('Nouveau plein'),
  titreModifier: t('Modifier le plein'),
  texteVide: t('Aucun plein pour l\'instant.'),
  texteSupprimer: t('Supprimer ce plein ?'),
  icone: Icons.local_gas_station,
  image: 'pompe_a_essence',
  champs: [
    Champ('date', t('Date'), TypeChamp.date, obligatoire: true),
    Champ('carburant', t('Carburant'), TypeChamp.choix, obligatoire: true, choix: carburantsPlein),
    // Pays de la station : taux de TVA proposé (voir FormulaireEcran)
    Champ('pays', t('Pays de la station'), TypeChamp.choix, obligatoire: true, choix: paysImmatriculation),
    Champ('kilometrage', t('Kilométrage'), TypeChamp.entier, obligatoire: true, suffixe: 'km'),
    // Unité affichée selon le carburant choisi (L, kWh, kg) : voir FormulaireEcran
    Champ('quantite', t('Quantité'), TypeChamp.decimal, obligatoire: true, suffixe: 'L'),
    Champ('montant', t('Montant payé TVAC'), TypeChamp.decimal, obligatoire: true, suffixe: '€'),
    Champ('taux_tva', t('Taux de TVA'), TypeChamp.decimal, suffixe: '%',
        aide: t('Taux du pays de la station, modifiable.')),
    Champ('niveau_restant', t('Carburant restant'), TypeChamp.choix, choix: niveauxCarburant,
        aide: t('Niveau dans le réservoir avant le plein.')),
    Champ('plein_complet', t('Plein complet'), TypeChamp.booleen,
        parDefaut: true, aide: t('Nécessaire pour calculer la consommation.')),
    Champ('station', t('Station'), TypeChamp.texte),
    Champ('carte', t('Carte carburant / recharge'), TypeChamp.choix,
        choixDistants: 'cartes/choix/?famille=carburant&vehicule={vehicule}',
        aide: t('Carte utilisée pour payer (rapport des cartes).')),
    Champ('ticket', t('Photo du ticket'), TypeChamp.image),
    Champ('remarques', t('Remarques'), TypeChamp.texte),
  ],
  titreLigne: (p, u) => '${nombre(u.depuisQuantite(enDouble(p['quantite']) ?? 0, p['carburant'] as String?))} '
      '${u.symboleQuantite(p['carburant'] as String?)} – ${euros(p['montant'])}',
  sousTitreLigne: (p, u) => [
    if (p['carburant'] != null) carburants[p['carburant']] ?? p['carburant'],
    if ((p['niveau_restant'] ?? '').toString().isNotEmpty)
      t('restant : {niveau}', {'niveau': niveauxCarburant[p['niveau_restant']] ?? p['niveau_restant']}),
    if ((p['station'] ?? '').toString().isNotEmpty) p['station'],
    dateFr(p['date']),
    km(p['kilometrage'], u),
    if ((p['pays'] ?? '').toString().isNotEmpty) p['pays'],
    if (p['montant_tva'] != null) t('TVA {taux} % : {montant}', {'taux': nombre(p['taux_tva'], decimales: 1), 'montant': euros(p['montant_tva'])}),
    if (p['prix_unitaire'] != null)
      '${nombre(u.prixParQuantite(enDouble(p['prix_unitaire']) ?? 0, p['carburant'] as String?), decimales: 3)} '
          '€/${u.symboleQuantite(p['carburant'] as String?)}',
  ].join(' · '),
);

/// Recharges électriques (à part des pleins) : kWh, lieu, batterie début / fin
Ressource get recharges => Ressource(
  chemin: 'recharges',
  titre: t('Recharges'),
  titreNouveau: t('Nouvelle recharge'),
  titreModifier: t('Modifier la recharge'),
  texteVide: t('Aucune recharge pour l\'instant.'),
  texteSupprimer: t('Supprimer cette recharge ?'),
  icone: Icons.ev_station,
  image: 'electricite',
  champs: [
    Champ('date', t('Date'), TypeChamp.date, obligatoire: true),
    Champ('lieu_recharge', t('Lieu de recharge'), TypeChamp.choix, choix: lieuxRecharge),
    Champ('pays', t('Pays de la recharge'), TypeChamp.choix, obligatoire: true, choix: paysImmatriculation),
    Champ('kilometrage', t('Kilométrage'), TypeChamp.entier, obligatoire: true, suffixe: 'km'),
    Champ('quantite', t('Énergie rechargée'), TypeChamp.decimal, obligatoire: true, suffixe: 'kWh'),
    Champ('montant', t('Montant payé TVAC'), TypeChamp.decimal, obligatoire: true, suffixe: '€'),
    Champ('taux_tva', t('Taux de TVA'), TypeChamp.decimal, suffixe: '%',
        aide: t('Taux du pays de la recharge, modifiable.')),
    Champ('niveau_restant', t('Batterie restante'), TypeChamp.choix, choix: niveauxBatterie,
        aide: t('Niveau de la batterie avant la recharge.')),
    Champ('plein_complet', t('Recharge complète'), TypeChamp.booleen,
        parDefaut: true, aide: t('Nécessaire pour calculer la consommation.')),
    Champ('station', t('Borne / opérateur'), TypeChamp.texte),
    Champ('carte', t('Carte carburant / recharge'), TypeChamp.choix,
        choixDistants: 'cartes/choix/?famille=electricite&vehicule={vehicule}',
        aide: t('Carte utilisée pour payer (rapport des cartes).')),
    Champ('ticket', t('Photo du ticket'), TypeChamp.image),
    Champ('remarques', t('Remarques'), TypeChamp.texte),
  ],
  titreLigne: (p, u) => '${nombre(p['quantite'])} kWh – ${euros(p['montant'])}',
  sousTitreLigne: (p, u) => [
    if ((p['lieu_recharge'] ?? '').toString().isNotEmpty) lieuxRecharge[p['lieu_recharge']] ?? p['lieu_recharge'],
    if ((p['station'] ?? '').toString().isNotEmpty) p['station'],
    dateFr(p['date']),
    km(p['kilometrage'], u),
    if ((p['niveau_restant'] ?? '').toString().isNotEmpty)
      t('batterie : {niveau}', {'niveau': niveauxBatterie[p['niveau_restant']] ?? p['niveau_restant']}),
    if (p['prix_unitaire'] != null) '${nombre(p['prix_unitaire'], decimales: 3)} €/kWh',
  ].join(' · '),
);

Ressource get entretiens => Ressource(
  chemin: 'entretiens',
  titre: t('Entretiens'),
  titreNouveau: t('Nouvel entretien'),
  titreModifier: t('Modifier l\'entretien'),
  texteVide: t('Aucun entretien pour l\'instant.'),
  texteSupprimer: t('Supprimer cet entretien ?'),
  icone: Icons.build,
  image: 'entretien',
  champs: [
    Champ('date', t('Date'), TypeChamp.date, obligatoire: true),
    Champ('type', t('Type'), TypeChamp.choix, obligatoire: true, choix: typesEntretien, parDefaut: 'revision'),
    Champ('kilometrage', t('Kilométrage'), TypeChamp.entier, suffixe: 'km'),
    Champ('gros_entretien', t('Gros entretien (grande révision)'), TypeChamp.booleen,
        aide: t('Révision / vidange : filtres à air, habitacle et carburant, bougies… en plus de la vidange.')),
    Champ('essieu', t('Essieu (freins)'), TypeChamp.choix, choix: essieux,
        aide: t('Freins : disques et plaquettes remplacés à l\'avant, à l\'arrière ou les deux (rappels 60 000 / 80 000 km).')),
    Champ('description', t('Description'), TypeChamp.texte),
    Champ('garage', t('Garage'), TypeChamp.texte),
    Champ('pieces', t('Pièces TVAC'), TypeChamp.decimal, suffixe: '€'),
    Champ('main_oeuvre', t('Main-d\'œuvre TVAC'), TypeChamp.decimal, suffixe: '€'),
    Champ('montant', t('Total TVAC'), TypeChamp.decimal, suffixe: '€', parDefaut: '0',
        aide: t('Calculé à partir des pièces et de la main-d\'œuvre (ou à saisir directement).')),
    Champ('facture', t('Facture (PDF ou photo)'), TypeChamp.fichier),
  ],
  titreLigne: (e, u) => typesEntretien[e['type']] ?? e['type'].toString(),
  sousTitreLigne: (e, u) => [
    dateFr(e['date']),
    if (e['kilometrage'] != null) km(e['kilometrage'], u),
    if ((e['garage'] ?? '').toString().isNotEmpty) e['garage'],
    if (e['pieces'] != null || e['main_oeuvre'] != null)
      t('pièces {pieces} · main-d\'œuvre {mo}', {'pieces': euros(e['pieces'] ?? 0), 'mo': euros(e['main_oeuvre'] ?? 0)}),
  ].join(' · '),
  montantLigne: (e) => euros(e['montant']),
);

Ressource get rappels => Ressource(
  chemin: 'rappels',
  titre: t('Rappels'),
  titreNouveau: t('Nouveau rappel'),
  titreModifier: t('Modifier le rappel'),
  texteVide: t('Aucun rappel pour l\'instant.'),
  texteSupprimer: t('Supprimer ce rappel ?'),
  icone: Icons.notifications_active,
  image: 'cloche',
  champs: [
    Champ('libelle', t('Libellé'), TypeChamp.texte, obligatoire: true),
    Champ('type_entretien', t('Type d\'entretien'), TypeChamp.choix,
        choix: typesEntretien, aide: t('Un entretien de ce type encodé ensuite relance automatiquement le rappel.')),
    Champ('echeance_date', t('Échéance (date)'), TypeChamp.date),
    Champ('echeance_km', t('Échéance (kilométrage)'), TypeChamp.entier, suffixe: 'km'),
    Champ('intervalle_mois', t('Répéter tous les'), TypeChamp.entier, suffixe: t('mois')),
    Champ('intervalle_km', t('Répéter tous les'), TypeChamp.entier, suffixe: 'km'),
    Champ('actif', t('Actif'), TypeChamp.booleen, parDefaut: true),
  ],
  titreLigne: (r, u) => r['libelle'].toString(),
  sousTitreLigne: (r, u) => [
    if (r['echeance_date'] != null) dateFr(r['echeance_date']),
    if (r['echeance_km'] != null) km(r['echeance_km'], u),
  ].join(t(' ou ')),
);

/// Mode de paiement d'une assurance (vide : montant payé une fois)
Map<String, String> get modesPaiement => {'mensuel': t('Mensuel'), 'annuel': t('Annuel')};

Ressource get documents => Ressource(
  chemin: 'documents',
  titre: t('Documents'),
  titreNouveau: t('Nouveau document'),
  titreModifier: t('Modifier le document'),
  texteVide: t('Aucun document pour l\'instant.'),
  texteSupprimer: t('Supprimer ce document ?'),
  icone: Icons.description,
  image: 'assurance_voiture',
  champs: [
    Champ('type', t('Type'), TypeChamp.choix, obligatoire: true, choix: typesDocument, parDefaut: 'assurance'),
    Champ('titre', t('Titre'), TypeChamp.texte),
    Champ('organisme', t('Organisme (assureur, centre…)'), TypeChamp.texte),
    Champ('numero', t('Numéro (police, certificat…)'), TypeChamp.texte),
    Champ('date_debut', t('Valable du'), TypeChamp.date),
    Champ('date_expiration', t('Valable jusqu\'au'), TypeChamp.date,
        aide: t('Un rappel est créé automatiquement à l\'échéance.')),
    Champ('mode_paiement', t('Mode de paiement'), TypeChamp.choix, choix: modesPaiement,
        aide: t('Assurance : prime payée chaque mois ou chaque année.')),
    Champ('montant', t('Montant (prime, redevance…)'), TypeChamp.decimal, suffixe: '€'),
    Champ('fichier', t('Fichier (PDF ou photo)'), TypeChamp.fichier),
  ],
  titreLigne: (d, u) => [typesDocument[d['type']] ?? d['type_libelle'], d['titre']]
      .where((x) => x != null && x.toString().isNotEmpty)
      .join(' – '),
  sousTitreLigne: (d, u) => [
    if ((d['organisme'] ?? '').toString().isNotEmpty) d['organisme'],
    if (d['date_expiration'] != null) t('jusqu\'au {date}', {'date': dateFr(d['date_expiration'])}),
    // Prime : l'autre périodicité (mensuel → par an, annuel → par mois)
    if (d['mode_paiement'] == 'mensuel' && d['prime_annuelle'] != null)
      t('{montant} / an', {'montant': euros(d['prime_annuelle'])}),
    if (d['mode_paiement'] == 'annuel' && d['prime_mensuelle'] != null)
      t('{montant} / mois', {'montant': euros(d['prime_mensuelle'])}),
  ].join(' · '),
  montantLigne: (d) => d['montant'] == null
      ? ''
      : switch (d['mode_paiement']) {
          'mensuel' => t('{montant} / mois', {'montant': euros(d['montant'])}),
          'annuel' => t('{montant} / an', {'montant': euros(d['montant'])}),
          _ => euros(d['montant']),
        },
);

Ressource get depenses => Ressource(
  chemin: 'depenses',
  titre: t('Autres dépenses'),
  titreNouveau: t('Nouvelle dépense'),
  titreModifier: t('Modifier la dépense'),
  texteVide: t('Aucune dépense pour l\'instant.'),
  texteSupprimer: t('Supprimer cette dépense ?'),
  icone: Icons.receipt_long,
  image: 'ventes_details',
  champs: [
    Champ('date', t('Date'), TypeChamp.date, obligatoire: true),
    Champ('categorie', t('Catégorie'), TypeChamp.choix, obligatoire: true, choix: categoriesDepense, parDefaut: 'taxe'),
    Champ('libelle', t('Libellé'), TypeChamp.texte),
    Champ('montant', t('Montant'), TypeChamp.decimal, obligatoire: true, suffixe: '€'),
  ],
  titreLigne: (d, u) => categoriesDepense[d['categorie']] ?? d['categorie'].toString(),
  sousTitreLigne: (d, u) => [dateFr(d['date']), if ((d['libelle'] ?? '').toString().isNotEmpty) d['libelle']].join(' · '),
  montantLigne: (d) => euros(d['montant']),
);

/// Familles des types de maintenance (regroupement du choix ; « Autres » en dernier)
Map<String, String> get famillesMaintenance => {
  'entretien': t('Entretien périodique'),
  'moteur': t('Moteur'),
  'transmission': t('Boîte et transmission'),
  'freinage': t('Freinage'),
  'roues': t('Pneus, trains roulants et suspension'),
  'echappement': t('Échappement et dépollution'),
  'electricite': t('Électricité et électronique'),
  'confort': t('Climatisation et confort'),
  'securite': t('Sécurité'),
  'carrosserie': t('Carrosserie et nettoyage'),
  'autres': t('Autres'),
};

/// Maintenances par un garage (comme les maintenances externes de dBSolution) : pièces et main-d'œuvre
/// HTVA séparées pour les statistiques ; TVA du pays et totaux calculés par le serveur. Formule Bronze.
Ressource get maintenances => Ressource(
  chemin: 'maintenances',
  titre: t('Maintenances'),
  titreNouveau: t('Nouvelle maintenance'),
  titreModifier: t('Modifier la maintenance'),
  texteVide: t('Aucune maintenance pour l\'instant.'),
  texteSupprimer: t('Supprimer cette maintenance ?'),
  icone: Icons.car_repair,
  image: 'outils',
  bronze: true,
  champs: [
    Champ('date', t('Date de la facture'), TypeChamp.date, obligatoire: true),
    Champ('type_maintenance', t('Type de maintenance'), TypeChamp.choix,
        obligatoire: true, parDefaut: 'entretien', choixDistants: 'maintenances/types/'),
    Champ('gros_entretien', t('Gros entretien (grande révision)'), TypeChamp.booleen,
        aide: t('Entretien / check-up : filtres à air, habitacle et carburant, bougies… en plus de la vidange.')),
    Champ('essieu', t('Essieu (freins)'), TypeChamp.choix, choix: essieux,
        aide: t('Freins : disques et plaquettes remplacés à l\'avant, à l\'arrière ou les deux (rappels 60 000 / 80 000 km).')),
    Champ('garage', t('Garage'), TypeChamp.texte),
    Champ('numero_facture', t('Numéro de facture du garage'), TypeChamp.texte),
    Champ('kilometrage', t('Kilométrage'), TypeChamp.entier, suffixe: 'km'),
    Champ('pieces_htva', t('Pièces HTVA'), TypeChamp.decimal, suffixe: '€', parDefaut: '0'),
    Champ('main_oeuvre_htva', t('Main-d\'œuvre HTVA'), TypeChamp.decimal, suffixe: '€', parDefaut: '0'),
    Champ('pays', t('Pays de la TVA'), TypeChamp.choix, choix: paysImmatriculation),
    Champ('taux_tva', t('Taux de TVA'), TypeChamp.decimal, suffixe: '%',
        aide: t('Repris automatiquement du pays, modifiable.')),
    Champ('description', t('Description des travaux'), TypeChamp.texte),
    Champ('facture', t('Facture (PDF ou photo)'), TypeChamp.fichier),
  ],
  titreLigne: (m, u) => (m['type_libelle'] ?? m['type_maintenance']).toString(),
  sousTitreLigne: (m, u) => [
    dateFr(m['date']),
    if ((m['garage'] ?? '').toString().isNotEmpty) m['garage'],
    if (m['kilometrage'] != null) km(m['kilometrage'], u),
    t('pièces {pieces} · main-d\'œuvre {mo}',
        {'pieces': euros(m['total_pieces_tvac']), 'mo': euros(m['total_main_oeuvre_tvac'])}),
  ].join(' · '),
  montantLigne: (m) => euros(m['total_tvac']),
);

/// Usage du véhicule : règles de TVA et de déductibilité
Map<String, String> get typesVehicule => {
  'personnel': t('Personnel'),
  'utilitaire': t('Utilitaire'),
  'societe': t('Société'),
  'location': t('Location'),
  'vtc': t('VTC / taxi'),
};

Map<String, String> get positionsPneus => {
  'les_deux': t('Avant et arrière'),
  'avant': t('Avant'),
  'arriere': t('Arrière'),
};
Map<String, String> get montesPneus => {'premiere': t('Première monte'), 'seconde': t('Seconde monte')};
Map<String, String> get typesPneus => {
  'ete': t('Été'),
  'hiver': t('Hiver'),
  '4saisons': t('4 saisons'),
  'pluie': t('Pluie'),
  'semi_slick': t('Semi-slick'),
  'slick': t('Slick'),
};

/// Pneus (formulaire ; la liste est l'onglet Pneus). Même monte et même essieu qu'un train actif : remplacement.
Ressource get pneus => Ressource(
  chemin: 'pneus',
  titre: t('Pneus'),
  titreNouveau: t('Nouveaux pneus'),
  titreModifier: t('Modifier les pneus'),
  texteVide: t('Aucun pneu enregistré.'),
  texteSupprimer: t('Supprimer ce train de pneus ?'),
  icone: Icons.tire_repair,
  image: 'pneus',
  champs: [
    Champ('position', t('Essieu'), TypeChamp.choix, obligatoire: true, choix: positionsPneus, parDefaut: 'les_deux'),
    Champ('monte', t('Monte'), TypeChamp.choix, obligatoire: true, choix: montesPneus, parDefaut: 'premiere',
        aide: t('Seconde monte : par exemple les pneus hiver. Même monte et même essieu : les anciens pneus sont remplacés (historique).')),
    Champ('type_pneus', t('Type de pneus'), TypeChamp.choix, obligatoire: true, choix: typesPneus, parDefaut: 'ete'),
    Champ('marque', t('Marque des pneus'), TypeChamp.choix,
        choixDistants: 'pneus/fabricants/', recherche: true),
    Champ('modele', t('Modèle'), TypeChamp.texte),
    Champ('largeur', t('Largeur'), TypeChamp.texte, aide: t('Ex. 205/55 R16 91V : largeur 205, hauteur 55, jante 16, charge 91, vitesse V')),
    Champ('hauteur', t('Hauteur'), TypeChamp.texte),
    Champ('jante', t('Jante (pouces)'), TypeChamp.texte),
    Champ('indice_charge', t('Indice de charge'), TypeChamp.texte),
    Champ('indice_vitesse', t('Indice de vitesse'), TypeChamp.texte),
    Champ('date_montage', t('Date de montage'), TypeChamp.date, obligatoire: true),
    Champ('km_montage', t('Kilométrage au montage'), TypeChamp.entier, suffixe: 'km',
        aide: t('Vide : kilométrage actuel du véhicule.')),
    Champ('monter_maintenant', t('Monter ces pneus maintenant'), TypeChamp.booleen, parDefaut: true,
        aide: t('Les pneus montés sont démontés et leurs kilomètres mémorisés.')),
    Champ('prix', t('Prix TVAC'), TypeChamp.decimal, suffixe: '€',
        aide: t('Avant et arrière : prix total, partagé entre les deux trains.')),
    Champ('remarques', t('Remarques'), TypeChamp.texte),
  ],
  titreLigne: (p, u) => [p['marque'], p['modele']].where((x) => (x ?? '').toString().isNotEmpty).join(' ').isEmpty
      ? (typesPneus[p['type_pneus']] ?? '')
      : [p['marque'], p['modele']].where((x) => (x ?? '').toString().isNotEmpty).join(' '),
  sousTitreLigne: (p, u) => [typesPneus[p['type_pneus']] ?? '', if ((p['taille'] ?? '') != '') p['taille']].join(' · '),
);

Ressource get kilometrages => Ressource(
  chemin: 'kilometrages',
  titre: t('Kilométrages'),
  titreNouveau: t('Nouveau relevé'),
  titreModifier: t('Modifier le relevé'),
  texteVide: t('Aucun relevé pour l\'instant.'),
  texteSupprimer: t('Supprimer ce relevé ?'),
  icone: Icons.speed,
  image: 'compteur',
  champs: [
    Champ('date', t('Date'), TypeChamp.date, obligatoire: true),
    Champ('kilometrage', t('Kilométrage'), TypeChamp.entier, obligatoire: true, suffixe: 'km'),
  ],
  // Historique complet : relevés + kilométrages des pleins, recharges, entretiens et de l'achat
  params: const {'historique': '1'},
  titreLigne: (k, u) => km(k['kilometrage'], u),
  sousTitreLigne: (k, u) => [
    if (k['date'] != null) dateFr(k['date']),
    sourcesKilometrage[k['source']] ?? t('Relevé'),
    if ((k['libelle'] ?? '').toString().isNotEmpty) k['libelle'],
    if (k['ecart'] is num && k['ecart'] > 0) '+${km(k['ecart'], u)}',
  ].join(' · '),
  iconeLigne: (k) => switch (k['source']) {
    'plein' => Icons.local_gas_station,
    'recharge' => Icons.ev_station,
    'entretien' => Icons.build,
    'maintenance' => Icons.car_repair,
    'achat' => Icons.shopping_cart,
    _ => Icons.speed,
  },
  modifiable: (k) => (k['source'] ?? 'releve') == 'releve',
);

/// Origine d'un kilométrage dans l'historique
Map<String, String> get sourcesKilometrage => {
  'releve': t('Relevé'),
  'plein': t('Plein'),
  'recharge': t('Recharge'),
  'entretien': t('Entretien'),
  'maintenance': t('Maintenance'),
  'achat': t('Achat'),
};

/// Ressources affichées en onglets dans la fiche d'un véhicule
List<Ressource> get ressourcesVehicule =>
    [pleins, recharges, entretiens, maintenances, rappels, documents, depenses, kilometrages];

/// Onglets d'un véhicule selon son énergie : pas de pleins pour un électrique,
/// recharges seulement pour un électrique ou un hybride rechargeable.
List<Ressource> ressourcesDe(Map? vehicule) {
  final energie = vehicule?['energie'];
  return [
    for (final r in ressourcesVehicule)
      if (!(r.chemin == 'pleins' && energie == 'electrique') &&
          !(r.chemin == 'recharges' && energie != 'electrique' && energie != 'phev'))
        r,
  ];
}


/// Types de carte carburant / recharge
Map<String, String> get typesCarte => {
  'carburant': t('Carburant'),
  'recharge': t('Recharge électrique'),
  'mixte': t('Carburant et recharge'),
};

/// Cartes carburant / recharge du compte (pas de véhicule : vehiculeId vide dans le formulaire)
Ressource get cartes => Ressource(
  chemin: 'cartes',
  titre: t('Cartes carburant / recharge'),
  titreNouveau: t('Nouvelle carte'),
  titreModifier: t('Modifier la carte'),
  texteVide: t('Aucune carte pour l\'instant.'),
  texteSupprimer: t('Supprimer cette carte ? Les pleins déjà enregistrés sont conservés.'),
  icone: Icons.credit_card,
  image: 'carte_carburant',
  champs: [
    Champ('nom', t('Nom de la carte'), TypeChamp.texte, obligatoire: true),
    Champ('fournisseur', t('Émetteur'), TypeChamp.texte, aide: t('TotalEnergies, Shell, Ionity, employeur…')),
    Champ('type_carte', t('Type'), TypeChamp.choix, obligatoire: true, choix: typesCarte, parDefaut: 'carburant'),
    Champ('numero_fin', t('4 derniers chiffres'), TypeChamp.texte,
        aide: t('Seuls les 4 derniers chiffres sont enregistrés.')),
    Champ('vehicule', t('Véhicule attribué'), TypeChamp.choix, choixDistants: 'vehicules/choix/',
        aide: t('Vide : carte utilisable pour tous vos véhicules.')),
    Champ('date_expiration', t('Date d\'expiration'), TypeChamp.date),
    Champ('plafond_mensuel', t('Plafond mensuel'), TypeChamp.decimal, suffixe: '€'),
    Champ('payee_par_employeur', t('Payée par l\'employeur'), TypeChamp.booleen, parDefaut: false,
        aide: t('Carte de la société : les dépenses ne sont pas à votre charge (exclues du coût au km).')),
    Champ('actif', t('Active'), TypeChamp.booleen, parDefaut: true),
    Champ('remarques', t('Remarques'), TypeChamp.texte),
  ],
  titreLigne: (c, u) => [
    c['nom'],
    if ((c['numero_fin'] ?? '').toString().isNotEmpty) '•••• ${c['numero_fin']}',
    if (libelleReseau(c['reseau'] as String?).isNotEmpty) '(${libelleReseau(c['reseau'] as String?)})',
  ].join(' '),
  sousTitreLigne: (c, u) => [
    typesCarte[c['type_carte']] ?? '',
    if ((c['fournisseur'] ?? '').toString().isNotEmpty) c['fournisseur'],
    if ((c['vehicule_libelle'] ?? '').toString().isNotEmpty) c['vehicule_libelle'],
  ].join(' · '),
);
