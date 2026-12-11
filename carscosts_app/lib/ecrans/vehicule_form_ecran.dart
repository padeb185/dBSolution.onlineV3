import 'dart:io';

import 'package:image_picker/image_picker.dart';
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../api/api_client.dart';
import '../achats/abonnement.dart';
import '../api/session.dart';
import '../l10n/langue.dart';
import '../l10n/unites.dart';
import '../modeles/catalogue.dart';
import '../modeles/ressources.dart';
import '../widgets/champ_pays.dart';
import '../widgets/champ_suggestions.dart';
import '../widgets/logo_marque.dart';
import '../widgets/fichiers.dart';
import '../widgets/format.dart';
import '../widgets/saisie_montant.dart';
import '../modeles/pays.dart';
import '../modeles/plaques_regions.dart';
import '../widgets/plaque.dart';
import 'formules_ecran.dart';
import 'vin_ecran.dart';

/// Création / modification d'un véhicule (avec lecture du VIN).
class VehiculeFormEcran extends StatefulWidget {
  const VehiculeFormEcran({super.key, this.vehicule, this.prerempli});

  final Map<String, dynamic>? vehicule;

  /// Nouveau véhicule : champs choisis page par page (marque, modèle, génération, variante)
  final Map<String, dynamic>? prerempli;

  @override
  State<VehiculeFormEcran> createState() => _VehiculeFormEcranState();
}

class _VehiculeFormEcranState extends State<VehiculeFormEcran> {
  final _cle = GlobalKey<FormState>();
  static const _textes = [
    'marque', 'modele', 'version', 'puissance_ch', 'immatriculation', 'vin', 'annee', 'prix_achat',
    'kilometrage_achat', 'valeur_estimee', 'couleur',
  ];
  final Map<String, TextEditingController> _c = {};
  String _energie = 'essence';
  // Courroie de distribution : reprise du référentiel (variante choisie), conservée telle quelle
  String _distribution = '';
  int? _courroieKm;
  int? _courroieAns;
  String _typeVehicule = 'personnel';
  String _pays = 'BE';
  // Plaques nord-américaines : État / province (et comté pour les États-Unis)
  String _region = '';
  final _comte = TextEditingController();
  List<String> _comtes = const [];
  // Formats d'immatriculation par pays (aide à la saisie, comme dans dBSolution)
  // {ISO: [{libelle, regex}]} ; regex sur la saisie normalisée (majuscules, séparateurs → un espace)
  static Map<String, List<Map<String, String>>> _formats = {};
  // Plaque personnalisée (tous les pays) : 1 à 8 caractères A-Z / 0-9
  static Map<String, String> _formatPerso = {
    'libelle': 'Personnalisée (1 à 8 caractères : A-Z, 0-9)',
    'regex': r'^[A-Z0-9]{1,8}$',
  };
  bool _personnalisee = false;
  String? _miseEnCirculation;
  String? _dateAchat;
  bool _archive = false;
  // Unités propres au véhicule ('' : celles des réglages du compte)
  String _uniteDistance = '';
  String _uniteVolume = '';

  Unites get _unites => Unites.de({'unite_distance': _uniteDistance, 'unite_volume': _uniteVolume});
  String? _photo;
  Map<String, String> _erreurs = {};
  bool _envoi = false;
  String? _infoVin;

  bool get _modification => widget.vehicule != null;

