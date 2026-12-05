import 'dart:math' as math;

import 'package:fl_chart/fl_chart.dart';
import 'package:intl/intl.dart';
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../api/api_client.dart';
import '../l10n/langue.dart';
import '../l10n/unites.dart';
import '../widgets/axes.dart';
import '../widgets/format.dart';

/// Statistiques des locations entre particuliers : revenus par mois, occupation, cautions, dommages et
/// réparations, par année et par véhicule. Pour un véhicule, ou tous les véhicules du compte.
class LocationsStatsEcran extends StatefulWidget {
  const LocationsStatsEcran({super.key, this.vehicule});

  final Map<String, dynamic>? vehicule;

  @override
  State<LocationsStatsEcran> createState() => _LocationsStatsEcranState();
}

class _LocationsStatsEcranState extends State<LocationsStatsEcran> {
  late Future<Map<String, dynamic>> _donnees;
  int _annee = DateTime.now().year;
  bool _tous = false;

  @override
  void initState() {
    super.initState();
    _tous = widget.vehicule == null;
    _charger();
  }

  void _charger() {
    _donnees = context.read<ApiClient>().get('locations/statistiques/', params: {
      'annee': '$_annee',
      if (!_tous && widget.vehicule != null) 'vehicule': '${widget.vehicule!['id']}',
    }).then((r) => Map<String, dynamic>.from(r as Map));
  }

  void _changer(VoidCallback f) => setState(() {
        f();
        _charger();
      });

  @override
  Widget build(BuildContext context) {
    final v = widget.vehicule;
    return Scaffold(
      appBar: AppBar(title: Text(t('Statistiques des locations'))),
      body: RefreshIndicator(
        onRefresh: () async {
          setState(_charger);
          await _donnees;
        },
        child: FutureBuilder<Map<String, dynamic>>(
          future: _donnees,
          builder: (context, snap) {
            if (snap.connectionState != ConnectionState.done) return const Center(child: CircularProgressIndicator());
            if (snap.hasError) {
              return ListView(children: [Padding(padding: const EdgeInsets.all(24), child: Text('${snap.error}'))]);
            }
            final s = snap.data!;
            final annees = [for (final a in (s['annees_disponibles'] as List? ?? [_annee])) (a as num).toInt()];
            if (!annees.contains(_annee)) annees.insert(0, _annee);
            return ListView(padding: const EdgeInsets.fromLTRB(12, 12, 12, 32), children: [
              Wrap(spacing: 8, runSpacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: [
                DropdownButton<int>(
                  value: _annee,
                  items: [for (final a in annees) DropdownMenuItem(value: a, child: Text('$a'))],
                  onChanged: (a) {
                    if (a != null) _changer(() => _annee = a);
                  },
                ),
                if (v != null)
                  SegmentedButton<bool>(
                    segments: [
                      ButtonSegment(value: false, label: Text('${v['marque'] ?? ''} ${v['modele'] ?? ''}'.trim())),
                      ButtonSegment(value: true, label: Text(t('Tous mes véhicules'))),
                    ],
                    selected: {_tous},
                    onSelectionChanged: (x) => _changer(() => _tous = x.first),
                  ),
              ]),
              const SizedBox(height: 8),
              if ((s['nombre'] ?? 0) == 0)
                Card(
                  child: Padding(
                    padding: const EdgeInsets.all(16),
                    child: Text(t('Aucune location en cours ou terminée en {annee}.', {'annee': '$_annee'})),
                  ),
                )
              else ...[
                _chiffres(s),
                _graphiqueMois(s),
                _cautions(s),
                _dommages(s),
              ],
              _parAnnee(s),
              if (_tous || v == null) _parVehicule(s),
            ]);
          },
        ),
      ),
    );
  }

  Unites get _u => _tous || widget.vehicule == null ? Unites.compte : Unites.de(widget.vehicule);

