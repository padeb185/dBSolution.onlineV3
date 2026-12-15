import 'dart:convert';
import 'dart:math' as math;

import 'package:file_picker/file_picker.dart';
import 'package:fl_chart/fl_chart.dart';
import 'package:intl/intl.dart';
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../achats/abonnement.dart';
import '../api/api_client.dart';
import '../l10n/langue.dart';
import '../l10n/unites.dart';
import '../widgets/axes.dart';
import '../widgets/format.dart';
import '../widgets/saisie_montant.dart';
import 'formules_ecran.dart';

Map<String, String> get plateformesVtc => {
      'uber': 'Uber',
      'bolt': 'Bolt',
      'heetch': 'Heetch',
      'freenow': 'FREENOW',
      'cabify': 'Cabify',
      'direct': t('Clients directs'),
      'autre': t('Autre plateforme'),
    };

/// Champs du relevé à associer aux colonnes du fichier importé
Map<String, String> get champsImportVtc => {
      'date': t('Date'),
      'brut': t('Montant des courses (brut)'),
      'commission': t('Commission de la plateforme'),
      'pourboires': t('Pourboires'),
      'bonus': t('Primes et promotions'),
      'net': t('Montant net versé'),
      'courses': t('Nombre de courses'),
      'distance': t('Distance (km)'),
    };

/// Ouvre le suivi VTC du véhicule (formule Bronze minimum).
Future<void> ouvrirVtc(BuildContext context, Map<String, dynamic> vehicule) async {
  if (context.read<Abonnement>().formule == 'gratuit') {
    await Navigator.push(
        context,
        MaterialPageRoute(
            builder: (_) =>
                FormulesEcran(raison: t('Le suivi des revenus VTC est disponible à partir de la formule Bronze.'))));
    return;
  }
  await Navigator.push(context, MaterialPageRoute(builder: (_) => VtcEcran(vehicule: vehicule)));
}

/// Chauffeur VTC : revenus par plateforme, rentabilité du véhicule (bénéfice, par heure, par km), import des relevés.
class VtcEcran extends StatefulWidget {
  const VtcEcran({super.key, required this.vehicule});

  final Map<String, dynamic> vehicule;

  @override
  State<VtcEcran> createState() => _VtcEcranState();
}

class _VtcEcranState extends State<VtcEcran> {
  late Future<List<dynamic>> _donnees;
  int _annee = DateTime.now().year;
  String _periode = 'semaine';
  // Hypothèses du seuil de rentabilité (vide : valeurs observées, sinon par défaut côté serveur)
  final Map<String, String> _hyp = {};

  String get _id => '${widget.vehicule['id']}';
  Unites get _u => Unites.de(widget.vehicule);

  @override
  void initState() {
    super.initState();
    _charger();
  }

  void _charger() {
    final api = context.read<ApiClient>();
    _donnees = Future.wait([
      api.get('revenus-vtc/rentabilite/', params: {'vehicule': _id, 'annee': '$_annee', ..._hyp}),
      api.get('revenus-vtc/', params: {'vehicule': _id, 'annee': '$_annee'}),
    ]);
  }

  Future<void> _ouvrir(Map<String, dynamic>? revenu) async {
    final ok = await Navigator.push<bool>(
        context, MaterialPageRoute(builder: (_) => RevenuVtcEcran(vehicule: widget.vehicule, revenu: revenu)));
    if (ok == true && mounted) setState(_charger);
  }

