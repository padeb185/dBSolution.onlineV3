import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../api/api_client.dart';
import '../l10n/langue.dart';
import '../widgets/format.dart';

/// Courses VTC de la société (API `pro/vtc/…`) : liste des relevés et saisie d'une course depuis le téléphone.
/// Un chauffeur voit et saisit ses propres courses ; la direction, celles de tous les chauffeurs.
/// Les rapports, la rentabilité et la fiscalité restent sur le site (dBSolution).
class ProVtcCourses extends StatefulWidget {
  const ProVtcCourses({super.key});

  @override
  State<ProVtcCourses> createState() => _ProVtcCoursesState();
}

class _ProVtcCoursesState extends State<ProVtcCourses> {
  late Future<List<Map<String, dynamic>>> _donnees;

  @override
  void initState() {
    super.initState();
    _charger();
  }

  void _charger() {
    final api = context.read<ApiClient>();
    _donnees = Future.wait([
      api.get('pro/vtc/').then((r) => Map<String, dynamic>.from(r as Map)),
      api.get('pro/vtc/courses/', params: {'limite': '100'}).then((r) => Map<String, dynamic>.from(r as Map)),
    ]);
    // Les erreurs sont affichées par le FutureBuilder
    _donnees.catchError((Object _) => <Map<String, dynamic>>[]);
  }

  Future<void> _ajouter(Map<String, dynamic> contexte) async {
    final ok = await Navigator.push<bool>(
        context, MaterialPageRoute(builder: (_) => ProVtcCourseFormEcran(contexte: contexte)));
    if (ok == true && mounted) setState(_charger);
  }

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<List<Map<String, dynamic>>>(
      future: _donnees,
      builder: (context, snap) {
        if (snap.connectionState != ConnectionState.done) return const Center(child: CircularProgressIndicator());
        if (snap.hasError || (snap.data ?? []).length < 2) {
          return RefreshIndicator(
            onRefresh: () async => setState(_charger),
            child: ListView(
              physics: const AlwaysScrollableScrollPhysics(),
              children: [
                Padding(
                  padding: const EdgeInsets.all(24),
                  child: Text('${snap.error ?? t('Courses indisponibles')}', textAlign: TextAlign.center),
                ),
              ],
            ),
          );
        }
        final contexte = snap.data![0];
        final courses = [
          for (final c in (snap.data![1]['courses'] as List? ?? [])) Map<String, dynamic>.from(c as Map)
        ];
        final mois = Map<String, dynamic>.from(contexte['mois'] as Map? ?? {});
        final admin = contexte['admin'] == true;
        final lectureSeule = contexte['lecture_seule'] == true;
        return Scaffold(
          floatingActionButton: lectureSeule
              ? null
              : FloatingActionButton.extended(
                  onPressed: () => _ajouter(contexte),
                  icon: const Icon(Icons.add),
                  label: Text(t('Course')),
                ),
          body: RefreshIndicator(
            onRefresh: () async {
              setState(_charger);
              try {
                await _donnees;
              } catch (_) {}
            },
            child: ListView(
              physics: const AlwaysScrollableScrollPhysics(),
              padding: const EdgeInsets.only(bottom: 88),
              children: [
                Card(
                  margin: const EdgeInsets.all(12),
                  child: Padding(
                    padding: const EdgeInsets.all(16),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(t('Ce mois-ci'), style: Theme.of(context).textTheme.titleMedium),
                        const SizedBox(height: 8),
                        Wrap(
                          spacing: 24,
                          runSpacing: 8,
                          children: [
                            _chiffre(context, t('Courses'), '${mois['courses'] ?? 0}'),
                            _chiffre(context, t('Kilomètres'), km(mois['km'] ?? 0)),
                            _chiffre(context, t('Brut HT'), euros(mois['brut'] ?? 0)),
                            _chiffre(context, t('Net'), euros(mois['net'] ?? 0)),
                          ],
                        ),
                        const SizedBox(height: 8),
                        Text(t('Les rapports et la rentabilité se consultent sur le site.'),
                            style: Theme.of(context).textTheme.bodySmall),
                      ],
                    ),
                  ),
                ),
                if (courses.isEmpty)
                  Padding(
                    padding: const EdgeInsets.all(24),
                    child: Text(t('Aucune course'), textAlign: TextAlign.center),
                  ),
                for (final c in courses) ...[
                  ListTile(
                    leading: const Icon(Icons.local_taxi_outlined),
                    title: Text([
                      dateFr(c['date_debut']),
                      if (c['date_fin'] != null) '→ ${dateFr(c['date_fin'])}',
                      if ('${c['plateforme'] ?? ''}'.isNotEmpty) '· ${c['plateforme']}',
                    ].join(' ')),
                    subtitle: Text([
                      if (admin) '${c['chauffeur'] ?? ''}',
                      if ('${c['immatriculation'] ?? ''}'.isNotEmpty) '${c['immatriculation']}',
                      t('{n} course(s)', {'n': '${c['nb_courses'] ?? 1}'}),
                      if (c['km'] != null) km(c['km']),
                      t('Net : {montant}', {'montant': euros(c['net'] ?? 0)}),
                    ].where((e) => e.isNotEmpty).join(' · ')),
                    trailing: Text(euros(c['montant_brut'] ?? 0), style: Theme.of(context).textTheme.titleMedium),
                  ),
                  const Divider(height: 1),
                ],
              ],
            ),
          ),
        );
      },
    );
  }

  Widget _chiffre(BuildContext context, String libelle, String valeur) => Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(libelle, style: Theme.of(context).textTheme.bodySmall),
          Text(valeur, style: Theme.of(context).textTheme.titleMedium),
        ],
      );
}