  Widget _tuile(String libelle, String valeur, IconData icone, {Color? couleur}) => SizedBox(
        width: 168,
        child: Card(
          child: Padding(
            padding: const EdgeInsets.all(12),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Icon(icone, size: 20, color: couleur ?? Theme.of(context).colorScheme.primary),
              const SizedBox(height: 4),
              Text(libelle, style: Theme.of(context).textTheme.bodySmall),
              Text(valeur, style: Theme.of(context).textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
            ]),
          ),
        ),
      );

  Widget _chiffres(Map<String, dynamic> s) {
    final parKm = enDouble(s['revenu_par_km']);
    return Wrap(children: [
      _tuile(t('Revenus des locations'), euros(s['revenus']), Icons.euro, couleur: Colors.green),
      _tuile(t('Locations'), '${s['nombre']}', Icons.key),
      _tuile(t('Jours loués'), '${s['jours']}', Icons.event),
      if (s['taux_occupation'] != null)
        _tuile(t('Taux d\'occupation'), '${nombre(s['taux_occupation'], decimales: 1)} %', Icons.pie_chart),
      _tuile(t('Kilomètres parcourus'), km(s['km'], _u), Icons.route),
      if (s['revenu_moyen'] != null) _tuile(t('Revenu moyen par location'), euros(s['revenu_moyen']), Icons.receipt_long),
      if (s['revenu_par_jour'] != null) _tuile(t('Revenu par jour loué'), euros(s['revenu_par_jour']), Icons.today),
      if (parKm != null)
        _tuile(t('Revenu par {unite}', {'unite': _u.symboleDistance}),
            '${nombre(parKm / _u.depuisKm(1), decimales: 3)} €', Icons.speed),
    ]);
  }

  Widget _graphiqueMois(Map<String, dynamic> s) {
    final mois = [for (final m in (s['par_mois'] as List)) Map<String, dynamic>.from(m as Map)];
    final valeurs = [for (final m in mois) enDouble(m['revenus']) ?? 0];
    final g = Graduation(valeurs.fold<double>(0, math.max));
    String nomMois(int m) => DateFormat.MMM(localeIntl).format(DateTime(2000, m));
    return Card(
      child: Padding(
        padding: const EdgeInsets.fromLTRB(12, 16, 16, 12),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(t('Revenus par mois – {annee}', {'annee': '$_annee'}), style: Theme.of(context).textTheme.titleMedium),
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
                      child: Text(nomMois(x.toInt() + 1), style: const TextStyle(fontSize: 8)),
                    ),
                  ),
                ),
              ),
              barTouchData: BarTouchData(
                touchTooltipData: BarTouchTooltipData(
                  getTooltipItem: (groupe, _, barre, __) {
                    final m = mois[groupe.x];
                    return BarTooltipItem(
                      '${nomMois(groupe.x + 1)}\n${euros(barre.toY)}\n'
                      '${t('{n} location(s)', {'n': '${m['nombre']}'})} · ${t('{n} jour(s)', {'n': '${m['jours']}'})}',
                      const TextStyle(color: Colors.white, fontSize: 11),
                    );
                  },
                ),
              ),
              barGroups: [
                for (var i = 0; i < valeurs.length; i++)
                  BarChartGroupData(x: i, barRods: [
                    BarChartRodData(toY: valeurs[i], color: Colors.green, width: 14, borderRadius: BorderRadius.circular(3)),
                  ]),
              ],
            )),
          ),
        ]),
      ),
    );
  }

  Widget _ligne(String l, String v, {bool gras = false, Color? couleur}) => Padding(
        padding: const EdgeInsets.symmetric(vertical: 3),
        child: Row(children: [
          Expanded(child: Text(l)),
          Text(v, style: TextStyle(fontWeight: gras ? FontWeight.bold : null, color: couleur)),
        ]),
      );

  Widget _carte(String titre, IconData icone, List<Widget> lignes) => Card(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Row(children: [
              Icon(icone, size: 20),
              const SizedBox(width: 8),
              Text(titre, style: Theme.of(context).textTheme.titleMedium),
            ]),
            const SizedBox(height: 8),
            ...lignes,
          ]),
        ),
      );

  Widget _cautions(Map<String, dynamic> s) {
    final aRendre = enDouble(s['cautions_a_rendre']) ?? 0;
    return _carte(t('Cautions'), Icons.savings, [
      _ligne(t('Cautions reçues'), euros(s['cautions_recues'])),
      _ligne(t('Retenues sur les cautions'), euros(s['retenues'])),
      _ligne(t('Cautions encore à rendre (toutes années)'),
          aRendre > 0 ? '${euros(aRendre)} (${s['nb_cautions_a_rendre']})' : euros(0),
          gras: aRendre > 0, couleur: aRendre > 0 ? Colors.deepOrange : null),
    ]);
  }

  Widget _dommages(Map<String, dynamic> s) {
    final reparations = enDouble(s['reparations']) ?? 0;
    if (reparations <= 0) {
      return _carte(t('Dommages et réparations'), Icons.car_crash, [Text(t('Aucun dommage noté cette année.'))]);
    }
    final aReclamer = enDouble(s['a_reclamer']) ?? 0;
    return _carte(t('Dommages et réparations'), Icons.car_crash, [
      _ligne(t('Dommages notés'), '${s['nb_dommages']}'),
      _ligne(t('Montant des réparations'), euros(reparations), gras: true),
      _ligne(t('À charge des locataires'), euros(s['a_charge'])),
      if (aReclamer > 0) _ligne(t('Reste à réclamer aux locataires'), euros(aReclamer), gras: true, couleur: Colors.red),
    ]);
  }

  Widget _parAnnee(Map<String, dynamic> s) {
    final lignes = [for (final a in (s['par_annee'] as List? ?? [])) Map<String, dynamic>.from(a as Map)];
    if (lignes.length < 2) return const SizedBox.shrink();
    return _carte(t('Par année'), Icons.calendar_month, [
      for (final a in lignes.reversed)
        _ligne('${a['annee']} · ${t('{n} location(s)', {'n': '${a['nombre']}'})} · ${t('{n} jour(s)', {'n': '${a['jours']}'})}',
            euros(a['revenus']), gras: a['annee'] == _annee),
    ]);
  }

  Widget _parVehicule(Map<String, dynamic> s) {
    final lignes = [for (final v in (s['par_vehicule'] as List? ?? [])) Map<String, dynamic>.from(v as Map)];
    if (lignes.length < 2) return const SizedBox.shrink();
    return _carte(t('Par véhicule – {annee}', {'annee': '$_annee'}), Icons.directions_car, [
      for (final v in lignes)
        _ligne('${v['libelle']}\n${t('{n} location(s)', {'n': '${v['nombre']}'})} · ${t('{n} jour(s)', {'n': '${v['jours']}'})}',
            euros(v['revenus'])),
    ]);
  }
}
