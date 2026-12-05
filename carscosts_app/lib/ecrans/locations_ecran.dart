import 'package:image_picker/image_picker.dart';
import 'package:intl/intl.dart';
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../achats/abonnement.dart';
import '../api/api_client.dart';
import '../l10n/langue.dart';
import '../l10n/unites.dart';
import '../widgets/champ_compte.dart';
import '../widgets/champ_pays.dart';
import '../widgets/fichiers.dart';
import '../widgets/format.dart';
import '../widgets/saisie_montant.dart';
import 'formules_ecran.dart';
import 'locations_stats_ecran.dart';

Map<String, String> get statutsLocation => {
      'brouillon': t('Brouillon'),
      'en_cours': t('En cours (véhicule remis)'),
      'terminee': t('Terminée (véhicule rendu)'),
      'annulee': t('Annulée'),
    };

Map<String, String> get tarifsLocation => {
      'jour': t('Prix par jour'),
      'forfait': t('Forfait pour toute la location'),
    };

Map<String, String> get reglesCarburant => {
      'meme_niveau': t('Rendu au même niveau'),
      'plein_plein': t('Pris plein, rendu plein'),
      'inclus': t('Carburant / recharge inclus dans le prix'),
    };

Map<String, String> get modesCaution => {
      'virement': t('Virement'),
      'especes': t('Espèces'),
      'aucune': t('Pas de caution'),
    };

Map<String, String> get modesRestitution => {
      'virement': t('Virement'),
      'especes': t('Espèces'),
    };

Map<String, String> get statutsCaution => {
      'aucune': t('Pas de caution'),
      'attendue': t('Caution attendue'),
      'recue': t('Caution reçue'),
      'rendue': t('Caution rendue'),
      'retenue': t('Caution retenue en partie'),
      'encaissee': t('Caution encaissée'),
    };

Color couleurStatutCaution(String? s) => switch (s) {
      'attendue' => Colors.red,
      'recue' => Colors.orange,
      'rendue' => Colors.green,
      'retenue' || 'encaissee' => Colors.deepOrange,
      _ => Colors.grey,
    };

Map<String, String> get categoriesDommage => {
      'carrosserie': t('Carrosserie'),
      'mecanique': t('Mécanique / moteur / boîte'),
      'pneus_jantes': t('Pneus et jantes'),
      'interieur': t('Intérieur'),
      'vitrage': t('Vitrage / éclairage'),
      'immobilisation': t('Immobilisation du véhicule'),
      'autre': t('Autre'),
    };

Map<String, String> get modesPaiementLocation => {
      'virement': t('Virement'),
      'especes': t('Espèces'),
      'autre': t('Autre'),
    };

Map<String, String> get niveauxReservoir => {
      'plein': t('Plein / 100 %'),
      '3/4': '¾',
      '1/2': '½',
      '1/4': '¼',
      'reserve': t('Réserve'),
    };

Color couleurStatutLocation(String? s) => switch (s) {
      'en_cours' => Colors.blue,
      'terminee' => Colors.green,
      'annulee' => Colors.grey,
      _ => Colors.orange,
    };

/// Date et heure locales (« 05/12/2026 09:00 »)
String dateHeure(dynamic iso) {
  if (iso == null || iso.toString().isEmpty) return '—';
  final d = DateTime.tryParse(iso.toString());
  return d == null ? iso.toString() : DateFormat.yMd(localeIntl).add_Hm().format(d.toLocal());
}

/// Ouvre les locations du véhicule (formule Bronze minimum).
Future<void> ouvrirLocations(BuildContext context, Map<String, dynamic> vehicule) async {
  if (context.read<Abonnement>().formule == 'gratuit') {
    await Navigator.push(
        context,
        MaterialPageRoute(
            builder: (_) =>
                FormulesEcran(raison: t('La location entre particuliers est disponible à partir de la formule Bronze.'))));
    return;
  }
  await Navigator.push(context, MaterialPageRoute(builder: (_) => LocationsEcran(vehicule: vehicule)));
}

/// Locations du véhicule à d'autres particuliers : liste des contrats et revenus.
class LocationsEcran extends StatefulWidget {
  const LocationsEcran({super.key, required this.vehicule});

  final Map<String, dynamic> vehicule;

  @override
  State<LocationsEcran> createState() => _LocationsEcranState();
}

class _LocationsEcranState extends State<LocationsEcran> {
  late Future<List<dynamic>> _donnees;

  @override
  void initState() {
    super.initState();
    _charger();
  }

  void _charger() {
    final api = context.read<ApiClient>();
    final id = '${widget.vehicule['id']}';
    _donnees = Future.wait([
      api.get('locations/', params: {'vehicule': id}),
      api.get('locations/resume/', params: {'vehicule': id}),
    ]);
  }

  Future<void> _ouvrir(Map<String, dynamic>? location) async {
    await Navigator.push(
        context, MaterialPageRoute(builder: (_) => LocationEcran(vehicule: widget.vehicule, location: location)));
    if (mounted) setState(_charger);
  }