  @override
  void initState() {
    super.initState();
    final v = widget.vehicule ?? widget.prerempli ?? {};
    for (final n in _textes) {
      _c[n] = TextEditingController(
          text: n == 'prix_achat' || n == 'valeur_estimee' ? texteMontant(v[n]) : v[n]?.toString() ?? '');
    }
    _energie = (v['energie'] as String?) ?? 'essence';
    _distribution = (v['distribution'] as String?) ?? '';
    _courroieKm = (v['courroie_km'] as num?)?.toInt();
    _courroieAns = (v['courroie_ans'] as num?)?.toInt();
    _typeVehicule = (v['type_vehicule'] as String?) ?? 'personnel';
    // Nouveau véhicule : pays par défaut des réglages
    final pays = ((v['pays_immatriculation'] as String?) ??
            context.read<Session>().utilisateur?['pays_defaut'] as String?)
        ?.toUpperCase();
    _pays = paysImmatriculation.containsKey(pays) ? pays! : 'BE';
    _region = (v['region_plaque'] as String?) ?? '';
    _comte.text = (v['comte_plaque'] as String?) ?? '';
    _chargerComtes();
    _personnalisee = v['plaque_personnalisee'] == true;
    if (_formats.isEmpty) {
      context.read<ApiClient>().get('plaques/').then((r) {
        final f = Map<String, dynamic>.from((r as Map)['formats'] as Map? ?? {});
        final perso = r['personnalisee'] as Map?;
        if (mounted) {
          setState(() {
            _formats = {
              for (final e in f.entries)
                e.key: [for (final x in e.value as List) Map<String, String>.from((x as Map).map((k, v) => MapEntry('$k', '$v')))],
            };
            if (perso != null) _formatPerso = perso.map((k, v) => MapEntry('$k', '$v'));
          });
        }
      }).catchError((_) {});
    }
    _miseEnCirculation = v['date_mise_en_circulation'] as String?;
    _dateAchat = v['date_achat'] as String?;
    _archive = v['archive'] == true;
    // Marques et modèles proposés pendant la saisie
    Catalogue.charger(context.read<ApiClient>()).then((_) {
      if (mounted) setState(() {});
    });
    _uniteDistance = (v['unite_distance'] as String?) ?? '';
    _uniteVolume = (v['unite_volume'] as String?) ?? '';
    // Kilométrage à l'achat affiché dans l'unité du véhicule (enregistré en km)
    final kmAchat = enDouble(v['kilometrage_achat']);
    if (kmAchat != null) _c['kilometrage_achat']!.text = _unites.depuisKm(kmAchat).round().toString();
  }

  /// Saisie normalisée comme sur le serveur : majuscules, séparateurs (espace, tiret, point…) → un espace
  static String _normaliser(String texte) =>
      texte.toUpperCase().trim().replaceAll(RegExp(r'[\s\-\u2010-\u2015._·/]+'), ' ');

  bool _correspond(Map<String, String> f, String texte) {
    try {
      return RegExp(f['regex'] ?? r'^$').hasMatch(texte);
    } catch (_) {
      return false;
    }
  }