/// Saisie d'une course ou d'un relevé de plateforme (POST `pro/vtc/courses/`). Montants hors TVA.
class ProVtcCourseFormEcran extends StatefulWidget {
  const ProVtcCourseFormEcran({super.key, required this.contexte});

  /// Réponse de `pro/vtc/` : droits, chauffeur(s), véhicules VTC, plateformes.
  final Map<String, dynamic> contexte;

  @override
  State<ProVtcCourseFormEcran> createState() => _ProVtcCourseFormEcranState();
}

class _ProVtcCourseFormEcranState extends State<ProVtcCourseFormEcran> {
  final _cle = GlobalKey<FormState>();
  final _nbCourses = TextEditingController(text: '1');
  final _km = TextEditingController();
  final _brut = TextEditingController();
  final _tva = TextEditingController();
  final _commission = TextEditingController();
  final _pourboires = TextEditingController();
  final _reference = TextEditingController();
  final _remarques = TextEditingController();
  DateTime _date = DateTime.now();
  String? _chauffeur;
  String? _vehicule;
  String? _plateforme;
  bool _envoi = false;
  Map<String, String> _erreurs = {};

  bool get _admin => widget.contexte['admin'] == true;

  List<Map<String, dynamic>> _liste(String cle) =>
      [for (final c in (widget.contexte[cle] as List? ?? [])) Map<String, dynamic>.from(c as Map)];

  @override
  void initState() {
    super.initState();
    final moi = widget.contexte['chauffeur'] as Map?;
    if (moi != null) {
      _chauffeur = moi['id'] as String?;
      _vehicule = moi['vehicule_habituel'] as String?;
    }
    // Le véhicule habituel n'est proposé que s'il est encore en service VTC
    if (_vehicule != null && !_liste('vehicules').any((v) => v['id'] == _vehicule)) _vehicule = null;
  }

  @override
  void dispose() {
    for (final c in [_nbCourses, _km, _brut, _tva, _commission, _pourboires, _reference, _remarques]) {
      c.dispose();
    }
    super.dispose();
  }

  String _decimal(TextEditingController c) => c.text.trim().replaceAll(',', '.');