  @override
  Widget build(BuildContext context) {
    final u = Unites.de(widget.vehicule);
    return Scaffold(
      appBar: AppBar(
        title: Text('${t('Locations')} – ${widget.vehicule['marque']} ${widget.vehicule['modele']}'),
        actions: [
          IconButton(
            tooltip: t('Statistiques des locations'),
            icon: const Icon(Icons.bar_chart),
            onPressed: () => Navigator.push(
                context, MaterialPageRoute(builder: (_) => LocationsStatsEcran(vehicule: widget.vehicule))),
          ),
        ],
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () => _ouvrir(null),
        icon: const Icon(Icons.add),
        label: Text(t('Nouveau contrat')),
      ),
      body: RefreshIndicator(
        onRefresh: () async {
          setState(_charger);
          await _donnees;
        },
        child: FutureBuilder<List<dynamic>>(
          future: _donnees,
          builder: (context, snap) {
            if (snap.connectionState != ConnectionState.done) return const Center(child: CircularProgressIndicator());
            if (snap.hasError) {
              return ListView(children: [Padding(padding: const EdgeInsets.all(24), child: Text('${snap.error}'))]);
            }
            final liste = [for (final x in (snap.data![0] as List)) Map<String, dynamic>.from(x as Map)];
            final resume = Map<String, dynamic>.from(snap.data![1] as Map);
            return ListView(padding: const EdgeInsets.fromLTRB(12, 12, 12, 96), children: [
              Card(
                child: Padding(
                  padding: const EdgeInsets.all(16),
                  child: Row(children: [
                    Expanded(
                      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Text(t('Revenus des locations'), style: Theme.of(context).textTheme.bodySmall),
                        Text(euros(resume['revenus']),
                            style: Theme.of(context).textTheme.titleLarge?.copyWith(fontWeight: FontWeight.bold)),
                      ]),
                    ),
                    Column(crossAxisAlignment: CrossAxisAlignment.end, children: [
                      Text(t('{n} location(s)', {'n': '${resume['nombre'] ?? 0}'})),
                      Text(t('{n} jour(s)', {'n': '${resume['jours'] ?? 0}'})),
                      Text(km(resume['km'], u)),
                    ]),
                  ]),
                ),
              ),
              if (liste.isEmpty)
                Padding(
                  padding: const EdgeInsets.all(24),
                  child: Text(t('Louez votre véhicule à un autre particulier : le contrat est prérempli avec le '
                      'véhicule et vos coordonnées ; ajoutez le locataire, les dates, le prix, la caution et l\'état '
                      'du véhicule, puis imprimez le contrat et l\'état des lieux.')),
                ),
              for (final l in liste)
                Card(
                  child: ListTile(
                    leading: CircleAvatar(
                      backgroundColor: couleurStatutLocation(l['statut']?.toString()),
                      child: const Icon(Icons.key, color: Colors.white),
                    ),
                    title: Text(
                        '${l['numero'] ?? ''} · ${(l['locataire_nom'] ?? '').toString().isEmpty ? t('Locataire à compléter') : l['locataire_nom']}'),
                    subtitle: Text([
                      '${dateHeure(l['date_debut'])} → ${dateHeure(l['date_fin'])}',
                      [
                        statutsLocation[l['statut']] ?? l['statut'].toString(),
                        if (!{'aucune', null}.contains(((l['etat'] as Map?)?['calcul'] as Map?)?['caution_statut']))
                          statutsCaution[((l['etat'] as Map?)?['calcul'] as Map?)?['caution_statut']] ?? '',
                      ].join(' · '),
                    ].join('\n')),
                    isThreeLine: true,
                    trailing: Text(euros(((l['etat'] as Map?)?['calcul'] as Map?)?['total_du']),
                        style: const TextStyle(fontWeight: FontWeight.bold)),
                    onTap: () => _ouvrir(l),
                  ),
                ),
            ]);
          },
        ),
      ),
    );
  }
}

/// Contrat de location entre particuliers : prérempli avec le véhicule et vos coordonnées ; locataire, dates,
/// prix, kilomètres, caution, assurance, état des lieux au départ et au retour, conditions générales ; PDF.
class LocationEcran extends StatefulWidget {
  const LocationEcran({super.key, required this.vehicule, this.location});

  final Map<String, dynamic> vehicule;
  final Map<String, dynamic>? location;

  @override
  State<LocationEcran> createState() => _LocationEcranState();
}

class _LocationEcranState extends State<LocationEcran> {
  static const _textes = [
    'numero', 'loueur_nom', 'loueur_adresse', 'loueur_telephone', 'loueur_email', 'loueur_compte', 'loueur_bic',
    'locataire_nom', 'locataire_adresse', 'locataire_telephone', 'locataire_email', 'locataire_piece_identite',
    'locataire_permis_numero', 'conducteurs_additionnels', 'lieu_depart', 'lieu_retour',
    'prix', 'km_inclus', 'prix_km_supplementaire', 'caution', 'assurance_assureur', 'assurance_police', 'franchise',
    'km_depart', 'nombre_cles', 'etat_depart', 'dommages_depart',
    'km_retour', 'etat_retour', 'dommages_retour', 'frais_supplementaires', 'retenue_caution', 'retenue_motif',
    'conditions_generales', 'remarques',
  ];
  static const _kms = {'km_inclus', 'km_depart', 'km_retour'};
  static const _bools = ['assurance_location_autorisee', 'doc_immatriculation', 'doc_assurance', 'doc_constat'];

  final Map<String, TextEditingController> _c = {for (final n in _textes) n: TextEditingController()};
  final Map<String, dynamic> _v = {};
  /// Suivi de la caution (enregistré à part : modifiable aussi après le retour du véhicule)
  final Map<String, dynamic> _cau = {};
  Map<String, dynamic>? _location;
  String? _conditionsTypes;
  bool _charge = false;
  bool _envoi = false;
  Map<String, String> _erreurs = {};

  Unites get _u => Unites.de(widget.vehicule);
  String? get _id => _location?['id']?.toString();
  String get _statut => (_location?['statut'] ?? 'brouillon').toString();
  bool get _verrouille => _statut == 'terminee' || _statut == 'annulee';
  bool get _retourVisible => _statut == 'en_cours' || _statut == 'terminee';

  @override
  void initState() {
    super.initState();
    if (widget.location != null) {
      _appliquer(widget.location!);
      _chargerTypes();
    } else {
      _proposition();
    }
  }

  /// Texte type des conditions générales (bouton « Rétablir le texte type »)
  Future<void> _chargerTypes() async {
    try {
      final p = await context
          .read<ApiClient>()
          .get('locations/proposition/', params: {'vehicule': '${widget.vehicule['id']}'}) as Map;
      if (mounted) setState(() => _conditionsTypes = p['conditions_generales_types']?.toString());
    } on ApiException {
      // pas bloquant
    }
  }

  @override
  void dispose() {
    for (final c in _c.values) {
      c.dispose();
    }
    super.dispose();
  }

