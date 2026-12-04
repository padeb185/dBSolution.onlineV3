import 'package:fl_chart/fl_chart.dart';
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../api/api_client.dart';
import '../l10n/langue.dart';
import '../l10n/unites.dart';
import '../modeles/ressources.dart';
import '../widgets/format.dart';
import 'formulaire_ecran.dart';

/// Cartes carburant / recharge : liste, ajout, « Utiliser la carte » (plein ou recharge pré-rempli) et rapport.
class CartesEcran extends StatefulWidget {
  const CartesEcran({super.key});

  @override
  State<CartesEcran> createState() => _CartesEcranState();
}

class _CartesEcranState extends State<CartesEcran> {
  late Future<List<Map<String, dynamic>>> _cartes;

  @override
  void initState() {
    super.initState();
    _charger();
  }

  void _charger() {
    _cartes = context
        .read<ApiClient>()
        .get('cartes/')
        .then((r) => [for (final c in r as List) Map<String, dynamic>.from(c as Map)]);
  }

  Future<void> _formulaire([Map<String, dynamic>? carte]) async {
    final ok = await Navigator.push<bool>(
        context, MaterialPageRoute(builder: (_) => FormulaireEcran(ressource: cartes, vehiculeId: '', element: carte)));
    if (ok == true && mounted) setState(_charger);
  }