  Future<void> _importer() async {
    final ok = await Navigator.push<bool>(
        context, MaterialPageRoute(builder: (_) => ImportVtcEcran(vehicule: widget.vehicule)));
    if (ok == true && mounted) setState(_charger);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('${t('Chauffeur VTC')} – ${widget.vehicule['marque']} ${widget.vehicule['modele']}'),
        actions: [
          IconButton(tooltip: t('Importer un relevé'), icon: const Icon(Icons.upload_file), onPressed: _importer),
        ],
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () => _ouvrir(null),
        icon: const Icon(Icons.add),
        label: Text(t('Ajouter des revenus')),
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
            final r = Map<String, dynamic>.from(snap.data![0] as Map);
            final liste = [for (final x in (snap.data![1] as List)) Map<String, dynamic>.from(x as Map)];
            final annees = [for (final a in (r['annees'] as List? ?? [_annee])) (a as num).toInt()];
            if (!annees.contains(_annee)) annees.insert(0, _annee);
            return ListView(padding: const EdgeInsets.fromLTRB(12, 12, 12, 96), children: [
              Row(children: [
                Text(t('Année'), style: Theme.of(context).textTheme.titleSmall),
                const SizedBox(width: 12),
                DropdownButton<int>(
                  value: _annee,
                  items: [for (final a in annees) DropdownMenuItem(value: a, child: Text('$a'))],
                  onChanged: (a) {
                    if (a != null) {
                      setState(() {
                        _annee = a;
                        _charger();
                      });
                    }
                  },
                ),
              ]),
              _bilan(r),
              _seuil(r),
              _periodes(r),
              _graphique(r),
              _plateformes(r),
              _couts(r),
              _energie(r),
              Padding(
                padding: const EdgeInsets.fromLTRB(4, 16, 4, 4),
                child: Text(t('Revenus saisis ou importés'), style: Theme.of(context).textTheme.titleMedium),
              ),
              if (liste.isEmpty)
                Card(
                  child: Padding(
                    padding: const EdgeInsets.all(16),
                    child: Text(t('Ajoutez vos revenus par jour ou par semaine, ou importez le relevé CSV de votre '
                        'plateforme (Uber, Bolt…) : le bénéfice est calculé avec les coûts du véhicule.')),
                  ),
                ),
              for (final l in liste)
                Card(
                  child: ListTile(
                    leading: CircleAvatar(child: Text((l['plateforme_libelle'] ?? '?').toString().substring(0, 1))),
                    title: Text('${l['plateforme_libelle']} · ${dateFr(l['date_debut'])}'
                        '${l['date_fin'] != null ? ' → ${dateFr(l['date_fin'])}' : ''}'),
                    subtitle: Text([
                      if (l['courses'] != null) t('{n} course(s)', {'n': '${l['courses']}'}),
                      '${t('Brut')} ${euros(l['brut'])}',
                      '${t('Commission')} ${euros(l['commission'])}',
                      if (l['source'] == 'import') t('importé'),
                    ].join(' · ')),
                    trailing: Text(euros(l['net_effectif']), style: const TextStyle(fontWeight: FontWeight.bold)),
                    onTap: () => _ouvrir(l),
                  ),
                ),
            ]);
          },
        ),
      ),
    );
  }

  Widget _tuile(String libelle, String valeur, {Color? couleur}) => SizedBox(
        width: 160,
        child: Padding(
          padding: const EdgeInsets.all(6),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(libelle, style: Theme.of(context).textTheme.bodySmall),
            Text(valeur,
                style: Theme.of(context).textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold, color: couleur)),
          ]),
        ),
      );

  Widget _bilan(Map<String, dynamic> r) {
    final rev = (r['revenus'] as Map).cast<String, dynamic>();
    final benefice = enDouble(r['benefice']) ?? 0;
    final parKm = r['par_km'] as Map;
    final parH = r['par_heure'] as Map;
    String km1(dynamic v) => v == null ? '—' : '${nombre(enDouble(v)! / _u.depuisKm(1), decimales: 2)} €/${_u.symboleDistance}';
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(t('Rentabilité {annee}', {'annee': '$_annee'}), style: Theme.of(context).textTheme.titleMedium),
          Wrap(children: [
            _tuile(t('Bénéfice'), euros(benefice), couleur: benefice >= 0 ? Colors.green.shade700 : Colors.red.shade700),
            _tuile(t('Revenus nets'), euros(rev['net'])),
            _tuile(t('Coûts du véhicule'), euros((r['couts'] as Map)['total'])),
            if (r['marge'] != null) _tuile(t('Marge'), '${nombre(r['marge'], decimales: 1)} %'),
            _tuile(t('Courses'), '${rev['courses']}'),
            _tuile(t('Heures en ligne'), nombre(rev['heures'], decimales: 1)),
            if (parH['net'] != null) _tuile(t('Revenu net par heure'), euros(parH['net'])),
            if (parH['benefice'] != null) _tuile(t('Bénéfice par heure'), euros(parH['benefice'])),
            _tuile(t('Revenu net par {unite}', {'unite': _u.symboleDistance}), km1(parKm['net'])),
            _tuile(t('Coût par {unite}', {'unite': _u.symboleDistance}), km1(parKm['cout'])),
            if ((r['par_course'] as Map)['net'] != null) _tuile(t('Revenu net par course'), euros((r['par_course'] as Map)['net'])),
            if (rev['taux_commission'] != null) _tuile(t('Commission moyenne'), '${nombre(rev['taux_commission'], decimales: 1)} %'),
            if (r['part_km_en_course'] != null)
              _tuile(t('Kilomètres en course'), '${nombre(r['part_km_en_course'], decimales: 1)} %'),
          ]),
        ]),
      ),
    );
  }

  Widget _graphique(Map<String, dynamic> r) {
    final mois = [for (final m in (r['par_mois'] as List)) Map<String, dynamic>.from(m as Map)];
    if (mois.isEmpty) return const SizedBox.shrink();
    final net = [for (final m in mois) enDouble(m['net']) ?? 0];
    final couts = [for (final m in mois) enDouble(m['couts']) ?? 0];
    final g = Graduation([...net, ...couts].fold<double>(0, math.max));
    String nomMois(String cle) {
      final d = DateTime.tryParse('$cle-01');
      return d == null ? cle : DateFormat.MMM(localeIntl).format(d);
    }

    return Card(
      child: Padding(
        padding: const EdgeInsets.fromLTRB(12, 16, 16, 12),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(t('Revenus nets et coûts par mois'), style: Theme.of(context).textTheme.titleMedium),
          const SizedBox(height: 4),
          Wrap(spacing: 12, children: [
            Row(mainAxisSize: MainAxisSize.min, children: [
              Container(width: 10, height: 10, color: Colors.green),
              const SizedBox(width: 4),
              Text(t('Revenus nets'), style: const TextStyle(fontSize: 12)),
            ]),
            Row(mainAxisSize: MainAxisSize.min, children: [
              Container(width: 10, height: 10, color: Colors.red),
              const SizedBox(width: 4),
              Text(t('Coûts du véhicule'), style: const TextStyle(fontSize: 12)),
            ]),
          ]),
          const SizedBox(height: 12),
          SizedBox(
            height: 200,
            child: BarChart(BarChartData(
              maxY: g.max,
              gridData: g.grille,
              borderData: FlBorderData(show: false),
              titlesData: FlTitlesData(
                topTitles: const AxisTitles(sideTitles: SideTitles(showTitles: false)),
                rightTitles: const AxisTitles(sideTitles: SideTitles(showTitles: false)),
                leftTitles: AxisTitles(sideTitles: g.titres()),
                bottomTitles: AxisTitles(
                  sideTitles: SideTitles(
                    showTitles: true,
                    reservedSize: 22,
                    getTitlesWidget: (x, _) => Padding(
                      padding: const EdgeInsets.only(top: 4),
                      child: Text(nomMois(mois[x.toInt()]['mois'] as String), style: const TextStyle(fontSize: 8)),
                    ),
                  ),
                ),
              ),
              barTouchData: BarTouchData(
                touchTooltipData: BarTouchTooltipData(
                  getTooltipItem: (groupe, _, barre, rodIndex) => BarTooltipItem(
                    '${nomMois(mois[groupe.x]['mois'] as String)}\n'
                    '${rodIndex == 0 ? t('Revenus nets') : t('Coûts du véhicule')} : ${euros(barre.toY)}',
                    const TextStyle(color: Colors.white, fontSize: 11),
                  ),
                ),
              ),
              barGroups: [
                for (var i = 0; i < mois.length; i++)
                  BarChartGroupData(x: i, barsSpace: 2, barRods: [
                    BarChartRodData(toY: net[i], color: Colors.green, width: 7, borderRadius: BorderRadius.circular(2)),
                    BarChartRodData(toY: couts[i], color: Colors.red, width: 7, borderRadius: BorderRadius.circular(2)),
                  ]),
              ],
            )),
          ),
        ]),
      ),
    );
  }

  Widget _plateformes(Map<String, dynamic> r) {
    final liste = [for (final p in (r['par_plateforme'] as List? ?? [])) Map<String, dynamic>.from(p as Map)];
    if (liste.isEmpty) return const SizedBox.shrink();
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(t('Par plateforme'), style: Theme.of(context).textTheme.titleMedium),
          for (final p in liste)
            ListTile(
              dense: true,
              contentPadding: EdgeInsets.zero,
              title: Text('${p['libelle']}'),
              subtitle: Text([
                t('{n} course(s)', {'n': '${p['courses']}'}),
                '${t('Commission')} ${euros(p['commission'])}',
                if (p['par_heure'] != null) '${euros(p['par_heure'])} / h',
              ].join(' · ')),
              trailing: Text(euros(p['net']), style: const TextStyle(fontWeight: FontWeight.bold)),
            ),
        ]),
      ),
    );
  }

  Widget _couts(Map<String, dynamic> r) {
    final c = (r['couts'] as Map).cast<String, dynamic>();
    final d = (c['detail'] as Map).cast<String, dynamic>();
    final libelles = {
      'energie': t('Carburant'),
      'electricite': t('Recharges'),
      'entretiens': t('Entretiens et réparations'),
      'documents': t('Assurance et documents'),
      'autres': t('Autres dépenses'),
      'financement': t('Financement'),
    };
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(t('Coûts du véhicule'), style: Theme.of(context).textTheme.titleMedium),
          for (final e in libelles.entries)
            if ((enDouble(d[e.key]) ?? 0) != 0)
              Padding(
                padding: const EdgeInsets.symmetric(vertical: 2),
                child: Row(children: [Expanded(child: Text(e.value)), Text(euros(d[e.key]))]),
              ),
          if ((enDouble(c['amortissement']) ?? 0) != 0)
            Padding(
              padding: const EdgeInsets.symmetric(vertical: 2),
              child: Row(children: [Expanded(child: Text(t('Amortissement de l\'achat'))), Text(euros(c['amortissement']))]),
            ),
          const Divider(),
          Row(children: [
            Expanded(child: Text(t('Total'), style: const TextStyle(fontWeight: FontWeight.bold))),
            Text(euros(c['total']), style: const TextStyle(fontWeight: FontWeight.bold)),
          ]),
          const SizedBox(height: 6),
          Text(t('Coûts encodés dans l\'application pour ce véhicule (pleins, entretiens, assurance, financement…) ; '
              'amortissement selon la durée du profil fiscal.'),
              style: Theme.of(context).textTheme.bodySmall),
        ]),
      ),
    );
  }

  /// Net, coûts et bénéfice par jour, semaine, mois et année.
  /// Seuil de rentabilité : revenus nets à réaliser par jour travaillé, semaine, mois et année.
  Widget _seuil(Map<String, dynamic> r) {
    final s = (r['seuil'] as Map?)?.cast<String, dynamic>();
    if (s == null) return const SizedBox.shrink();
    final h = (s['hypotheses'] as Map).cast<String, dynamic>();
    final p = (s['periodes'] as Map).cast<String, dynamic>();
    final libelles = {'jour': t('Par jour travaillé'), 'semaine': t('Par semaine'), 'mois': t('Par mois'), 'annee': t('Par an')};
    String n(dynamic v) => nombre(v, decimales: 1);
    return Card(
      margin: const EdgeInsets.symmetric(vertical: 8),
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Row(children: [
            const Icon(Icons.flag),
            const SizedBox(width: 8),
            Expanded(child: Text(t('Seuil de rentabilité'), style: Theme.of(context).textTheme.titleMedium)),
            TextButton.icon(onPressed: () => _modifierHypotheses(h), icon: const Icon(Icons.tune), label: Text(t('Hypothèses'))),
          ]),
          Text(
            t('Revenus nets à réaliser pour couvrir tous les coûts : {fixes} de coûts fixes par an + {km} par km · {j} jours par semaine, {s} semaines par an, {kmj} par jour', {
              'fixes': euros(h['couts_fixes_an']),
              'km': euros(h['cout_km']),
              'j': n(h['jours_semaine']),
              's': n(h['semaines_an']),
              'kmj': km(h['km_jour'], _u),
            }),
            style: Theme.of(context).textTheme.bodySmall,
          ),
          const SizedBox(height: 8),
          for (final cle in const ['jour', 'semaine', 'mois', 'annee'])
            Builder(builder: (context) {
              final l = (p[cle] as Map).cast<String, dynamic>();
              final details = [
                if (l['brut'] != null) t('brut {montant}', {'montant': euros(l['brut'])}),
                if (l['courses'] != null) t('{n} courses', {'n': n(l['courses'])}),
                if (l['heures'] != null) t('{n} h en ligne', {'n': n(l['heures'])}),
                km(l['km'], _u),
              ];
              final couvert = l['couvert'];
              return ListTile(
                dense: true,
                contentPadding: EdgeInsets.zero,
                leading: Icon(
                  couvert == null ? Icons.remove : (couvert == true ? Icons.check_circle : Icons.warning),
                  color: couvert == null ? Colors.grey : (couvert == true ? Colors.green.shade700 : Colors.orange.shade800),
                ),
                title: Text(libelles[cle]!),
                subtitle: Text([
                  details.join(' · '),
                  if (l['reel'] != null)
                    t('réel moyen {reel} ({ecart})', {
                      'reel': euros(l['reel']),
                      'ecart': '${(enDouble(l['ecart']) ?? 0) >= 0 ? '+' : ''}${euros(l['ecart'])}',
                    }),
                ].join('\n')),
                trailing: Text(euros(l['net']), style: const TextStyle(fontWeight: FontWeight.bold)),
              );
            }),
        ]),
      ),
    );
  }

  Future<void> _modifierHypotheses(Map<String, dynamic> h) async {
    final c = {
      'jours_semaine': TextEditingController(text: _hyp['jours_semaine'] ?? '${h['jours_semaine']}'),
      'semaines_an': TextEditingController(text: _hyp['semaines_an'] ?? '${h['semaines_an']}'),
      'km_jour': TextEditingController(text: _hyp['km_jour'] ?? '${h['km_jour']}'),
    };
    final libelles = {
      'jours_semaine': t('Jours travaillés par semaine'),
      'semaines_an': t('Semaines travaillées par an'),
      'km_jour': t('Kilomètres par jour travaillé'),
    };
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(t('Hypothèses du seuil')),
        content: Column(mainAxisSize: MainAxisSize.min, children: [
          for (final e in c.entries)
            TextField(
              controller: e.value,
              keyboardType: const TextInputType.numberWithOptions(decimal: true),
              decoration: InputDecoration(labelText: libelles[e.key]),
            ),
        ]),
        actions: [
          TextButton(
              onPressed: () {
                _hyp.clear();
                Navigator.pop(ctx, true);
              },
              child: Text(t('Valeurs observées'))),
          FilledButton(
              onPressed: () {
                for (final e in c.entries) {
                  final v = e.value.text.trim().replaceAll(',', '.');
                  if (v.isNotEmpty) _hyp[e.key] = v;
                }
                Navigator.pop(ctx, true);
              },
              child: Text(t('Recalculer'))),
        ],
      ),
    );
    for (final x in c.values) {
      x.dispose();
    }
    if (ok == true && mounted) setState(_charger);
  }

  Widget _periodes(Map<String, dynamic> r) {
    final p = (r['periodes'] as Map?)?.cast<String, dynamic>();
    if (p == null) return const SizedBox.shrink();
    final bloc = (p[_periode] as Map).cast<String, dynamic>();
    final style = Theme.of(context).textTheme;
    Color signe(dynamic v) => (enDouble(v) ?? 0) >= 0 ? Colors.green.shade700 : Colors.red.shade700;

    Widget ligne(String titre, Map l, {String? sousTitre}) => ListTile(
          dense: true,
          contentPadding: EdgeInsets.zero,
          title: Text(titre),
          subtitle: Text([
            if (sousTitre != null) sousTitre,
            '${t('Coûts')} ${euros(l['couts'])}',
            '${t('Bénéfice')} ${euros(l['benefice'])}',
          ].join(' · ')),
          trailing: Text(euros(l['net']), style: const TextStyle(fontWeight: FontWeight.bold)),
        );

    final tuiles = <Widget>[];
    final lignes = <Widget>[];
    switch (_periode) {
      case 'jour':
        tuiles.addAll([
          _tuile(t('Jours travaillés'), '${bloc['jours_travailles']}'),
          if (bloc['net_moyen'] != null) _tuile(t('Net par jour travaillé'), euros(bloc['net_moyen'])),
          if (bloc['benefice_moyen'] != null)
            _tuile(t('Bénéfice par jour travaillé'), euros(bloc['benefice_moyen']), couleur: signe(bloc['benefice_moyen'])),
          if (bloc['meilleur'] != null)
            _tuile(t('Meilleur jour'), '${euros((bloc['meilleur'] as Map)['net'])} · ${dateFr((bloc['meilleur'] as Map)['date'])}'),
        ]);
        final jours = [for (final j in (bloc['liste'] as List)) Map<String, dynamic>.from(j as Map)];
        for (final j in jours.take(31)) {
          lignes.add(ligne(dateFr(j['date']), j));
        }
        if (jours.length > 31) {
          lignes.add(Text(t('… et {n} autre(s) jour(s)', {'n': '${jours.length - 31}'}), style: style.bodySmall));
        }
      case 'semaine':
        tuiles.addAll([
          _tuile(t('Semaines travaillées'), '${bloc['semaines_travaillees']}'),
          if (bloc['net_moyen'] != null) _tuile(t('Net par semaine travaillée'), euros(bloc['net_moyen'])),
          if (bloc['benefice_moyen'] != null)
            _tuile(t('Bénéfice par semaine travaillée'), euros(bloc['benefice_moyen']), couleur: signe(bloc['benefice_moyen'])),
          if (bloc['meilleure'] != null)
            _tuile(t('Meilleure semaine'), '${euros((bloc['meilleure'] as Map)['net'])} · ${(bloc['meilleure'] as Map)['semaine']}'),
        ]);
        final semaines = [for (final x in (bloc['liste'] as List)) Map<String, dynamic>.from(x as Map)];
        for (final x in semaines.reversed) {
          final numero = x['semaine'].toString().split('-W').last;
          lignes.add(ligne(t('Semaine {n} (du {date})', {'n': numero, 'date': dateFr(x['debut'])}), x,
              sousTitre: t('{n} jour(s)', {'n': '${x['jours']}'})));
        }
      case 'mois':
        tuiles.addAll([
          _tuile(t('Mois travaillés'), '${bloc['mois_travailles']}'),
          if (bloc['net_moyen'] != null) _tuile(t('Net par mois travaillé'), euros(bloc['net_moyen'])),
          if (bloc['benefice_moyen'] != null)
            _tuile(t('Bénéfice par mois travaillé'), euros(bloc['benefice_moyen']), couleur: signe(bloc['benefice_moyen'])),
        ]);
        for (final x in [for (final m in (bloc['liste'] as List)) Map<String, dynamic>.from(m as Map)].reversed) {
          final d = DateTime.tryParse('${x['mois']}-01');
          lignes.add(ligne(d == null ? '${x['mois']}' : DateFormat.yMMMM(localeIntl).format(d), x,
              sousTitre: t('{n} jour(s)', {'n': '${x['jours']}'})));
        }
      default:
        tuiles.addAll([
          _tuile(t('Revenus nets'), euros(bloc['net'])),
          _tuile(t('Coûts du véhicule'), euros(bloc['couts'])),
          _tuile(t('Bénéfice'), euros(bloc['benefice']), couleur: signe(bloc['benefice'])),
          _tuile(t('Jours travaillés'), '${bloc['jours_travailles']}'),
        ]);
    }

    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(t('Net par période'), style: style.titleMedium),
          const SizedBox(height: 8),
          SingleChildScrollView(
            scrollDirection: Axis.horizontal,
            child: SegmentedButton<String>(
              segments: [
                ButtonSegment(value: 'jour', label: Text(t('Jour'))),
                ButtonSegment(value: 'semaine', label: Text(t('Semaine'))),
                ButtonSegment(value: 'mois', label: Text(t('Mois'))),
                ButtonSegment(value: 'annee', label: Text(t('Année'))),
              ],
              selected: {_periode},
              onSelectionChanged: (s) => setState(() => _periode = s.first),
            ),
          ),
          Wrap(children: tuiles),
          if (lignes.isNotEmpty) ...[
            const Divider(),
            SizedBox(height: math.min(360, lignes.length * 64.0), child: ListView(children: lignes)),
          ],
          const SizedBox(height: 6),
          Text(t('Un revenu sur plusieurs jours est réparti sur ces jours ; les coûts du mois sont répartis sur ses '
              'jours et l\'amortissement sur l\'année (jusqu\'à aujourd\'hui pour l\'année en cours).'),
              style: style.bodySmall),
        ]),
      ),
    );
  }

  /// Carburant, électricité et AdBlue : montants et déduction (TVA, impôt) selon le pays.
  Widget _energie(Map<String, dynamic> r) {
    final e = (r['energie'] as Map?)?.cast<String, dynamic>();
    if (e == null) return const SizedBox.shrink();
    final style = Theme.of(context).textTheme;
    final lignes = [for (final l in (e['lignes'] as List)) Map<String, dynamic>.from(l as Map)];
    String taux(dynamic v) => v == null ? t('part professionnelle') : '${nombre(v, decimales: 0)} %';
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(t('Carburant, électricité, AdBlue : déduction ({pays})', {'pays': '${e['pays'] ?? '—'}'}),
              style: style.titleMedium),
          if (e['statut'] == 'particulier')
            Padding(
              padding: const EdgeInsets.only(top: 4),
              child: Text(t('Profil fiscal « particulier » : rien n\'est déductible. Choisissez « indépendant » ou '
                  '« société » dans le profil fiscal du véhicule.'), style: style.bodySmall?.copyWith(color: Colors.red.shade700)),
            ),
          for (final l in lignes) ...[
            const Divider(),
            Row(children: [
              Expanded(child: Text('${l['libelle']}', style: const TextStyle(fontWeight: FontWeight.bold))),
              Text(euros(l['montant']), style: const TextStyle(fontWeight: FontWeight.bold)),
            ]),
            Text('${t('Règle')} : ${t('TVA')} ${taux(l['taux_tva_regle'])} · ${t('impôt')} ${taux(l['taux_impot_regle'])}',
                style: style.bodySmall),
            if ((enDouble(l['montant']) ?? 0) != 0)
              Text('${t('TVA déductible')} ${euros(l['tva_deductible'])} · ${t('Déductible à l\'impôt')} ${euros(l['deductible_impot'])}',
                  style: style.bodySmall),
            for (final n in (l['notes'] as List? ?? []))
              Padding(
                padding: const EdgeInsets.only(top: 2),
                child: Text('• $n', style: style.bodySmall?.copyWith(color: Colors.grey.shade700)),
              ),
          ],
          const Divider(),
          Row(children: [
            Expanded(child: Text(t('Total'), style: const TextStyle(fontWeight: FontWeight.bold))),
            Text(euros((e['totaux'] as Map)['montant']), style: const TextStyle(fontWeight: FontWeight.bold)),
          ]),
          Text('${t('TVA déductible')} ${euros((e['totaux'] as Map)['tva_deductible'])} · '
              '${t('Déductible à l\'impôt')} ${euros((e['totaux'] as Map)['deductible_impot'])}', style: style.bodySmall),
          const SizedBox(height: 6),
          Text(t('AdBlue : encodez-le comme dépense « AdBlue ». Règles indicatives, à valider par votre comptable.'),
              style: style.bodySmall),
        ]),
      ),
    );
  }
}