  Future<void> _proposition() async {
    try {
      final p = Map<String, dynamic>.from(await context
          .read<ApiClient>()
          .get('locations/proposition/', params: {'vehicule': '${widget.vehicule['id']}'}) as Map);
      _conditionsTypes = p['conditions_generales_types']?.toString();
      _appliquer(p, nouveau: true);
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  static const _numeriques = {
    'prix', 'prix_km_supplementaire', 'caution', 'franchise', 'nombre_cles', 'frais_supplementaires', 'retenue_caution',
  };

  /// Montants en € saisis à deux décimales (9 6 1 9 → 96,19)
  static const _montants = {'prix', 'caution', 'franchise', 'frais_supplementaires', 'retenue_caution'};

  String _texte(String nom, dynamic v) {
    if (v == null) return '';
    if (_kms.contains(nom)) return _u.depuisKm(enDouble(v) ?? 0).round().toString();
    if (_montants.contains(nom)) return texteMontant(v);
    final d = _numeriques.contains(nom) ? enDouble(v) : null;
    if (d == null) return v.toString();
    return d == d.roundToDouble() ? d.toInt().toString() : d.toString();
  }

  void _appliquer(Map<String, dynamic> source, {bool nouveau = false}) {
    setState(() {
      for (final n in _textes) {
        _c[n]!.text = _texte(n, source[n]);
      }
      for (final n in const ['date_debut', 'date_fin', 'date_retour_effective', 'locataire_date_naissance',
        'locataire_permis_date']) {
        _v[n] = source[n];
      }
      _v['tarif'] = source['tarif'] ?? 'jour';
      _v['regle_carburant'] = source['regle_carburant'] ?? 'meme_niveau';
      _v['mode_paiement'] = source['mode_paiement'] ?? 'virement';
      _v['caution_mode'] = source['caution_mode'] ?? 'virement';
      _v['niveau_depart'] = source['niveau_depart'] ?? 'plein';
      _v['niveau_retour'] = (source['niveau_retour'] ?? '').toString();
      _v['locataire_permis_pays'] = source['locataire_permis_pays'] ?? widget.vehicule['pays_immatriculation'];
      for (final b in _bools) {
        _v[b] = source[b] ?? (b != 'assurance_location_autorisee');
      }
      _cau['caution_recue_le'] = source['caution_recue_le'];
      _cau['caution_rendue_le'] = source['caution_rendue_le'];
      _cau['caution_mode_restitution'] = source['caution_mode_restitution'] ?? source['caution_mode'] ?? 'virement';
      if (_cau['caution_mode_restitution'] == 'aucune') _cau['caution_mode_restitution'] = 'virement';
      _location = nouveau ? null : source;
      _charge = true;
    });
  }

  Map<String, dynamic> _donnees() {
    String? n(String c) => _c[c]!.text.trim().isEmpty ? null : _c[c]!.text.trim().replaceAll(',', '.');
    int? kmServeur(String c) {
      final x = double.tryParse(n(c) ?? '');
      return x == null ? null : _u.versKm(x).round();
    }

    return {
      'vehicule': widget.vehicule['id'],
      for (final c in const ['numero', 'loueur_nom', 'loueur_adresse', 'loueur_telephone', 'loueur_email',
        'loueur_compte', 'loueur_bic', 'locataire_nom', 'locataire_adresse', 'locataire_telephone', 'locataire_email', 'locataire_piece_identite',
        'locataire_permis_numero', 'conducteurs_additionnels', 'lieu_depart', 'lieu_retour', 'assurance_assureur',
        'assurance_police', 'etat_depart', 'dommages_depart', 'etat_retour', 'dommages_retour',
        'conditions_generales', 'remarques'])
        c: _c[c]!.text.trim(),
      'prix': n('prix') ?? '0',
      'km_inclus': kmServeur('km_inclus') ?? 0,
      'prix_km_supplementaire': n('prix_km_supplementaire') ?? '0',
      'caution': n('caution') ?? '0',
      'franchise': n('franchise'),
      'km_depart': kmServeur('km_depart'),
      'km_retour': kmServeur('km_retour'),
      'nombre_cles': int.tryParse(n('nombre_cles') ?? '') ?? 1,
      'frais_supplementaires': n('frais_supplementaires') ?? '0',
      ..._v,
    };
  }

  Future<bool> _enregistrer({bool silencieux = false}) async {
    setState(() {
      _envoi = true;
      _erreurs = {};
    });
    try {
      final api = context.read<ApiClient>();
      final r = _id == null ? await api.post('locations/', _donnees()) : await api.put('locations/$_id/', _donnees());
      _appliquer(Map<String, dynamic>.from(r as Map));
      if (!silencieux && mounted) {
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(t('Contrat enregistré.'))));
      }
      return true;
    } on ApiException catch (e) {
      if (mounted) {
        setState(() => _erreurs = e.champs);
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
      }
      return false;
    } finally {
      if (mounted) setState(() => _envoi = false);
    }
  }