  /// Liste des formats de plaque du pays (✓ sur celui que suit la saisie) et choix « plaque personnalisée ».
  Widget _formatsPlaque(String saisie) {
    final normale = _normaliser(saisie);
    final collee = normale.replaceAll(' ', '');
    final formats = _formats[_pays] ?? const <Map<String, String>>[];
    final petit = Theme.of(context).textTheme.bodySmall;
    Widget ligne(Map<String, String> f, bool ok) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 1),
          child: Row(children: [
            Icon(ok ? Icons.check_circle : Icons.radio_button_unchecked,
                size: 16, color: ok ? Colors.green : Theme.of(context).disabledColor),
            const SizedBox(width: 6),
            Expanded(child: Text(f['libelle'] ?? '', style: petit?.copyWith(fontWeight: ok ? FontWeight.bold : null))),
          ]),
        );
    final persoOk = _correspond(_formatPerso, collee);
    return Padding(
      padding: const EdgeInsets.only(bottom: 12),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        if (!_personnalisee) ...[
          if (formats.isEmpty)
            Text(t('Format libre pour ce pays : lettres, chiffres, espaces et tirets.'), style: petit)
          else ...[
            Text(t('Formats acceptés'), style: petit?.copyWith(fontWeight: FontWeight.w600)),
            for (final f in formats) ligne(f, normale.isNotEmpty && _correspond(f, normale)),
            if (normale.isNotEmpty && !formats.any((f) => _correspond(f, normale)))
              Text(t('Aucun format ne correspond : le numéro sera enregistré tel quel.'),
                  style: petit?.copyWith(color: Colors.orange.shade800)),
          ],
        ],
        SwitchListTile(
          contentPadding: EdgeInsets.zero,
          dense: true,
          title: Text(t('Plaque personnalisée')),
          subtitle: Text(_formatPerso['libelle'] ?? ''),
          value: _personnalisee,
          onChanged: (v) => setState(() => _personnalisee = v),
        ),
        if (_personnalisee && collee.isNotEmpty)
          Text(
            persoOk
                ? t('{n} / 8 caractères', {'n': collee.length})
                : t('De 1 à 8 caractères, lettres A-Z et chiffres uniquement.'),
            style: petit?.copyWith(color: persoOk ? Colors.green.shade700 : Colors.red),
          ),
      ]),
    );
  }

  /// Comtés de l'État choisi (plaques des États-Unis), chargés depuis l'API
  void _chargerComtes() {
    if (_pays != 'US' || _region.isEmpty) {
      _comtes = const [];
      return;
    }
    final etat = _region;
    context.read<ApiClient>().get('plaques/', params: {'etat': etat}).then((r) {
      if (mounted && etat == _region) setState(() => _comtes = List<String>.from((r as Map)['comtes'] as List? ?? []));
    }).catchError((_) {});
  }

  @override
  void dispose() {
    _comte.dispose();
    for (final c in _c.values) {
      c.dispose();
    }
    super.dispose();
  }

  Future<void> _lireVin() async {
    final vin = await Navigator.push<String>(context, MaterialPageRoute(builder: (_) => const VinEcran()));
    if (vin == null || !mounted) return;
    _c['vin']!.text = vin;
    try {
      final d = Map<String, dynamic>.from(await context.read<ApiClient>().get('vin/', params: {'vin': vin}) as Map);
      setState(() {
        if (_c['marque']!.text.isEmpty && d['brand'] != null) _c['marque']!.text = _titre(d['brand'].toString());
        final annee = d['model_year'] ?? d['production_year'];
        if (_c['annee']!.text.isEmpty && annee != null) _c['annee']!.text = annee.toString();
        _infoVin = [if (d['brand'] != null) d['brand'], if (annee != null) t('année {annee}', {'annee': annee})].join(' – ');
      });
    } on ApiException catch (e) {
      setState(() => _infoVin = e.message);
    }
  }

  String _titre(String s) => s.isEmpty ? s : s[0].toUpperCase() + s.substring(1).toLowerCase();

  Future<void> _enregistrer() async {
    if (!_cle.currentState!.validate()) return;
    final api = context.read<ApiClient>();
    String? v(String n) => _c[n]!.text.trim().isEmpty ? null : _c[n]!.text.trim().replaceAll(',', '.');
    final donnees = <String, dynamic>{
      for (final n in ['marque', 'modele', 'version', 'immatriculation', 'couleur']) n: _c[n]!.text.trim(),
      'puissance_ch': int.tryParse(v('puissance_ch') ?? ''),
      'vin': _c['vin']!.text.trim().toUpperCase(),
      'annee': int.tryParse(v('annee') ?? ''),
      'prix_achat': v('prix_achat'),
      'kilometrage_achat': double.tryParse(v('kilometrage_achat') ?? '') == null
          ? null
          : _unites.versKm(double.parse(v('kilometrage_achat')!)).round(),
      'valeur_estimee': v('valeur_estimee'),
      'energie': _energie,
      'distribution': _distribution,
      'courroie_km': _courroieKm,
      'courroie_ans': _courroieAns,
      'type_vehicule': _typeVehicule,
      'pays_immatriculation': _pays,
      'plaque_personnalisee': _personnalisee,
      'region_plaque': regionsPlaque.containsKey(_pays) || _pays == 'FR' ? _region : '',
      'comte_plaque': _pays == 'US' ? _comte.text.trim() : '',
      'date_mise_en_circulation': _miseEnCirculation,
      'date_achat': _dateAchat,
      'archive': _archive,
      'unite_distance': _uniteDistance,
      'unite_volume': _uniteVolume,
    };
    final chemin = _modification ? 'vehicules/${widget.vehicule!['id']}/' : 'vehicules/';
    setState(() {
      _envoi = true;
      _erreurs = {};
    });
    try {
      if (_photo == null) {
        _modification ? await api.patch(chemin, donnees) : await api.post(chemin, donnees);
      } else {
        await api.envoyerAvecFichiers(_modification ? 'PATCH' : 'POST', chemin, donnees, [FichierEnvoi('photo', _photo!)]);
      }
      if (mounted) Navigator.pop(context, true);
    } on ApiException catch (e) {
      if (!mounted) return;
      if (e.statut == 403 && e.champs['code'] == 'limite_formule') {
        // Limite de la formule atteinte (ajout ou désarchivage) : proposer une formule supérieure
        final ab = context.read<Abonnement>();
        await Navigator.push(context, MaterialPageRoute(builder: (_) => FormulesEcran(raison: ab.messageLimite(e.champs))));
        return;
      }
      setState(() => _erreurs = e.champs);
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    } finally {
      if (mounted) setState(() => _envoi = false);
    }
  }

  /// Version choisie dans les suggestions : libellé, puissance et énergie du catalogue.
  void _choisirVersion(String libelle) {
    final m = Catalogue.motorisations(_c['marque']!.text, _c['modele']!.text)
        .where((x) => x.libelle == libelle)
        .firstOrNull;
    if (m == null) return;
    setState(() {
      _c['version']!.text = m.version;
      if (m.ch != null) _c['puissance_ch']!.text = '${m.ch}';
      if (m.energie != null && energies.containsKey(m.energie)) _energie = m.energie!;
    });
  }

  Widget _texte(String nom, String libelle,
      {bool obligatoire = false, TextInputType? clavier, String? suffixe, Widget? bouton, String? aide}) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 12),
      child: TextFormField(
        controller: _c[nom],
        keyboardType: clavier,
        inputFormatters: formateursMontant(nom, suffixe),
        textCapitalization: nom == 'vin' || nom == 'immatriculation' ? TextCapitalization.characters : TextCapitalization.sentences,
        decoration: InputDecoration(
          labelText: libelle + (obligatoire ? ' *' : ''),
          suffixText: suffixe,
          suffixIcon: bouton,
          helperText: aide,
          errorText: _erreurs[nom],
          border: const OutlineInputBorder(),
        ),
        validator: (v) => obligatoire && (v == null || v.trim().isEmpty) ? t('Champ obligatoire') : null,
      ),
    );
  }

  Widget _date(String libelle, String? valeur, ValueChanged<String?> choisir) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 12),
      child: InkWell(
        onTap: () async {
          final d = await showDatePicker(
            context: context,
            initialDate: DateTime.tryParse(valeur ?? '') ?? DateTime.now(),
            firstDate: DateTime(1950),
            lastDate: DateTime(2100),
          );
          if (d != null) setState(() => choisir(dateIso(d)));
        },
        child: InputDecorator(
          decoration: InputDecoration(labelText: libelle, border: const OutlineInputBorder(), suffixIcon: const Icon(Icons.calendar_today)),
          child: Text(valeur == null ? '—' : dateFr(valeur)),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    const nombres = TextInputType.numberWithOptions(decimal: true);
    final mobile = Platform.isIOS || Platform.isAndroid;
    return Scaffold(
      appBar: AppBar(title: Text(_modification ? t('Modifier le véhicule') : t('Nouveau véhicule'))),
      body: Form(
        key: _cle,
        child: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            _texte('vin', t('VIN (numéro de châssis)'),
                bouton: IconButton(icon: const Icon(Icons.qr_code_scanner), tooltip: t('Lire le VIN'), onPressed: _lireVin)),
            if (_infoVin != null) Padding(padding: const EdgeInsets.only(bottom: 12), child: Text(_infoVin!)),
            // Suggestions : marques selon les premières lettres, puis modèles de la marque choisie
            Padding(
              padding: const EdgeInsets.only(bottom: 12),
              child: ChampSuggestions(
                controleur: _c['marque']!,
                libelle: t('Marque'),
                obligatoire: true,
                erreur: _erreurs['marque'],
                suggestions: Catalogue.suggestionsMarques,
                onChoisi: (_) => setState(() {}),
                icone: (marque) => Catalogue.logo(marque) == null ? null : LogoMarque(marque: marque, taille: 32),
              ),
            ),
            Padding(
              padding: const EdgeInsets.only(bottom: 12),
              child: ChampSuggestions(
                controleur: _c['modele']!,
                libelle: t('Modèle'),
                obligatoire: true,
                erreur: _erreurs['modele'],
                suggestions: (saisie) => Catalogue.suggestionsModeles(_c['marque']!.text, saisie),
              ),
            ),
            // Versions du modèle (catalogue) : choisir une version remplit la puissance et l'énergie
            Padding(
              padding: const EdgeInsets.only(bottom: 12),
              child: ChampSuggestions(
                controleur: _c['version']!,
                libelle: t('Version / finition'),
                erreur: _erreurs['version'],
                suggestions: (saisie) => [
                  for (final m in Catalogue.suggestionsVersions(_c['marque']!.text, _c['modele']!.text, saisie,
                      annee: int.tryParse(_c['annee']!.text.trim())))
                    m.libelle,
                ],
                onChoisi: _choisirVersion,
              ),
            ),
            ValueListenableBuilder<TextEditingValue>(
              valueListenable: _c['puissance_ch']!,
              builder: (context, valeur, _) {
                final ch = int.tryParse(valeur.text.trim());
                return _texte('puissance_ch', t('Puissance'),
                    clavier: TextInputType.number,
                    suffixe: 'ch',
                    aide: ch == null ? null : t('{kw} kW', {'kw': (ch * 0.73549875).round()}));
              },
            ),
            _texte('immatriculation', t('Immatriculation')),
            // Formats du pays (comme dBSolution) : celui qui correspond à la saisie est coché ; plaque personnalisée
            ValueListenableBuilder<TextEditingValue>(
              valueListenable: _c['immatriculation']!,
              builder: (context, valeur, _) => _formatsPlaque(valeur.text),
            ),
            // Aperçu de la plaque (pays choisi ci-dessous)
            ValueListenableBuilder<TextEditingValue>(
              valueListenable: _c['immatriculation']!,
              builder: (context, valeur, _) => valeur.text.trim().isEmpty
                  ? const SizedBox.shrink()
                  : Padding(
                      padding: const EdgeInsets.only(bottom: 12),
                      child: Align(
                        alignment: Alignment.centerLeft,
                        child: Plaque(
                            numero: valeur.text.trim(),
                            pays: _pays,
                            region: _region,
                            comte: _comte.text,
                            hauteur: 36),
                      ),
                    ),
            ),
            Padding(
              padding: const EdgeInsets.only(bottom: 12),
              child: DropdownButtonFormField<String>(
                // Clé : l'énergie suit la version choisie dans les suggestions
                key: ValueKey(_energie),
                initialValue: _energie,
                decoration: InputDecoration(labelText: t('Énergie'), border: const OutlineInputBorder()),
                items: [for (final e in energies.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
                onChanged: (v) => setState(() => _energie = v ?? 'essence'),
              ),
            ),
            Padding(
              padding: const EdgeInsets.only(bottom: 12),
              child: DropdownButtonFormField<String>(
                initialValue: _typeVehicule,
                decoration: InputDecoration(
                  labelText: t('Type de véhicule'),
                  helperText: t('Règles de TVA et de déductibilité (onglet Déductibilité).'),
                  border: const OutlineInputBorder(),
                ),
                items: [for (final e in typesVehicule.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
                onChanged: (v) => setState(() => _typeVehicule = v ?? 'personnel'),
              ),
            ),
            Padding(
              padding: const EdgeInsets.only(bottom: 12),
              child: ChampPays(
                valeur: _pays,
                libelle: t('Pays d\'immatriculation'),
                onChanged: (code) => setState(() {
                  _pays = code;
                  if (!((regionsPlaque[code]?.containsKey(_region) ?? false) ||
                      (code == 'FR' && departementsFrance.containsKey(_region)))) {
                    _region = '';
                  }
                  _chargerComtes();
                }),
              ),
            ),
            // États-Unis, Canada, Mexique : la plaque dépend de l'État / de la province
            if (regionsPlaque.containsKey(_pays))
              Padding(
                padding: const EdgeInsets.only(bottom: 12),
                child: DropdownButtonFormField<String>(
                  key: ValueKey('region-$_pays'),
                  initialValue: _region,
                  isExpanded: true,
                  decoration: InputDecoration(
                    labelText: _pays == 'CA' ? t('Province / territoire de la plaque') : t('État de la plaque'),
                    border: const OutlineInputBorder(),
                    errorText: _erreurs['region_plaque'],
                  ),
                  items: [
                    DropdownMenuItem(value: '', child: Text(t('Non précisé'))),
                    for (final e in (regionsPlaque[_pays]!.entries.toList()..sort((a, b) => a.value.nom.compareTo(b.value.nom))))
                      DropdownMenuItem(value: e.key, child: Text(e.value.nom, overflow: TextOverflow.ellipsis)),
                  ],
                  onChanged: (code) => setState(() {
                    _region = code ?? '';
                    _comte.clear();
                    _chargerComtes();
                  }),
                ),
              ),
            // France : numéro du département sur la bande bleue de droite (facultatif)
            if (_pays == 'FR')
              Padding(
                padding: const EdgeInsets.only(bottom: 12),
                child: DropdownButtonFormField<String>(
                  key: const ValueKey('departement'),
                  initialValue: departementsFrance.containsKey(_region) ? _region : '',
                  isExpanded: true,
                  decoration: InputDecoration(
                    labelText: t('Département (bande droite de la plaque)'),
                    border: const OutlineInputBorder(),
                    errorText: _erreurs['region_plaque'],
                  ),
                  items: [
                    DropdownMenuItem(value: '', child: Text(t('Non précisé'))),
                    for (final e in departementsFrance.entries)
                      DropdownMenuItem(value: e.key, child: Text('${e.key} – ${e.value}', overflow: TextOverflow.ellipsis)),
                  ],
                  onChanged: (code) => setState(() => _region = code ?? ''),
                ),
              ),
            // États-Unis : comté de l'État choisi (comme dBSolution) ; imprimé en bas de la plaque dans les États
            // qui l'indiquent (Géorgie, Tennessee, Floride…), ailleurs la devise de l'État reste affichée
            if (_pays == 'US' && _region.isNotEmpty)
              Padding(
                padding: const EdgeInsets.only(bottom: 12),
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  ChampSuggestions(
                    controleur: _comte,
                    libelle: t('Comté'),
                    erreur: _erreurs['comte_plaque'],
                    suggestions: (saisie) {
                      final q = saisie.trim().toLowerCase();
                      return [for (final c in _comtes) if (q.isEmpty || c.toLowerCase().contains(q)) c];
                    },
                    onChoisi: (_) => setState(() {}),
                  ),
                  Padding(
                    padding: const EdgeInsets.only(top: 4, left: 12),
                    child: Text(
                      (etatsUsa[_region]?.comte ?? false)
                          ? t('Imprimé sur la plaque de cet État.')
                          : t('Cet État n\'imprime pas le comté sur la plaque (la devise de l\'État est affichée).'),
                      style: Theme.of(context).textTheme.bodySmall,
                    ),
                  ),
                ]),
              ),
            _texte('annee', t('Année du modèle'), clavier: TextInputType.number),
            _date(t('Première mise en circulation'), _miseEnCirculation, (v) => _miseEnCirculation = v),
            _texte('couleur', t('Couleur')),
            const Divider(height: 24),
            Text(t('Unités du véhicule'), style: Theme.of(context).textTheme.titleMedium),
            Padding(
              padding: const EdgeInsets.only(top: 4, bottom: 8),
              child: Text(t('Par défaut, celles des réglages. Ex. voiture importée avec un compteur en miles.'),
                  style: Theme.of(context).textTheme.bodySmall),
            ),
            Padding(
              padding: const EdgeInsets.only(bottom: 12),
              child: DropdownButtonFormField<String>(
                initialValue: _uniteDistance,
                decoration: InputDecoration(labelText: t('Compteur'), border: const OutlineInputBorder()),
                items: [
                  DropdownMenuItem(
                      value: '', child: Text(t('Réglages du compte ({unite})', {'unite': Unites.compte.symboleDistance}))),
                  DropdownMenuItem(value: 'km', child: Text(t('Kilomètres'))),
                  DropdownMenuItem(value: 'mi', child: Text(t('Miles'))),
                ],
                onChanged: (v) => setState(() {
                  // Le kilométrage saisi est converti dans la nouvelle unité
                  final ancien = _unites;
                  _uniteDistance = v ?? '';
                  final n = double.tryParse(_c['kilometrage_achat']!.text.replaceAll(',', '.'));
                  if (n != null) _c['kilometrage_achat']!.text = _unites.depuisKm(ancien.versKm(n)).round().toString();
                }),
              ),
            ),
            Padding(
              padding: const EdgeInsets.only(bottom: 12),
              child: DropdownButtonFormField<String>(
                initialValue: _uniteVolume,
                decoration: InputDecoration(labelText: t('Volume de carburant'), border: const OutlineInputBorder()),
                items: [
                  DropdownMenuItem(
                      value: '', child: Text(t('Réglages du compte ({unite})', {'unite': Unites.compte.symboleVolume}))),
                  DropdownMenuItem(value: 'L', child: Text(t('Litres'))),
                  DropdownMenuItem(value: 'gal_us', child: Text(t('Gallons US'))),
                  DropdownMenuItem(value: 'gal_uk', child: Text(t('Gallons impériaux (UK)'))),
                ],
                onChanged: (v) => setState(() => _uniteVolume = v ?? ''),
              ),
            ),
            const Divider(height: 24),
            Text(t('Achat'), style: Theme.of(context).textTheme.titleMedium),
            const SizedBox(height: 8),
            _date(t('Date d\'achat'), _dateAchat, (v) => _dateAchat = v),
            _texte('prix_achat', t('Prix d\'achat'), clavier: nombres, suffixe: '€'),
            _texte('kilometrage_achat', t('Kilométrage à l\'achat'),
                clavier: TextInputType.number, suffixe: _unites.symboleDistance),
            _texte('valeur_estimee', t('Valeur de revente estimée'), clavier: nombres, suffixe: '€'),
            // Estimation automatique (serveur) : décote selon l'âge, l'énergie, le kilométrage et la marque
            if (widget.vehicule?['valeur_estimee_auto'] is Map)
              Builder(builder: (context) {
                final e = (widget.vehicule!['valeur_estimee_auto'] as Map).cast<String, dynamic>();
                return Card(
                  color: Colors.green.shade50,
                  child: ListTile(
                    leading: const Icon(Icons.trending_down),
                    title: Text(t('Estimation automatique : {valeur}', {'valeur': euros(e['valeur'])})),
                    subtitle: Text(t('Décote {d} % · coefficient de marque {c} · vide : estimation utilisée',
                        {'d': e['decote_pct'].toString(), 'c': e['coefficient'].toString()})),
                    trailing: TextButton(
                      onPressed: () => setState(() => _c['valeur_estimee']!.text = texteMontant(e['valeur'])),
                      child: Text(t('Utiliser')),
                    ),
                  ),
                );
              }),
            const Divider(height: 24),
            if (_photo != null)
              ClipRRect(borderRadius: BorderRadius.circular(8), child: Image.file(File(_photo!), height: 160, fit: BoxFit.cover))
            else if (widget.vehicule?['photo'] != null)
              ImageProtegee(url: widget.vehicule!['photo'] as String, hauteur: 160),
            Wrap(spacing: 8, children: [
              if (mobile)
                OutlinedButton.icon(
                  onPressed: () async {
                    final p = await ImagePicker().pickImage(source: ImageSource.camera, maxWidth: 1600, imageQuality: 85);
                    if (p != null) setState(() => _photo = p.path);
                  },
                  icon: const Icon(Icons.photo_camera),
                  label: Text(t('Photo du véhicule')),
                ),
              OutlinedButton.icon(
                onPressed: () async {
                  final p = await ImagePicker().pickImage(source: ImageSource.gallery, maxWidth: 1600, imageQuality: 85);
                  if (p != null) setState(() => _photo = p.path);
                },
                icon: const Icon(Icons.photo_library),
                label: Text(t('Choisir une photo')),
              ),
            ]),
            if (_modification) ...[
              SwitchListTile(
                contentPadding: EdgeInsets.zero,
                title: Text(t('Véhicule vendu (archivé)')),
                subtitle: _archive && widget.vehicule?['archive'] != true
                    ? Text(t('Pensez à imprimer le récapitulatif avant l\'archivage.'))
                    : null,
                value: _archive,
                onChanged: (v) => setState(() => _archive = v),
              ),
              if (_archive && widget.vehicule?['archive'] != true)
                Align(
                  alignment: Alignment.centerLeft,
                  child: TextButton.icon(
                    onPressed: () => ouvrirRecapitulatif(context, widget.vehicule!),
                    icon: const Icon(Icons.print),
                    label: Text(t('Récapitulatif du véhicule (PDF)')),
                  ),
                ),
            ],
            const SizedBox(height: 16),
            FilledButton.icon(
              onPressed: _envoi ? null : _enregistrer,
              icon: const Icon(Icons.check),
              label: Text(t('Enregistrer')),
            ),
          ],
        ),
      ),
    );
  }
}