/// Revenus d'une période (jour, semaine…) sur une plateforme.
class RevenuVtcEcran extends StatefulWidget {
  const RevenuVtcEcran({super.key, required this.vehicule, this.revenu});

  final Map<String, dynamic> vehicule;
  final Map<String, dynamic>? revenu;

  @override
  State<RevenuVtcEcran> createState() => _RevenuVtcEcranState();
}

class _RevenuVtcEcranState extends State<RevenuVtcEcran> {
  static const _montants = ['brut', 'commission', 'pourboires', 'bonus', 'net'];
  final Map<String, TextEditingController> _c = {
    for (final n in ['courses', 'brut', 'commission', 'pourboires', 'bonus', 'net', 'heures_en_ligne', 'km_en_course', 'remarques'])
      n: TextEditingController()
  };
  String _plateforme = 'uber';
  String _debut = dateIso(DateTime.now());
  String? _fin;
  bool _envoi = false;
  Map<String, String> _erreurs = {};

  String? get _id => widget.revenu?['id']?.toString();
  Unites get _u => Unites.de(widget.vehicule);

  @override
  void initState() {
    super.initState();
    final r = widget.revenu;
    if (r != null) {
      _plateforme = (r['plateforme'] ?? 'uber').toString();
      _debut = (r['date_debut'] ?? _debut).toString();
      _fin = r['date_fin']?.toString();
      for (final n in _montants) {
        _c[n]!.text = texteMontant(r[n]);
      }
      _c['courses']!.text = r['courses']?.toString() ?? '';
      _c['heures_en_ligne']!.text = r['heures_en_ligne']?.toString() ?? '';
      final km = enDouble(r['km_en_course']);
      _c['km_en_course']!.text = km == null ? '' : _u.depuisKm(km).round().toString();
      _c['remarques']!.text = (r['remarques'] ?? '').toString();
    }
  }