  Future<void> _enregistrer() async {
    if (!_cle.currentState!.validate()) return;
    if (_admin && _chauffeur == null) {
      setState(() => _erreurs = {'chauffeur': t('Ce champ est obligatoire.')});
      return;
    }
    setState(() {
      _envoi = true;
      _erreurs = {};
    });
    try {
      await context.read<ApiClient>().post('pro/vtc/courses/', {
        if (_chauffeur != null) 'chauffeur': _chauffeur,
        'vehicule': _vehicule ?? '',
        'plateforme': _plateforme ?? '',
        'date_debut': dateIso(_date),
        'nb_courses': _nbCourses.text.trim(),
        'km': _km.text.trim(),
        'montant_brut': _decimal(_brut),
        'tva': _decimal(_tva),
        'commission': _decimal(_commission),
        'pourboires': _decimal(_pourboires),
        'reference': _reference.text.trim(),
        'remarques': _remarques.text.trim(),
      });
      if (mounted) Navigator.pop(context, true);
    } on ApiException catch (e) {
      if (!mounted) return;
      setState(() => _erreurs = e.champs);
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    } finally {
      if (mounted) setState(() => _envoi = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    const nombres = TextInputType.numberWithOptions(decimal: true);
    final vehicules = _liste('vehicules');
    final plateformes = _liste('plateformes');
    return Scaffold(
      appBar: AppBar(title: Text(t('Course'))),
      body: Form(
        key: _cle,
        child: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            ListTile(
              contentPadding: EdgeInsets.zero,
              leading: const Icon(Icons.event),
              title: Text(t('Date')),
              subtitle: Text(dateFr(dateIso(_date))),
              onTap: () async {
                final d = await showDatePicker(
                  context: context,
                  initialDate: _date,
                  firstDate: DateTime(2000),
                  lastDate: DateTime.now(),
                );
                if (d != null) setState(() => _date = d);
              },
            ),
            if (_admin) ...[
              DropdownButtonFormField<String>(
                initialValue: _chauffeur,
                isExpanded: true,
                decoration: InputDecoration(labelText: t('Chauffeur'), errorText: _erreurs['chauffeur']),
                items: [
                  for (final c in _liste('chauffeurs'))
                    DropdownMenuItem(value: c['id'] as String, child: Text('${c['nom']}')),
                ],
                onChanged: (v) => setState(() => _chauffeur = v),
              ),
              const SizedBox(height: 12),
            ],
            DropdownButtonFormField<String>(
              initialValue: _vehicule,
              isExpanded: true,
              decoration: InputDecoration(labelText: t('Véhicule'), errorText: _erreurs['vehicule']),
              items: [
                DropdownMenuItem(value: null, child: Text(t('Non renseigné'))),
                for (final v in vehicules)
                  DropdownMenuItem(
                    value: v['id'] as String,
                    child: Text(['${v['immatriculation'] ?? ''}', '${v['marque'] ?? ''}', '${v['modele'] ?? ''}']
                        .where((e) => e.isNotEmpty)
                        .join(' ')),
                  ),
              ],
              onChanged: (v) => setState(() => _vehicule = v),
            ),
            const SizedBox(height: 12),
            DropdownButtonFormField<String>(
              initialValue: _plateforme,
              isExpanded: true,
              decoration: InputDecoration(labelText: t('Plateforme / origine'), errorText: _erreurs['plateforme']),
              items: [
                DropdownMenuItem(value: null, child: Text(t('Non renseigné'))),
                for (final p in plateformes)
                  DropdownMenuItem(value: p['code'] as String, child: Text('${p['libelle']}')),
              ],
              onChanged: (v) => setState(() => _plateforme = v),
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _brut,
              keyboardType: nombres,
              decoration: InputDecoration(
                  labelText: t('Chiffre d\'affaires brut (HT)'), suffixText: '€', errorText: _erreurs['montant_brut']),
              validator: (v) => (v == null || v.trim().isEmpty) ? t('Ce champ est obligatoire.') : null,
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _nbCourses,
              keyboardType: TextInputType.number,
              decoration: InputDecoration(labelText: t('Nombre de courses'), errorText: _erreurs['nb_courses']),
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _km,
              keyboardType: TextInputType.number,
              decoration: InputDecoration(labelText: t('Kilomètres'), errorText: _erreurs['km']),
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _commission,
              keyboardType: nombres,
              decoration: InputDecoration(
                labelText: t('Commission de la plateforme (HT)'),
                suffixText: '€',
                helperText: t('Vide : calculée avec la commission habituelle de la plateforme.'),
                helperMaxLines: 2,
                errorText: _erreurs['commission'],
              ),
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _pourboires,
              keyboardType: nombres,
              decoration: InputDecoration(
                  labelText: t('Pourboires et primes'), suffixText: '€', errorText: _erreurs['pourboires']),
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _tva,
              keyboardType: nombres,
              decoration: InputDecoration(labelText: t('TVA'), suffixText: '€', errorText: _erreurs['tva']),
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _reference,
              decoration: InputDecoration(labelText: t('Référence du relevé'), errorText: _erreurs['reference']),
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _remarques,
              maxLines: 2,
              decoration: InputDecoration(labelText: t('Remarques'), errorText: _erreurs['remarques']),
            ),
            if (_erreurs['__all__'] != null || _erreurs['detail'] != null) ...[
              const SizedBox(height: 12),
              Text(_erreurs['__all__'] ?? _erreurs['detail']!,
                  style: TextStyle(color: Theme.of(context).colorScheme.error)),
            ],
            const SizedBox(height: 24),
            FilledButton.icon(
              onPressed: _envoi ? null : _enregistrer,
              icon: _envoi
                  ? const SizedBox(width: 18, height: 18, child: CircularProgressIndicator(strokeWidth: 2))
                  : const Icon(Icons.check),
              label: Text(t('Enregistrer')),
            ),
          ],
        ),
      ),
    );
  }
}