  Future<void> _etape(String action, String confirmation, String succes) async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        content: Text(confirmation),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: Text(t('Annuler'))),
          FilledButton(onPressed: () => Navigator.pop(ctx, true), child: Text(t('Confirmer'))),
        ],
      ),
    );
    if (ok != true || !mounted) return;
    if (!_verrouille && !await _enregistrer(silencieux: true)) return;
    if (!mounted || _id == null) return;
    try {
      final r = await context.read<ApiClient>().post('locations/$_id/$action/', {});
      _appliquer(Map<String, dynamic>.from(r as Map));
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(succes)));
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  Future<void> _supprimer() async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        content: Text(t('Supprimer ce contrat ?')),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: Text(t('Annuler'))),
          FilledButton(onPressed: () => Navigator.pop(ctx, true), child: Text(t('Supprimer'))),
        ],
      ),
    );
    if (ok != true || !mounted) return;
    try {
      await context.read<ApiClient>().delete('locations/$_id/');
      if (mounted) Navigator.pop(context);
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  // ------------------------------------------------------------------ Champs
  Widget _champ(String nom, String libelle,
          {TextInputType? clavier, String? suffixe, int lignes = 1, String? aide, bool actif = true,
          bool toujours = false}) =>
      Padding(
        padding: const EdgeInsets.only(bottom: 12),
        child: TextField(
          controller: _c[nom],
          enabled: actif && (toujours || !_verrouille),
          keyboardType: clavier,
          inputFormatters: _montants.contains(nom) ? formateursMontant(nom, suffixe) : null,
          minLines: lignes > 1 ? 2 : 1,
          maxLines: lignes,
          decoration: InputDecoration(
            labelText: libelle,
            suffixText: suffixe,
            helperText: aide,
            helperMaxLines: 3,
            errorText: _erreurs[nom],
            border: const OutlineInputBorder(),
          ),
        ),
      );

  Widget _nombre(String nom, String libelle, {String? suffixe, String? aide}) => _champ(nom, libelle,
      clavier: const TextInputType.numberWithOptions(decimal: true), suffixe: suffixe, aide: aide);

  Widget _date(String nom, String libelle, {bool heure = false}) {
    final valeur = _v[nom] as String?;
    return Padding(
      padding: const EdgeInsets.only(bottom: 12),
      child: InkWell(
        onTap: _verrouille
            ? null
            : () async {
                final actuelle = DateTime.tryParse(valeur ?? '')?.toLocal() ?? DateTime.now();
                final d = await showDatePicker(
                    context: context, initialDate: actuelle, firstDate: DateTime(1920), lastDate: DateTime(2100));
                if (d == null || !mounted) return;
                if (!heure) {
                  setState(() => _v[nom] = dateIso(d));
                  return;
                }
                final h = await showTimePicker(context: context, initialTime: TimeOfDay.fromDateTime(actuelle));
                if (h == null) return;
                setState(() =>
                    _v[nom] = DateTime(d.year, d.month, d.day, h.hour, h.minute).toUtc().toIso8601String());
              },
        child: InputDecorator(
          decoration: InputDecoration(
            labelText: libelle,
            errorText: _erreurs[nom],
            border: const OutlineInputBorder(),
            suffixIcon: Icon(heure ? Icons.schedule : Icons.calendar_today),
          ),
          child: Text(valeur == null ? '—' : (heure ? dateHeure(valeur) : dateFr(valeur))),
        ),
      ),
    );
  }

  Widget _choix(String nom, String libelle, Map<String, String> options, {bool vide = false}) {
    final valeurs = vide ? {'': '—', ...options} : options;
    return Padding(
      padding: const EdgeInsets.only(bottom: 12),
      child: DropdownButtonFormField<String>(
        key: ValueKey('$nom-${_v[nom]}'),
        initialValue: valeurs.containsKey(_v[nom]) ? _v[nom] as String : valeurs.keys.first,
        isExpanded: true,
        decoration: InputDecoration(labelText: libelle, border: const OutlineInputBorder()),
        items: [
          for (final e in valeurs.entries) DropdownMenuItem(value: e.key, child: Text(e.value, overflow: TextOverflow.ellipsis)),
        ],
        onChanged: _verrouille ? null : (x) => setState(() => _v[nom] = x),
      ),
    );
  }

  Widget _case(String nom, String libelle, {String? aide}) => SwitchListTile(
        contentPadding: EdgeInsets.zero,
        title: Text(libelle),
        subtitle: aide == null ? null : Text(aide),
        value: _v[nom] == true,
        onChanged: _verrouille ? null : (x) => setState(() => _v[nom] = x),
      );

  Widget _section(String titre, IconData icone, List<Widget> enfants, {bool ouverte = false, String? sousTitre}) => Card(
        margin: const EdgeInsets.only(bottom: 8),
        child: ExpansionTile(
          leading: Icon(icone),
          title: Text(titre),
          subtitle: sousTitre == null ? null : Text(sousTitre, maxLines: 1, overflow: TextOverflow.ellipsis),
          initiallyExpanded: ouverte,
          childrenPadding: const EdgeInsets.fromLTRB(16, 4, 16, 8),
          children: enfants,
        ),
      );

  Widget _alertes() {
    final alertes = (((_location?['etat'] as Map?)?['alertes'] as List?) ?? []).cast<Map>();
    if (alertes.isEmpty) return const SizedBox.shrink();
    return Card(
      margin: const EdgeInsets.only(bottom: 8),
      child: Column(children: [
        for (final a in alertes)
          ListTile(
            dense: true,
            leading: Icon(
              switch (a['niveau']) { 'erreur' => Icons.error, 'attention' => Icons.warning_amber, _ => Icons.info_outline },
              color: switch (a['niveau']) { 'erreur' => Colors.red, 'attention' => Colors.orange, _ => Colors.blueGrey },
            ),
            title: Text('${a['message']}'),
          ),
      ]),
    );
  }

  Widget _decompte() {
    final c = ((_location?['etat'] as Map?)?['calcul'] as Map?)?.cast<String, dynamic>();
    if (c == null) return const SizedBox.shrink();
    Widget ligne(String l, String v, {bool gras = false}) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 2),
          child: Row(children: [
            Expanded(child: Text(l)),
            Text(v, style: gras ? const TextStyle(fontWeight: FontWeight.bold) : null),
          ]),
        );
    final kmSupp = enDouble(c['km_supplementaires']) ?? 0;
    final frais = enDouble(c['frais_supplementaires']) ?? 0;
    final caution = enDouble(c['caution']) ?? 0;
    return Card(
      margin: const EdgeInsets.only(bottom: 8),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(t('Décompte'), style: Theme.of(context).textTheme.titleMedium),
          const SizedBox(height: 6),
          ligne(
              c['jours'] == null ? t('Location') : t('Location ({n} jour(s))', {'n': '${c['jours']}'}),
              euros(c['montant_location'])),
          if (c['km_parcourus'] != null) ligne(t('Kilomètres parcourus'), km(c['km_parcourus'], _u)),
          if (kmSupp > 0) ligne(t('{km} supplémentaires', {'km': km(kmSupp, _u)}), euros(c['montant_km_supplementaires'])),
          if (frais > 0) ligne(t('Frais supplémentaires'), euros(frais)),
          const Divider(),
          ligne(t('Total dû'), euros(c['total_du']), gras: true),
          if ((enDouble(c['total_dommages']) ?? 0) > 0) ...[
            const Divider(),
            ligne(t('Réparations des dommages'), euros(c['total_dommages'])),
            if (c['dommages_a_charge'] != c['total_dommages'])
              ligne(t('À charge du locataire (limité à la franchise)'), euros(c['dommages_a_charge'])),
            ligne(t('Dû au retour (dommages, km, frais)'), euros(c['du_au_retour']), gras: true),
          ],
          if (caution > 0) ...[
            const Divider(),
            ligne(t('Caution'), '${euros(caution)} · ${statutsCaution[c['caution_statut']] ?? ''}'),
            if ((enDouble(_location?['retenue_caution']) ?? 0) > 0)
              ligne(t('Retenue sur la caution'), euros(_location?['retenue_caution'])),
            ligne(t('Caution à rendre'), euros(c['caution_a_rendre']), gras: true),
          ],
          if ((enDouble(c['reste_a_reclamer']) ?? 0) > 0 && (enDouble(c['total_dommages']) ?? 0) > 0)
            ligne(t('Reste à réclamer au locataire'), euros(c['reste_a_reclamer']), gras: true),
        ]),
      ),
    );
  }

  // ------------------------------------------------------------------ Caution et dommages
  Map<String, dynamic> get _calcul =>
      ((_location?['etat'] as Map?)?['calcul'] as Map?)?.cast<String, dynamic>() ?? <String, dynamic>{};

  /// Recharge la location (état, dommages) sans toucher aux champs du contrat en cours de saisie
  Future<void> _rafraichir() async {
    if (_id == null) return;
    try {
      final r = Map<String, dynamic>.from(await context.read<ApiClient>().get('locations/$_id/') as Map);
      if (mounted) setState(() => _location = r);
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  Future<void> _enregistrerCaution({bool rendreAujourdhui = false}) async {
    final avant = _cau['caution_rendue_le'];
    if (rendreAujourdhui) setState(() => _cau['caution_rendue_le'] = dateIso(DateTime.now()));
    final retenue = _c['retenue_caution']!.text.trim();
    try {
      final r = Map<String, dynamic>.from(await context.read<ApiClient>().post('locations/$_id/caution/', {
        'caution_recue_le': _cau['caution_recue_le'] ?? '',
        'caution_rendue_le': _cau['caution_rendue_le'] ?? '',
        'caution_mode_restitution': _cau['caution_mode_restitution'] ?? 'virement',
        'retenue_caution': retenue.isEmpty ? '0' : retenue.replaceAll(',', '.'),
        'retenue_motif': _c['retenue_motif']!.text.trim(),
      }) as Map);
      if (!mounted) return;
      setState(() {
        _location = r;
        _erreurs = {};
        _cau['caution_recue_le'] = r['caution_recue_le'];
        _cau['caution_rendue_le'] = r['caution_rendue_le'];
        _c['retenue_caution']!.text = texteMontant(r['retenue_caution']);
        _c['retenue_motif']!.text = (r['retenue_motif'] ?? '').toString();
      });
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(t('Caution enregistrée.'))));
    } on ApiException catch (e) {
      if (!mounted) return;
      setState(() {
        if (rendreAujourdhui) _cau['caution_rendue_le'] = avant;
        _erreurs = e.champs;
      });
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  Widget _dateCaution(String nom, String libelle) {
    final valeur = _cau[nom] as String?;
    return Padding(
      padding: const EdgeInsets.only(bottom: 12),
      child: InkWell(
        onTap: () async {
          final d = await showDatePicker(
              context: context,
              initialDate: DateTime.tryParse(valeur ?? '') ?? DateTime.now(),
              firstDate: DateTime(2000),
              lastDate: DateTime(2100));
          if (d != null && mounted) setState(() => _cau[nom] = dateIso(d));
        },
        child: InputDecorator(
          decoration: InputDecoration(
            labelText: libelle,
            errorText: _erreurs[nom],
            border: const OutlineInputBorder(),
            suffixIcon: valeur == null
                ? const Icon(Icons.calendar_today)
                : IconButton(icon: const Icon(Icons.clear), onPressed: () => setState(() => _cau[nom] = null)),
          ),
          child: Text(valeur == null ? '—' : dateFr(valeur)),
        ),
      ),
    );
  }

  Widget _sectionCaution() {
    final c = _calcul;
    final caution = enDouble(c['caution']) ?? 0;
    if (_id == null || caution <= 0) return const SizedBox.shrink();
    final statut = c['caution_statut']?.toString();
    final proposee = enDouble(c['retenue_proposee']) ?? 0;
    final rendue = _cau['caution_rendue_le'] != null;
    return _section(t('Suivi de la caution'), Icons.savings, [
      Align(
        alignment: Alignment.centerLeft,
        child: Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: Chip(
            avatar: CircleAvatar(backgroundColor: couleurStatutCaution(statut), radius: 6),
            label: Text('${statutsCaution[statut] ?? ''} · ${euros(caution)} (${modesCaution[_v['caution_mode']] ?? ''})'),
          ),
        ),
      ),
      _dateCaution('caution_recue_le', t('Caution reçue le')),
      if (_statut != 'brouillon') ...[
        _champ('retenue_caution', t('Retenue sur la caution'),
            suffixe: '€',
            toujours: true,
            clavier: const TextInputType.numberWithOptions(decimal: true),
            aide: proposee > 0
                ? t('Proposée : {montant} (dommages à charge, km et frais supplémentaires, dans la limite de la caution).',
                    {'montant': euros(proposee)})
                : t('0 : la caution est rendue en totalité.')),
        if (proposee > 0)
          Align(
            alignment: Alignment.centerLeft,
            child: TextButton.icon(
              onPressed: () => setState(() => _c['retenue_caution']!.text = texteMontant(proposee)),
              icon: const Icon(Icons.calculate),
              label: Text(t('Appliquer la retenue proposée')),
            ),
          ),
        _champ('retenue_motif', t('Motif de la retenue'), lignes: 3, toujours: true),
        _dateCaution('caution_rendue_le', t('Caution rendue le')),
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: DropdownButtonFormField<String>(
            key: ValueKey('restitution-${_cau['caution_mode_restitution']}'),
            initialValue: modesRestitution.containsKey(_cau['caution_mode_restitution'])
                ? _cau['caution_mode_restitution'] as String
                : 'virement',
            decoration: InputDecoration(labelText: t('Caution rendue par'), border: const OutlineInputBorder()),
            items: [for (final e in modesRestitution.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
            onChanged: (x) => setState(() => _cau['caution_mode_restitution'] = x),
          ),
        ),
      ],
      Wrap(spacing: 8, runSpacing: 8, children: [
        FilledButton.icon(
          onPressed: () => _enregistrerCaution(),
          icon: const Icon(Icons.save),
          label: Text(t('Enregistrer la caution')),
        ),
        if (_statut != 'brouillon' && !rendue && _cau['caution_recue_le'] != null)
          OutlinedButton.icon(
            onPressed: () => _enregistrerCaution(rendreAujourdhui: true),
            icon: const Icon(Icons.undo),
            label: Text(t('Caution rendue aujourd\'hui')),
          ),
      ]),
    ], ouverte: _statut == 'terminee' && !rendue, sousTitre: statutsCaution[statut]);
  }

  Future<void> _ouvrirDommage(Map<String, dynamic>? dommage) async {
    final ok = await Navigator.push<bool>(
        context,
        MaterialPageRoute(
            fullscreenDialog: true, builder: (_) => DommageEcran(locationId: _id!, dommage: dommage)));
    if (ok == true) await _rafraichir();
  }

  Widget _sectionDommages() {
    if (_id == null || !(_statut == 'en_cours' || _statut == 'terminee')) return const SizedBox.shrink();
    final c = _calcul;
    final dommages = [for (final d in (_location?['dommages'] as List? ?? [])) Map<String, dynamic>.from(d as Map)];
    final total = enDouble(c['total_dommages']) ?? 0;
    Widget ligne(String l, String v, {bool gras = false}) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 2),
          child: Row(children: [
            Expanded(child: Text(l)),
            Text(v, style: gras ? const TextStyle(fontWeight: FontWeight.bold) : null),
          ]),
        );
    return _section(t('Dommages et réparations'), Icons.car_crash, [
      if (dommages.isEmpty)
        Padding(
          padding: const EdgeInsets.only(bottom: 8),
          child: Text(t('Aucun dommage noté. En cas de problème au retour, notez chaque dommage avec le montant des '
              'réparations (devis ou facture du garage) : la retenue sur la caution est calculée automatiquement.')),
        ),
      for (final d in dommages)
        ListTile(
          contentPadding: EdgeInsets.zero,
          leading: const Icon(Icons.build_circle_outlined),
          title: Text('${d['categorie_libelle'] ?? ''} – ${d['description'] ?? ''}'),
          subtitle: Text([
            dateFr(d['date_constat']),
            '${t('Pièces')} ${euros(d['montant_pieces'])} · ${t('Main-d\'œuvre')} ${euros(d['montant_main_oeuvre'])}',
            if ((d['reference_devis'] ?? '').toString().isNotEmpty) '${d['reference_devis']}',
          ].join('\n')),
          isThreeLine: true,
          trailing: Text(euros(d['total']), style: const TextStyle(fontWeight: FontWeight.bold)),
          onTap: () => _ouvrirDommage(d),
        ),
      if (total > 0) ...[
        const Divider(),
        ligne(t('Total des réparations'), euros(total), gras: true),
        if (c['dommages_a_charge'] != c['total_dommages'])
          ligne(t('À charge du locataire (limité à la franchise)'), euros(c['dommages_a_charge'])),
        ligne(t('Retenue proposée sur la caution'), euros(c['retenue_proposee'])),
        const SizedBox(height: 8),
      ],
      Align(
        alignment: Alignment.centerLeft,
        child: OutlinedButton.icon(
          onPressed: () => _ouvrirDommage(null),
          icon: const Icon(Icons.add),
          label: Text(t('Ajouter un dommage')),
        ),
      ),
    ], ouverte: dommages.isNotEmpty && _statut == 'terminee', sousTitre: total > 0 ? euros(total) : null);
  }


  List<Widget> _actions() {
    final etat = (_location?['etat'] as Map?)?.cast<String, dynamic>() ?? {};
    return [
      if (!_verrouille)
        FilledButton.icon(
          onPressed: _envoi ? null : () => _enregistrer(),
          icon: const Icon(Icons.save),
          label: Text(t('Enregistrer')),
        ),
      if (_id != null)
        OutlinedButton.icon(
          onPressed: () async {
            if (!_verrouille && !await _enregistrer(silencieux: true)) return;
            if (mounted) await ouvrirFichierProtege(context, 'locations/$_id/pdf/');
          },
          icon: const Icon(Icons.picture_as_pdf),
          label: Text(t('Contrat et état des lieux (PDF)')),
        ),
      if (_statut == 'brouillon' && _id != null)
        FilledButton.tonalIcon(
          onPressed: () => _etape('remettre', t('Le contrat et l\'état des lieux de départ sont signés et le véhicule est remis au locataire ?'),
              t('Véhicule remis : location en cours.')),
          icon: const Icon(Icons.key),
          label: Text(t('Véhicule remis au locataire')),
        ),
      if (_statut == 'en_cours')
        FilledButton.tonalIcon(
          onPressed: () => _etape('cloturer', t('Le véhicule est rendu et l\'état des lieux de retour est fait ?'),
              t('Location terminée.')),
          icon: const Icon(Icons.assignment_turned_in),
          label: Text(etat['peut_cloturer'] == true ? t('Véhicule rendu') : t('Véhicule rendu (indiquez le km au retour)')),
        ),
      if (_statut == 'terminee')
        OutlinedButton.icon(
          onPressed: () => _etape('rouvrir', t('Rouvrir la location pour la corriger ?'), t('Location rouverte.')),
          icon: const Icon(Icons.lock_open),
          label: Text(t('Rouvrir')),
        ),
      if ((_statut == 'brouillon' || _statut == 'en_cours') && _id != null)
        TextButton.icon(
          onPressed: () => _etape('annuler', t('Annuler cette location ?'), t('Location annulée.')),
          icon: const Icon(Icons.cancel_outlined),
          label: Text(t('Annuler la location')),
        ),
      if ((_statut == 'brouillon' || _statut == 'annulee') && _id != null)
        TextButton.icon(
          onPressed: _supprimer,
          icon: const Icon(Icons.delete_outline, color: Colors.red),
          label: Text(t('Supprimer'), style: const TextStyle(color: Colors.red)),
        ),
    ];
  }

  @override
  Widget build(BuildContext context) {
    final v = widget.vehicule;
    return Scaffold(
      appBar: AppBar(title: Text(_id == null ? t('Nouveau contrat de location') : '${t('Location')} ${_c['numero']!.text}')),
      body: !_charge
          ? const Center(child: CircularProgressIndicator())
          : ListView(padding: const EdgeInsets.fromLTRB(12, 12, 12, 32), children: [
              Card(
                margin: const EdgeInsets.only(bottom: 8),
                child: ListTile(
                  leading: const Icon(Icons.directions_car),
                  title: Text([v['marque'], v['modele'], v['immatriculation']].where((x) => x != null && '$x'.isNotEmpty).join(' ')),
                  subtitle: Text(statutsLocation[_statut] ?? _statut),
                  trailing: CircleAvatar(radius: 8, backgroundColor: couleurStatutLocation(_statut)),
                ),
              ),
              _alertes(),
              _decompte(),
              _section(t('Vos coordonnées (loueur)'), Icons.person, [
                _champ('numero', t('Numéro du contrat')),
                _champ('loueur_nom', t('Nom et prénom')),
                _champ('loueur_adresse', t('Adresse'), lignes: 3),
                _champ('loueur_telephone', t('Téléphone'), clavier: TextInputType.phone),
                _champ('loueur_email', t('Email'), clavier: TextInputType.emailAddress),
                ChampCompteBancaire(
                  compte: _c['loueur_compte']!,
                  bic: _c['loueur_bic']!,
                  libelle: t('Compte pour les virements (location, caution)'),
                  erreurCompte: _erreurs['loueur_compte'],
                  erreurBic: _erreurs['loueur_bic'],
                  actif: !_verrouille,
                ),
              ], sousTitre: _c['loueur_nom']!.text),
              _section(t('Locataire'), Icons.badge, [
                _champ('locataire_nom', t('Nom et prénom du locataire')),
                _champ('locataire_adresse', t('Adresse du locataire'), lignes: 3),
                _date('locataire_date_naissance', t('Date de naissance')),
                _champ('locataire_telephone', t('Téléphone'), clavier: TextInputType.phone),
                _champ('locataire_email', t('Email'), clavier: TextInputType.emailAddress),
                _champ('locataire_piece_identite', t('Pièce d\'identité (type et numéro)')),
                _champ('locataire_permis_numero', t('N° du permis de conduire'),
                    aide: t('Vérifiez le permis original et sa validité.')),
                _date('locataire_permis_date', t('Permis délivré le')),
                Padding(
                  padding: const EdgeInsets.only(bottom: 12),
                  child: ChampPays(
                    valeur: _v['locataire_permis_pays'] as String?,
                    libelle: t('Pays du permis'),
                    erreur: _erreurs['locataire_permis_pays'],
                    onChanged: (p) => setState(() => _v['locataire_permis_pays'] = p),
                  ),
                ),
                _champ('conducteurs_additionnels', t('Conducteurs additionnels (nom, n° de permis)'), lignes: 3),
              ], ouverte: _id == null, sousTitre: _c['locataire_nom']!.text),
              _section(t('Dates et lieux'), Icons.event, [
                _date('date_debut', t('Début de la location'), heure: true),
                _date('date_fin', t('Fin de la location'), heure: true),
                _champ('lieu_depart', t('Lieu de remise du véhicule')),
                _champ('lieu_retour', t('Lieu de restitution')),
              ], ouverte: _id == null, sousTitre: '${dateHeure(_v['date_debut'])} → ${dateHeure(_v['date_fin'])}'),
              _section(t('Prix et kilomètres'), Icons.euro, [
                _choix('tarif', t('Tarif'), tarifsLocation),
                _nombre('prix', _v['tarif'] == 'forfait' ? t('Prix du forfait') : t('Prix par jour'), suffixe: '€'),
                _nombre('km_inclus', t('Kilomètres inclus'),
                    suffixe: _u.symboleDistance, aide: t('Pour toute la location ; 0 : kilométrage illimité.')),
                _nombre('prix_km_supplementaire', t('Prix du km supplémentaire'), suffixe: '€'),
                _choix('regle_carburant', t('Carburant / recharge'), reglesCarburant),
                _choix('mode_paiement', t('Paiement de la location'), modesPaiementLocation),
              ], ouverte: _id == null),
              _section(t('Caution et assurance'), Icons.shield, [
                _nombre('caution', t('Caution'), suffixe: '€', aide: t('Conseil : au moins le montant de la franchise.')),
                _choix('caution_mode', t('Caution versée par'), modesCaution),
                _champ('assurance_assureur', t('Assureur du véhicule')),
                _champ('assurance_police', t('N° de police')),
                _nombre('franchise', t('Franchise en cas de sinistre'), suffixe: '€'),
                _case('assurance_location_autorisee', t('Mon assurance couvre la location à un tiers'),
                    aide: t('À vérifier avec l\'assureur : beaucoup de contrats excluent la location entre particuliers.')),
              ]),
              _section(t('État des lieux au départ'), Icons.flag, [
                _nombre('km_depart', t('Kilométrage au départ'), suffixe: _u.symboleDistance),
                _choix('niveau_depart', t('Carburant / batterie au départ'), niveauxReservoir),
                _nombre('nombre_cles', t('Nombre de clés remises')),
                _case('doc_immatriculation', t('Certificat d\'immatriculation remis')),
                _case('doc_assurance', t('Certificat d\'assurance (carte verte) remis')),
                _case('doc_constat', t('Constat amiable remis')),
                _champ('etat_depart', t('État du véhicule au départ'), lignes: 4),
                _champ('dommages_depart', t('Dommages existants au départ (rayures, chocs…)'), lignes: 4,
                    aide: t('Faites le tour du véhicule avec le locataire et prenez des photos.')),
              ]),
              if (_retourVisible)
                _section(t('État des lieux au retour'), Icons.assignment_return, [
                  _date('date_retour_effective', t('Retour effectif'), heure: true),
                  _nombre('km_retour', t('Kilométrage au retour'), suffixe: _u.symboleDistance),
                  _choix('niveau_retour', t('Carburant / batterie au retour'), niveauxReservoir, vide: true),
                  _champ('etat_retour', t('État du véhicule au retour'), lignes: 4),
                  _champ('dommages_retour', t('Nouveaux dommages au retour'), lignes: 4),
                  _nombre('frais_supplementaires', t('Frais supplémentaires (carburant, nettoyage, retard…)'), suffixe: '€'),
                ], ouverte: _statut == 'en_cours'),
              _sectionDommages(),
              _sectionCaution(),
              _section(t('Conditions générales de location'), Icons.gavel, [
                _champ('conditions_generales', t('Conditions générales de location'), lignes: 18,
                    aide: t('Texte type modifiable. Ce n\'est pas un avis juridique : adaptez-le à votre situation.')),
                if (!_verrouille && _conditionsTypes != null)
                  Align(
                    alignment: Alignment.centerLeft,
                    child: TextButton.icon(
                      onPressed: () => setState(() => _c['conditions_generales']!.text = _conditionsTypes!),
                      icon: const Icon(Icons.restore),
                      label: Text(t('Rétablir le texte type')),
                    ),
                  ),
              ]),
              _section(t('Remarques'), Icons.notes, [_champ('remarques', t('Remarques'), lignes: 4)]),
              const SizedBox(height: 8),
              Wrap(spacing: 8, runSpacing: 8, children: _actions()),
            ]),
    );
  }
}