  @override
  void dispose() {
    for (final c in _c.values) {
      c.dispose();
    }
    super.dispose();
  }

  String? _n(String nom) => _c[nom]!.text.trim().isEmpty ? null : _c[nom]!.text.trim().replaceAll(',', '.');

  double get _netCalcule =>
      (double.tryParse(_n('brut') ?? '') ?? 0) -
      (double.tryParse(_n('commission') ?? '') ?? 0) +
      (double.tryParse(_n('pourboires') ?? '') ?? 0) +
      (double.tryParse(_n('bonus') ?? '') ?? 0);

  Future<void> _enregistrer() async {
    setState(() {
      _envoi = true;
      _erreurs = {};
    });
    final km = double.tryParse(_n('km_en_course') ?? '');
    final donnees = {
      'vehicule': widget.vehicule['id'],
      'plateforme': _plateforme,
      'date_debut': _debut,
      'date_fin': _fin,
      'courses': int.tryParse(_n('courses') ?? ''),
      'brut': _n('brut') ?? '0',
      'commission': _n('commission') ?? '0',
      'pourboires': _n('pourboires') ?? '0',
      'bonus': _n('bonus') ?? '0',
      'net': _n('net'),
      'heures_en_ligne': _n('heures_en_ligne'),
      'km_en_course': km == null ? null : _u.versKm(km).round(),
      'remarques': _c['remarques']!.text.trim(),
    };
    try {
      final api = context.read<ApiClient>();
      if (_id == null) {
        await api.post('revenus-vtc/', donnees);
      } else {
        await api.put('revenus-vtc/$_id/', donnees);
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
        content: Text(t('Supprimer ces revenus ?')),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: Text(t('Annuler'))),
          FilledButton(onPressed: () => Navigator.pop(ctx, true), child: Text(t('Supprimer'))),
        ],
      ),
    );
    if (ok != true || !mounted) return;
    try {
      await context.read<ApiClient>().delete('revenus-vtc/$_id/');
      if (mounted) Navigator.pop(context, true);
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  Widget _date(String libelle, String? valeur, ValueChanged<String?> choisir, {bool effacable = false}) => Padding(
        padding: const EdgeInsets.only(bottom: 12),
        child: InkWell(
          onTap: () async {
            final d = await showDatePicker(
                context: context,
                initialDate: DateTime.tryParse(valeur ?? '') ?? DateTime.now(),
                firstDate: DateTime(2000),
                lastDate: DateTime(2100));
            if (d != null) choisir(dateIso(d));
          },
          child: InputDecorator(
            decoration: InputDecoration(
              labelText: libelle,
              border: const OutlineInputBorder(),
              suffixIcon: effacable && valeur != null
                  ? IconButton(icon: const Icon(Icons.clear), onPressed: () => choisir(null))
                  : const Icon(Icons.calendar_today),
            ),
            child: Text(valeur == null ? '—' : dateFr(valeur)),
          ),
        ),
      );

  Widget _champ(String nom, String libelle, {String? suffixe, String? aide, bool decimal = true, int lignes = 1}) => Padding(
        padding: const EdgeInsets.only(bottom: 12),
        child: TextField(
          controller: _c[nom],
          keyboardType: lignes > 1 ? TextInputType.multiline : TextInputType.numberWithOptions(decimal: decimal),
          inputFormatters: _montants.contains(nom) ? formateursMontant(nom, '€') : null,
          minLines: lignes > 1 ? 2 : 1,
          maxLines: lignes,
          onChanged: (_) => setState(() {}),
          decoration: InputDecoration(
            labelText: libelle,
            suffixText: suffixe,
            helperText: aide,
            helperMaxLines: 2,
            errorText: _erreurs[nom],
            border: const OutlineInputBorder(),
          ),
        ),
      );

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(_id == null ? t('Ajouter des revenus') : t('Revenus VTC')),
        actions: [
          if (_id != null) IconButton(onPressed: _supprimer, icon: const Icon(Icons.delete_outline), tooltip: t('Supprimer')),
        ],
      ),
      body: ListView(padding: const EdgeInsets.all(16), children: [
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: DropdownButtonFormField<String>(
            initialValue: plateformesVtc.containsKey(_plateforme) ? _plateforme : 'autre',
            decoration: InputDecoration(labelText: t('Plateforme'), border: const OutlineInputBorder()),
            items: [for (final e in plateformesVtc.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
            onChanged: (x) => setState(() => _plateforme = x ?? 'autre'),
          ),
        ),
        Row(children: [
          Expanded(child: _date(t('Du'), _debut, (d) => setState(() => _debut = d ?? _debut))),
          const SizedBox(width: 8),
          Expanded(child: _date(t('Au (facultatif)'), _fin, (d) => setState(() => _fin = d), effacable: true)),
        ]),
        Row(children: [
          Expanded(child: _champ('courses', t('Courses'), decimal: false)),
          const SizedBox(width: 8),
          Expanded(child: _champ('heures_en_ligne', t('Heures en ligne'), suffixe: 'h')),
        ]),
        _champ('brut', t('Montant des courses (brut)'), suffixe: '€', aide: t('Prix payé par les clients, avant la commission.')),
        _champ('commission', t('Commission de la plateforme'), suffixe: '€'),
        Row(children: [
          Expanded(child: _champ('pourboires', t('Pourboires'), suffixe: '€')),
          const SizedBox(width: 8),
          Expanded(child: _champ('bonus', t('Primes et promotions'), suffixe: '€')),
        ]),
        _champ('net', t('Montant net versé'), suffixe: '€',
            aide: t('Vide : {montant} (brut − commission + pourboires + primes).', {'montant': euros(_netCalcule)})),
        _champ('km_en_course', t('Kilomètres en course'), suffixe: _u.symboleDistance, decimal: false),
        _champ('remarques', t('Remarques'), lignes: 3),
        const SizedBox(height: 8),
        FilledButton.icon(onPressed: _envoi ? null : _enregistrer, icon: const Icon(Icons.save), label: Text(t('Enregistrer'))),
      ]),
    );
  }
}