  /// Utiliser la carte : véhicule (sauf carte attribuée), puis plein ou recharge avec la carte déjà choisie.
  Future<void> _utiliser(Map<String, dynamic> carte) async {
    final api = context.read<ApiClient>();
    List<Map<String, dynamic>> vehicules;
    try {
      vehicules = [for (final v in await api.get('vehicules/') as List) Map<String, dynamic>.from(v as Map)];
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
      return;
    }
    if (!mounted) return;
    final attribue = carte['vehicule']?.toString();
    if (attribue != null && attribue.isNotEmpty) vehicules = vehicules.where((v) => v['id'] == attribue).toList();
    if (vehicules.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(t('Ajoutez d\'abord un véhicule.'))));
      return;
    }
    final vehicule = vehicules.length == 1
        ? vehicules.first
        : await showModalBottomSheet<Map<String, dynamic>>(
            context: context,
            builder: (ctx) => SafeArea(
              child: ListView(shrinkWrap: true, children: [
                ListTile(title: Text(t('Pour quel véhicule ?'), style: Theme.of(ctx).textTheme.titleMedium)),
                for (final v in vehicules)
                  ListTile(
                    leading: const Icon(Icons.directions_car),
                    title: Text('${v['marque']} ${v['modele']}'),
                    subtitle: Text((v['immatriculation'] ?? '').toString()),
                    onTap: () => Navigator.pop(ctx, v),
                  ),
              ]),
            ),
          );
    if (vehicule == null || !mounted) return;

    // Plein ou recharge selon la carte et l'énergie du véhicule
    final energie = vehicule['energie'] as String?;
    final type = carte['type_carte'] as String?;
    Ressource? ressource;
    if (type == 'recharge') {
      ressource = recharges;
    } else if (type == 'carburant') {
      ressource = pleins;
    } else if (energie == 'electrique') {
      ressource = recharges;
    } else if (energie == 'phev') {
      ressource = await showModalBottomSheet<Ressource>(
        context: context,
        builder: (ctx) => SafeArea(
          child: Column(mainAxisSize: MainAxisSize.min, children: [
            ListTile(leading: const Icon(Icons.local_gas_station), title: Text(t('Plein')), onTap: () => Navigator.pop(ctx, pleins)),
            ListTile(leading: const Icon(Icons.ev_station), title: Text(t('Recharge')), onTap: () => Navigator.pop(ctx, recharges)),
          ]),
        ),
      );
    } else {
      ressource = pleins;
    }
    if (ressource == null || !mounted) return;
    if (ressource.chemin == 'pleins' && energie == 'electrique') {
      ScaffoldMessenger.of(context)
          .showSnackBar(SnackBar(content: Text(t('Ce véhicule électrique ne fait pas de pleins de carburant.'))));
      return;
    }
    final ok = await Navigator.push<bool>(
      context,
      MaterialPageRoute(
        builder: (_) => FormulaireEcran(
          ressource: ressource!,
          vehiculeId: vehicule['id'] as String,
          vehicule: vehicule,
          initiales: {'carte': '${carte['id']}'},
        ),
      ),
    );
    if (ok == true && mounted) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(t('Dépense enregistrée avec la carte.'))));
    }
  }

  IconData _icone(String? type) => switch (type) {
        'recharge' => Icons.ev_station,
        'mixte' => Icons.credit_card,
        _ => Icons.local_gas_station,
      };

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(t('Cartes carburant / recharge')),
        actions: [
          IconButton(
            icon: const Icon(Icons.bar_chart),
            tooltip: t('Rapport des cartes'),
            onPressed: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const RapportCartesEcran())),
          ),
        ],
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: _formulaire,
        icon: const Icon(Icons.add),
        label: Text(t('Carte')),
      ),
      body: RefreshIndicator(
        onRefresh: () async {
          setState(_charger);
          await _cartes;
        },
        child: FutureBuilder<List<Map<String, dynamic>>>(
          future: _cartes,
          builder: (context, snap) {
            if (snap.connectionState != ConnectionState.done) return const Center(child: CircularProgressIndicator());
            if (snap.hasError) {
              return ListView(children: [Padding(padding: const EdgeInsets.all(24), child: Text('${snap.error}'))]);
            }
            final liste = snap.data!;
            if (liste.isEmpty) {
              return ListView(padding: const EdgeInsets.all(24), children: [
                const Icon(Icons.credit_card, size: 56),
                const SizedBox(height: 12),
                Text(
                    t('Ajoutez vos cartes carburant ou de recharge : choisissez-les lors d\'un plein ou d\'une recharge, '
                        'et suivez les dépenses de chaque carte dans le rapport.'),
                    textAlign: TextAlign.center),
                const SizedBox(height: 16),
                Center(
                    child: FilledButton.icon(
                        onPressed: _formulaire, icon: const Icon(Icons.add), label: Text(t('Ajouter une carte')))),
              ]);
            }
            return ListView(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 96),
              children: [
                for (final c in liste)
                  Card(
                    clipBehavior: Clip.antiAlias,
                    child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                      ListTile(
                        leading: CircleAvatar(child: Icon(_icone(c['type_carte'] as String?))),
                        title: Text(cartes.titreLigne(c, Unites.compte),
                            style: const TextStyle(fontWeight: FontWeight.w600)),
                        subtitle: Text([
                          cartes.sousTitreLigne(c, Unites.compte),
                          if (c['plafond_mensuel'] != null) t('plafond {montant} / mois', {'montant': euros(c['plafond_mensuel'])}),
                          if (c['payee_par_employeur'] == true) t('payée par l\'employeur'),
                          if (c['date_expiration'] != null) t('expire le {date}', {'date': dateFr(c['date_expiration'])}),
                        ].where((x) => x.toString().isNotEmpty).join(' · ')),
                        trailing: c['actif'] == false
                            ? Chip(label: Text(t('inactive')))
                            : (c['est_expiree'] == true ? Chip(label: Text(t('expirée'))) : null),
                        onTap: () => _formulaire(c),
                      ),
                      if (c['actif'] != false && c['est_expiree'] != true)
                        Padding(
                          padding: const EdgeInsets.fromLTRB(12, 0, 12, 12),
                          child: Row(children: [
                            Expanded(
                              child: FilledButton.icon(
                                onPressed: () => _utiliser(c),
                                icon: const Icon(Icons.contactless),
                                label: Text(t('Utiliser la carte')),
                              ),
                            ),
                            const SizedBox(width: 8),
                            OutlinedButton.icon(
                              onPressed: () => Navigator.push(context,
                                  MaterialPageRoute(builder: (_) => RapportCartesEcran(carteId: c['id'] as int?))),
                              icon: const Icon(Icons.bar_chart),
                              label: Text(t('Rapport')),
                            ),
                          ]),
                        ),
                    ]),
                  ),
              ],
            );
          },
        ),
      ),
    );
  }
}

/// Rapport des cartes : dépenses par carte, par mois et par véhicule, plafonds dépassés, cartes qui expirent.
class RapportCartesEcran extends StatefulWidget {
  const RapportCartesEcran({super.key, this.carteId});

  final int? carteId;

  @override
  State<RapportCartesEcran> createState() => _RapportCartesEcranState();
}

class _RapportCartesEcranState extends State<RapportCartesEcran> {
  String _periode = 'annee';
  late Future<Map<String, dynamic>> _rapport;