/// Dommage constaté au retour : catégorie, description, montant des réparations (pièces, main-d'œuvre), devis, photo.
class DommageEcran extends StatefulWidget {
  const DommageEcran({super.key, required this.locationId, this.dommage});

  final String locationId;
  final Map<String, dynamic>? dommage;

  @override
  State<DommageEcran> createState() => _DommageEcranState();
}

class _DommageEcranState extends State<DommageEcran> {
  final _description = TextEditingController();
  final _pieces = TextEditingController();
  final _mainOeuvre = TextEditingController();
  final _devis = TextEditingController();
  String _categorie = 'carrosserie';
  String _date = dateIso(DateTime.now());
  String? _photo;
  bool _envoi = false;
  Map<String, String> _erreurs = {};

  String? get _id => widget.dommage?['id']?.toString();

  @override
  void initState() {
    super.initState();
    final d = widget.dommage;
    if (d != null) {
      _description.text = (d['description'] ?? '').toString();
      _pieces.text = texteMontant(d['montant_pieces']);
      _mainOeuvre.text = texteMontant(d['montant_main_oeuvre']);
      _devis.text = (d['reference_devis'] ?? '').toString();
      _categorie = (d['categorie'] ?? 'carrosserie').toString();
      _date = (d['date_constat'] ?? _date).toString();
    }
  }