/// Import d'un relevé CSV de plateforme : colonnes détectées (modifiables), aperçu par jour, puis enregistrement.
class ImportVtcEcran extends StatefulWidget {
  const ImportVtcEcran({super.key, required this.vehicule});

  final Map<String, dynamic> vehicule;

  @override
  State<ImportVtcEcran> createState() => _ImportVtcEcranState();
}

class _ImportVtcEcranState extends State<ImportVtcEcran> {
  String _plateforme = 'uber';
  String? _fichier;
  String? _nomFichier;
  Map<String, dynamic>? _apercu;
  Map<String, String> _colonnes = {};
  bool _envoi = false;

  Future<void> _choisir() async {
    final r = await FilePicker.platform.pickFiles(type: FileType.custom, allowedExtensions: ['csv', 'txt']);
    final f = r?.files.single;
    if (f?.path == null) return;
    setState(() {
      _fichier = f!.path;
      _nomFichier = f.name;
      _colonnes = {};
      _apercu = null;
    });
    await _envoyer();
  }

  Future<void> _envoyer({bool confirmer = false}) async {
    if (_fichier == null) return;
    setState(() => _envoi = true);
    try {
      final r = Map<String, dynamic>.from(await context.read<ApiClient>().envoyerAvecFichiers(
          'POST',
          'revenus-vtc/import/',
          {
            'vehicule': widget.vehicule['id'],
            'plateforme': _plateforme,
            if (_colonnes.isNotEmpty) 'colonnes': jsonEncode(_colonnes),
            'confirmer': confirmer ? '1' : '0',
          },
          [FichierEnvoi('fichier', _fichier!)]) as Map);
      if (!mounted) return;
      if (confirmer) {
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(
            content: Text(t('{c} jour(s) importé(s), {r} remplacé(s).', {'c': '${r['crees']}', 'r': '${r['remplaces']}'}))));
        Navigator.pop(context, true);
        return;
      }
      setState(() {
        _apercu = r;
        _colonnes = (r['colonnes'] as Map? ?? {}).map((k, v) => MapEntry('$k', '$v'));
      });
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    } finally {
      if (mounted) setState(() => _envoi = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final a = _apercu;
    final entetes = [for (final e in (a?['entetes'] as List? ?? [])) '$e'];
    final jours = [for (final j in (a?['jours'] as List? ?? [])) Map<String, dynamic>.from(j as Map)];
    final totaux = (a?['totaux'] as Map?)?.cast<String, dynamic>();
    return Scaffold(
      appBar: AppBar(title: Text(t('Importer un relevé'))),
      body: ListView(padding: const EdgeInsets.all(16), children: [
        Text(t('Exportez le relevé de vos courses ou de vos revenus au format CSV depuis le site ou l\'application de la '
            'plateforme, puis choisissez le fichier. Les lignes sont regroupées par jour ; un jour déjà importé est remplacé.')),
        const SizedBox(height: 12),
        DropdownButtonFormField<String>(
          initialValue: _plateforme,
          decoration: InputDecoration(labelText: t('Plateforme'), border: const OutlineInputBorder()),
          items: [for (final e in plateformesVtc.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
          onChanged: (x) {
            setState(() => _plateforme = x ?? 'autre');
            if (_fichier != null) _envoyer();
          },
        ),
        const SizedBox(height: 12),
        OutlinedButton.icon(
          onPressed: _envoi ? null : _choisir,
          icon: const Icon(Icons.attach_file),
          label: Text(_nomFichier ?? t('Choisir le fichier CSV')),
        ),
        if (_envoi) const Padding(padding: EdgeInsets.all(16), child: Center(child: CircularProgressIndicator())),
        if (a != null) ...[
          const SizedBox(height: 16),
          Text(t('Colonnes du fichier'), style: Theme.of(context).textTheme.titleMedium),
          Text(t('Vérifiez l\'association proposée et corrigez-la si besoin.'), style: Theme.of(context).textTheme.bodySmall),
          const SizedBox(height: 8),
          for (final e in champsImportVtc.entries)
            Padding(
              padding: const EdgeInsets.only(bottom: 8),
              child: DropdownButtonFormField<String>(
                key: ValueKey('col-${e.key}-${_colonnes[e.key]}'),
                initialValue: entetes.contains(_colonnes[e.key]) ? _colonnes[e.key] : '',
                isExpanded: true,
                decoration: InputDecoration(labelText: e.value, border: const OutlineInputBorder(), isDense: true),
                items: [
                  DropdownMenuItem(value: '', child: Text(t('— Aucune —'))),
                  for (final h in entetes) DropdownMenuItem(value: h, child: Text(h, overflow: TextOverflow.ellipsis)),
                ],
                onChanged: (x) {
                  setState(() {
                    if (x == null || x.isEmpty) {
                      _colonnes.remove(e.key);
                    } else {
                      _colonnes[e.key] = x;
                    }
                  });
                  _envoyer();
                },
              ),
            ),
          if (a['erreur'] != null)
            Padding(
              padding: const EdgeInsets.symmetric(vertical: 8),
              child: Text('${a['erreur']}', style: const TextStyle(color: Colors.red)),
            ),
          if (totaux != null && jours.isNotEmpty)
            Card(
              child: Padding(
                padding: const EdgeInsets.all(12),
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text(t('{n} jour(s) · {l} ligne(s) lue(s), {i} ignorée(s)',
                      {'n': '${jours.length}', 'l': '${a['lignes_lues']}', 'i': '${a['lignes_ignorees']}'})),
                  const SizedBox(height: 6),
                  Text('${t('Brut')} ${euros(totaux['brut'])} · ${t('Commission')} ${euros(totaux['commission'])} · '
                      '${t('Pourboires')} ${euros(totaux['pourboires'])}'),
                  Text('${t('Net')} ${euros(totaux['net'])} · ${t('{n} course(s)', {'n': '${totaux['courses']}'})}',
                      style: const TextStyle(fontWeight: FontWeight.bold)),
                ]),
              ),
            ),
          for (final j in jours.take(60))
            ListTile(
              dense: true,
              title: Text(dateFr(j['date'])),
              subtitle: Text('${t('Brut')} ${euros(j['brut'])} · ${t('Commission')} ${euros(j['commission'])}'
                  '${j['courses'] != null ? ' · ${t('{n} course(s)', {'n': '${j['courses']}'})}' : ''}'),
              trailing: Text(euros(j['net'])),
            ),
          if (jours.length > 60) Text(t('… et {n} autre(s) jour(s)', {'n': '${jours.length - 60}'})),
          const SizedBox(height: 16),
          FilledButton.icon(
            onPressed: _envoi || jours.isEmpty ? null : () => _envoyer(confirmer: true),
            icon: const Icon(Icons.download_done),
            label: Text(t('Importer {n} jour(s)', {'n': '${jours.length}'})),
          ),
        ],
      ]),
    );
  }
}