  @override
  void initState() {
    super.initState();
    _charger();
  }

  (DateTime, DateTime) get _dates {
    final a = DateTime.now();
    return switch (_periode) {
      'mois' => (DateTime(a.year, a.month, 1), a),
      '12mois' => (DateTime(a.year - 1, a.month, a.day + 1), a),
      'annee_precedente' => (DateTime(a.year - 1, 1, 1), DateTime(a.year - 1, 12, 31)),
      _ => (DateTime(a.year, 1, 1), a),
    };
  }

  void _charger() {
    final (debut, fin) = _dates;
    _rapport = context.read<ApiClient>().get('cartes/rapport/', params: {
      'debut': dateIso(debut),
      'fin': dateIso(fin),
      if (widget.carteId != null) 'carte': '${widget.carteId}',
    }).then((r) => Map<String, dynamic>.from(r as Map));
  }

  Map<String, String> get _periodes => {
        'mois': t('Ce mois-ci'),
        'annee': t('Cette année'),
        '12mois': t('12 derniers mois'),
        'annee_precedente': t('Année précédente'),
      };

  @override
  Widget build(BuildContext context) {
    final tt = Theme.of(context).textTheme;
    return Scaffold(
      appBar: AppBar(title: Text(t('Rapport des cartes'))),
      body: FutureBuilder<Map<String, dynamic>>(
        future: _rapport,
        builder: (context, snap) {
          final entete = Padding(
            padding: const EdgeInsets.fromLTRB(16, 12, 16, 0),
            child: Wrap(spacing: 8, children: [
              for (final p in _periodes.entries)
                ChoiceChip(
                  label: Text(p.value),
                  selected: _periode == p.key,
                  onSelected: (_) => setState(() {
                    _periode = p.key;
                    _charger();
                  }),
                ),
            ]),
          );
          if (snap.connectionState != ConnectionState.done) {
            return Column(children: [entete, const Expanded(child: Center(child: CircularProgressIndicator()))]);
          }
          if (snap.hasError) return ListView(children: [entete, Padding(padding: const EdgeInsets.all(24), child: Text('${snap.error}'))]);
          final r = snap.data!;
          final total = Map<String, dynamic>.from(r['total'] as Map);
          final listeCartes = [for (final c in (r['cartes'] as List? ?? [])) Map<String, dynamic>.from(c as Map)];
          final mois = [for (final m in (r['par_mois'] as List? ?? [])) Map<String, dynamic>.from(m as Map)];
          final vehicules = [for (final v in (r['par_vehicule'] as List? ?? [])) Map<String, dynamic>.from(v as Map)];
          final sansCarte = Map<String, dynamic>.from(r['sans_carte'] as Map? ?? {});
          final expirent = [for (final e in (r['expirent'] as List? ?? [])) Map<String, dynamic>.from(e as Map)];
          return ListView(
            padding: const EdgeInsets.only(bottom: 32),
            children: [
              entete,
              Padding(
                padding: const EdgeInsets.fromLTRB(16, 8, 16, 0),
                child: Text(t('Du {debut} au {fin}', {'debut': dateFr(r['debut']), 'fin': dateFr(r['fin'])}), style: tt.bodySmall),
              ),
              Padding(
                padding: const EdgeInsets.all(12),
                child: Row(children: [
                  _tuile(t('Dépenses avec les cartes'), euros(total['montant']), t('{n} transactions', {'n': total['nb']})),
                  _tuile(t('dont TVA'), euros(total['tva']), null),
                  if (widget.carteId == null)
                    _tuile(t('Sans carte'), euros(sansCarte['montant']), t('{n} transactions', {'n': sansCarte['nb'] ?? 0})),
                ]),
              ),
              if (mois.isNotEmpty) _graphiqueMois(mois),
              _titre(t('Par carte')),
              for (final c in listeCartes)
                Card(
                  margin: const EdgeInsets.symmetric(horizontal: 12, vertical: 4),
                  child: ListTile(
                    title: Text(c['nom'].toString()),
                    subtitle: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                      Text([
                        c['type'],
                        t('{n} transactions', {'n': c['nb']}),
                        if ((enDouble(c['litres']) ?? 0) > 0) '${nombre(c['litres'])} L',
                        if ((enDouble(c['kwh']) ?? 0) > 0) '${nombre(c['kwh'])} kWh',
                        if (c['employeur'] == true) t('payée par l\'employeur'),
                      ].join(' · ')),
                      for (final m in (c['mois_depasses'] as List? ?? []))
                        Text(
                            t('Plafond dépassé en {mois} : {montant}',
                                {'mois': (m as Map)['mois'], 'montant': euros(m['montant'])}),
                            style: const TextStyle(color: Colors.red)),
                    ]),
                    trailing: Text(euros(c['montant']), style: const TextStyle(fontWeight: FontWeight.bold)),
                  ),
                ),
              if (listeCartes.isEmpty)
                Padding(padding: const EdgeInsets.all(16), child: Text(t('Aucune carte.'))),
              if (vehicules.isNotEmpty) ...[
                _titre(t('Par véhicule')),
                Card(
                  margin: const EdgeInsets.symmetric(horizontal: 12),
                  child: Column(children: [
                    for (final v in vehicules)
                      ListTile(
                        leading: const Icon(Icons.directions_car),
                        title: Text(v['libelle'].toString()),
                        subtitle: Text(t('{n} transactions', {'n': v['nb']})),
                        trailing: Text(euros(v['montant'])),
                      ),
                  ]),
                ),
              ],
              if (expirent.isNotEmpty) ...[
                _titre(t('À surveiller')),
                for (final e in expirent)
                  ListTile(
                    leading: const Icon(Icons.warning_amber, color: Colors.orange),
                    title: Text(e['nom'].toString()),
                    subtitle: Text(t('expire le {date}', {'date': dateFr(e['date_expiration'])})),
                  ),
              ],
            ],
          );
        },
      ),
    );
  }

  Widget _tuile(String libelle, String valeur, String? sous) => Expanded(
        child: Card(
          child: Padding(
            padding: const EdgeInsets.all(10),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(libelle, style: Theme.of(context).textTheme.bodySmall),
              Text(valeur, style: const TextStyle(fontWeight: FontWeight.bold)),
              if (sous != null) Text(sous, style: Theme.of(context).textTheme.bodySmall),
            ]),
          ),
        ),
      );

  Widget _titre(String texte) => Padding(
        padding: const EdgeInsets.fromLTRB(16, 16, 16, 6),
        child: Text(texte, style: Theme.of(context).textTheme.titleMedium),
      );

  Widget _graphiqueMois(List<Map<String, dynamic>> mois) {
    final max = mois.fold<double>(0, (m, x) => (enDouble(x['montant']) ?? 0) > m ? enDouble(x['montant'])! : m);
    return Card(
      margin: const EdgeInsets.symmetric(horizontal: 12),
      child: Padding(
        padding: const EdgeInsets.fromLTRB(8, 16, 16, 8),
        child: SizedBox(
          height: 180,
          child: BarChart(BarChartData(
            maxY: max <= 0 ? 1 : max * 1.15,
            gridData: const FlGridData(show: false),
            borderData: FlBorderData(show: false),
            titlesData: FlTitlesData(
              topTitles: const AxisTitles(sideTitles: SideTitles(showTitles: false)),
              rightTitles: const AxisTitles(sideTitles: SideTitles(showTitles: false)),
              leftTitles: const AxisTitles(sideTitles: SideTitles(showTitles: false)),
              bottomTitles: AxisTitles(
                sideTitles: SideTitles(
                  showTitles: true,
                  getTitlesWidget: (v, meta) {
                    final i = v.toInt();
                    if (i < 0 || i >= mois.length) return const SizedBox.shrink();
                    return Text(mois[i]['mois'].toString().substring(5), style: const TextStyle(fontSize: 10));
                  },
                ),
              ),
            ),
            barTouchData: BarTouchData(
              touchTooltipData: BarTouchTooltipData(
                getTooltipItem: (groupe, i, barre, j) =>
                    BarTooltipItem('${mois[groupe.x]['mois']}\n${euros(barre.toY)}', const TextStyle(color: Colors.white)),
              ),
            ),
            barGroups: [
              for (var i = 0; i < mois.length; i++)
                BarChartGroupData(x: i, barRods: [
                  BarChartRodData(toY: enDouble(mois[i]['montant']) ?? 0, width: 14, color: const Color(0xFF2563EB)),
                ]),
            ],
          )),
        ),
      ),
    );
  }
}