  @override
  void dispose() {
    for (final c in [_description, _pieces, _mainOeuvre, _devis]) {
      c.dispose();
    }
    super.dispose();
  }

  String _montant(TextEditingController c) => c.text.trim().isEmpty ? '0' : c.text.trim().replaceAll(',', '.');

  double get _total => (double.tryParse(_montant(_pieces)) ?? 0) + (double.tryParse(_montant(_mainOeuvre)) ?? 0);

  Future<void> _choisirPhoto(ImageSource source) async {
    final image = await ImagePicker().pickImage(source: source, maxWidth: 2000, imageQuality: 85);
    if (image != null && mounted) setState(() => _photo = image.path);
  }

  Future<void> _enregistrer() async {
    setState(() {
      _envoi = true;
      _erreurs = {};
    });
    final donnees = <String, dynamic>{
      'location': widget.locationId,
      'date_constat': _date,
      'categorie': _categorie,
      'description': _description.text.trim(),
      'montant_pieces': _montant(_pieces),
      'montant_main_oeuvre': _montant(_mainOeuvre),
      'reference_devis': _devis.text.trim(),
    };
    try {
      final api = context.read<ApiClient>();
      final chemin = _id == null ? 'locations-dommages/' : 'locations-dommages/$_id/';
      if (_photo != null) {
        await api.envoyerAvecFichiers(_id == null ? 'POST' : 'PATCH', chemin, donnees, [FichierEnvoi('photo', _photo!)]);
      } else if (_id == null) {
        await api.post(chemin, donnees);
      } else {
        await api.patch(chemin, donnees);
      }
      if (mounted) Navigator.pop(context, true);
    } on ApiException catch (e) {
      if (mounted) {
        setState(() => _erreurs = e.champs);
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
      }
    } finally {
      if (mounted) setState(() => _envoi = false);
    }
  }

  Future<void> _supprimer() async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        content: Text(t('Supprimer ce dommage ?')),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: Text(t('Annuler'))),
          FilledButton(onPressed: () => Navigator.pop(ctx, true), child: Text(t('Supprimer'))),
        ],
      ),
    );
    if (ok != true || !mounted) return;
    try {
      await context.read<ApiClient>().delete('locations-dommages/$_id/');
      if (mounted) Navigator.pop(context, true);
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  Widget _champMontant(TextEditingController c, String nom, String libelle) => Padding(
        padding: const EdgeInsets.only(bottom: 12),
        child: TextField(
          controller: c,
          keyboardType: const TextInputType.numberWithOptions(decimal: true),
          inputFormatters: formateursMontant(nom, '€'),
          onChanged: (_) => setState(() {}),
          decoration: InputDecoration(
              labelText: libelle, suffixText: '€', errorText: _erreurs[nom], border: const OutlineInputBorder()),
        ),
      );

  @override
  Widget build(BuildContext context) {
    final photoServeur = widget.dommage?['photo']?.toString();
    return Scaffold(
      appBar: AppBar(
        title: Text(_id == null ? t('Nouveau dommage') : t('Dommage')),
        actions: [
          if (_id != null)
            IconButton(onPressed: _supprimer, icon: const Icon(Icons.delete_outline), tooltip: t('Supprimer')),
        ],
      ),
      body: ListView(padding: const EdgeInsets.all(16), children: [
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: InkWell(
            onTap: () async {
              final d = await showDatePicker(
                  context: context,
                  initialDate: DateTime.tryParse(_date) ?? DateTime.now(),
                  firstDate: DateTime(2000),
                  lastDate: DateTime(2100));
              if (d != null && mounted) setState(() => _date = dateIso(d));
            },
            child: InputDecorator(
              decoration: InputDecoration(
                  labelText: t('Constaté le'),
                  border: const OutlineInputBorder(),
                  suffixIcon: const Icon(Icons.calendar_today)),
              child: Text(dateFr(_date)),
            ),
          ),
        ),
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: DropdownButtonFormField<String>(
            initialValue: categoriesDommage.containsKey(_categorie) ? _categorie : 'autre',
            isExpanded: true,
            decoration: InputDecoration(labelText: t('Catégorie'), border: const OutlineInputBorder()),
            items: [for (final e in categoriesDommage.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
            onChanged: (x) => setState(() => _categorie = x ?? 'autre'),
          ),
        ),
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: TextField(
            controller: _description,
            decoration: InputDecoration(
                labelText: t('Description'),
                hintText: t('Ex. : rayure portière avant droite, jante avant gauche frottée'),
                errorText: _erreurs['description'],
                border: const OutlineInputBorder()),
          ),
        ),
        _champMontant(_pieces, 'montant_pieces', t('Pièces')),
        _champMontant(_mainOeuvre, 'montant_main_oeuvre', t('Main-d\'œuvre')),
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: Text('${t('Montant des réparations')} : ${euros(_total)}',
              style: Theme.of(context).textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
        ),
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: TextField(
            controller: _devis,
            decoration: InputDecoration(
                labelText: t('Devis / facture de réparation'),
                helperText: t('Référence du devis ou de la facture du garage (à montrer au locataire).'),
                helperMaxLines: 2,
                border: const OutlineInputBorder()),
          ),
        ),
        if (_photo == null && photoServeur != null)
          Padding(
            padding: const EdgeInsets.only(bottom: 8),
            child: ImageProtegee(url: photoServeur, hauteur: 160),
          ),
        if (_photo != null)
          Padding(
            padding: const EdgeInsets.only(bottom: 8),
            child: Text(t('Nouvelle photo sélectionnée.'), style: const TextStyle(color: Colors.green)),
          ),
        Wrap(spacing: 8, children: [
          OutlinedButton.icon(
              onPressed: () => _choisirPhoto(ImageSource.camera),
              icon: const Icon(Icons.photo_camera),
              label: Text(t('Photo'))),
          OutlinedButton.icon(
              onPressed: () => _choisirPhoto(ImageSource.gallery),
              icon: const Icon(Icons.photo_library),
              label: Text(t('Galerie'))),
        ]),
        const SizedBox(height: 24),
        FilledButton.icon(
          onPressed: _envoi ? null : _enregistrer,
          icon: const Icon(Icons.save),
          label: Text(t('Enregistrer')),
        ),
      ]),
    );
  }
}
