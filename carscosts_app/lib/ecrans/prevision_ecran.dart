import 'package:fl_chart/fl_chart.dart';
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../api/api_client.dart';
import '../l10n/langue.dart';
import '../l10n/unites.dart';
import '../widgets/axes.dart';
import '../widgets/format.dart';
import '../widgets/icone_couleur.dart';

/// Couleur de chaque poste de la prévision (mêmes couleurs que le serveur).
const couleursPrevision = <String, Color>{
  'petit_entretien': Color(0xFF2563EB),
  'gros_entretien': Color(0xFF7C3AED),
  'freins_avant': Color(0xFFDC2626),
  'freins_arriere': Color(0xFFF97316),
  'courroie': Color(0xFF0891B2),
  'pneus': Color(0xFF16A34A),
  'pneus_avant': Color(0xFF16A34A),
  'pneus_arriere': Color(0xFF65A30D),
  'carburant': Color(0xFFEA580C),
  'recharge': Color(0xFF0EA5E9),
  'gnc': Color(0xFFA16207),
};

/// Couleurs du graphique annuel : entretien (pièces, pneus) et énergie (carburant, recharges)
const _couleurEntretien = Color(0xFF2563EB);
const _couleurEnergie = Color(0xFFEA580C);

/// Icône en couleurs de chaque poste (assets/icones/)
const iconesPrevision = <String, String>{
  'petit_entretien': 'huile_moteur',
  'gros_entretien': 'entretien',
  'freins_avant': 'freins',
  'freins_arriere': 'freins',
  'courroie': 'courroie_de_distribution',
  'pneus': 'pneus',
  'pneus_avant': 'pneus',
  'pneus_arriere': 'pneus',
  'carburant': 'pompe_a_essence',
  'recharge': 'electricite',
  'gnc': 'pompe_a_essence',
};

/// Postes dont le rappel se règle ici (le petit entretien et la courroie : plan d'entretien).
const postesReglables = {'gros_entretien', 'freins_avant', 'freins_arriere'};

Color couleurStatut(String? statut) => switch (statut) {
      'en_retard' => Colors.red,
      'proche' => Colors.orange,
      'a_venir' => Colors.green,
      _ => Colors.grey,
    };

String libelleStatut(String? statut) => switch (statut) {
      'en_retard' => t('En retard'),
      'proche' => t('Bientôt'),
      'a_venir' => t('À venir'),
      _ => t('Inconnu'),
    };

/// Rappels d'entretien et prévision des frais d'un véhicule : petit et gros entretien, disques et plaquettes
/// avant (60 000 km) et arrière (80 000 km), courroie ; calcul de l'entretien fait avant l'échéance.
class PrevisionEcran extends StatefulWidget {
  const PrevisionEcran({super.key, required this.vehicule});

  final Map<String, dynamic> vehicule;

  @override
  State<PrevisionEcran> createState() => _PrevisionEcranState();
}

class _PrevisionEcranState extends State<PrevisionEcran> {
  int _horizon = 36;
  int? _simulerKm;
  DateTime? _simulerDate;
  late Future<Map<String, dynamic>> _donnees;

  Unites get _unites => Unites.de(widget.vehicule);

  @override
  void initState() {
    super.initState();
    _charger();
  }

  void _charger() {
    _donnees = context.read<ApiClient>().get('vehicules/${widget.vehicule['id']}/prevision/', params: {
      'horizon': '$_horizon',
      if (_simulerKm != null) 'simuler_km': '$_simulerKm',
      if (_simulerDate != null) 'simuler_date': dateIso(_simulerDate!),
    }).then((r) => Map<String, dynamic>.from(r as Map));
  }

  Future<void> _regler(String code, Map<String, dynamic> reglage) async {
    try {
      await context.read<ApiClient>().put('vehicules/${widget.vehicule['id']}/prevision/', {code: reglage});
      if (mounted) setState(_charger);
    } catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('$e')));
    }
  }

  Future<void> _modifierIntervalle(Map<String, dynamic> p) async {
    final kmCtrl = TextEditingController(
        text: p['intervalle_km'] == null ? '' : _unites.depuisKm(enDouble(p['intervalle_km']) ?? 0).round().toString());
    final moisCtrl = TextEditingController(text: (p['intervalle_mois'] ?? '').toString());
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(p['libelle'].toString()),
        content: Column(mainAxisSize: MainAxisSize.min, children: [
          TextField(
            controller: kmCtrl,
            keyboardType: TextInputType.number,
            decoration: InputDecoration(labelText: t('Tous les'), suffixText: _unites.symboleDistance),
          ),
          TextField(
            controller: moisCtrl,
            keyboardType: TextInputType.number,
            decoration: InputDecoration(labelText: t('ou tous les (mois)'), helperText: t('Vide : kilométrage seul.')),
          ),
        ]),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: Text(t('Annuler'))),
          FilledButton(onPressed: () => Navigator.pop(ctx, true), child: Text(t('Enregistrer'))),
        ],
      ),
    );
    if (ok != true) return;
    final km = int.tryParse(kmCtrl.text.trim());
    await _regler(p['code'].toString(), {
      'rappel': true,
      'intervalle_km': km == null ? null : _unites.versKm(km).round(),
      'intervalle_mois': int.tryParse(moisCtrl.text.trim()),
    });
  }

  Future<void> _simuler(int kmActuel) async {
    final kmCtrl = TextEditingController(text: _unites.depuisKm(kmActuel).round().toString());
    DateTime jour = DateTime.now();
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => StatefulBuilder(
        builder: (ctx, setDialog) => AlertDialog(
          title: Text(t('Et si je le fais à ce moment-là ?')),
          content: Column(mainAxisSize: MainAxisSize.min, children: [
            ListTile(
              contentPadding: EdgeInsets.zero,
              leading: const Icon(Icons.event),
              title: Text(dateFr(dateIso(jour))),
              onTap: () async {
                final d = await showDatePicker(
                    context: ctx,
                    initialDate: jour,
                    firstDate: DateTime.now().subtract(const Duration(days: 365)),
                    lastDate: DateTime.now().add(const Duration(days: 3650)));
                if (d != null) setDialog(() => jour = d);
              },
            ),
            TextField(
              controller: kmCtrl,
              keyboardType: TextInputType.number,
              decoration: InputDecoration(labelText: t('Kilométrage'), suffixText: _unites.symboleDistance),
            ),
          ]),
          actions: [
            TextButton(onPressed: () => Navigator.pop(ctx, false), child: Text(t('Annuler'))),
            FilledButton(onPressed: () => Navigator.pop(ctx, true), child: Text(t('Calculer'))),
          ],
        ),
      ),
    );
    if (ok != true) return;
    final valeur = int.tryParse(kmCtrl.text.trim());
    setState(() {
      _simulerDate = jour;
      _simulerKm = valeur == null ? null : _unites.versKm(valeur).round();
      _charger();
    });
  }

  @override
  Widget build(BuildContext context) {
    final v = widget.vehicule;
    return Scaffold(
      appBar: AppBar(title: Text('${t('Prévision d\'entretien')} – ${v['marque'] ?? ''} ${v['modele'] ?? ''}'.trim())),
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
            final d = snap.data!;
            final postes = [for (final p in (d['postes'] as List? ?? [])) Map<String, dynamic>.from(p as Map)];
            final prevision = Map<String, dynamic>.from(d['prevision'] as Map? ?? {});
            final kmActuel = (enDouble(d['km_actuel']) ?? 0).round();
            return ListView(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
              children: [
                _chiffres(d, prevision),
                const SizedBox(height: 8),
                Wrap(spacing: 8, children: [
                  for (final h in const [12, 24, 36, 60])
                    ChoiceChip(
                      label: Text(t('{n} mois', {'n': '$h'})),
                      selected: _horizon == h,
                      onSelected: (_) => setState(() {
                        _horizon = h;
                        _charger();
                      }),
                    ),
                ]),
                const SizedBox(height: 16),
                Text(t('Prochaines échéances'), style: Theme.of(context).textTheme.titleMedium),
                const SizedBox(height: 8),
                for (final p in postes) _carte(p),
                const SizedBox(height: 8),
                OutlinedButton.icon(
                  onPressed: () => _simuler(kmActuel),
                  icon: const Icon(Icons.calculate),
                  label: Text(t('Et si je le fais à ce moment-là ?')),
                ),
                if (d['simulation'] != null) _simulation(Map<String, dynamic>.from(d['simulation'] as Map)),
                const SizedBox(height: 16),
                Text(t('Frais prévus'), style: Theme.of(context).textTheme.titleMedium),
                const SizedBox(height: 8),
                _frais(prevision),
                const SizedBox(height: 16),
                _tropTot(postes, d),
                const SizedBox(height: 12),
                Text(
                  t('Le premier des deux : kilométrage ou durée. Coût estimé : le dernier montant payé pour ce poste, '
                      'sinon un prix indicatif (garage indépendant, TVAC). Fait avant l\'échéance : la part de durée de vie '
                      'non utilisée est perdue ; l\'échéance suivante repart du jour et du kilométrage réels.'),
                  style: Theme.of(context).textTheme.bodySmall,
                ),
                const SizedBox(height: 6),
                Text(
                  t('Pneus : kilométrage moyen de vos trains remplacés, sinon 40 000 km (deux montes : chacune la moitié du temps). '
                      'Énergie : kilométrage annuel × consommation moyenne (entre pleins complets, sinon consommation globale) '
                      '× prix moyen des 12 derniers mois.'),
                  style: Theme.of(context).textTheme.bodySmall,
                ),
              ],
            );
          },
        ),
      ),
    );
  }

  Widget _chiffres(Map<String, dynamic> d, Map<String, dynamic> prevision) {
    Widget tuile(String libelle, String valeur, {String? sous}) => Expanded(
          child: Card(
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(libelle, style: Theme.of(context).textTheme.bodySmall),
                const SizedBox(height: 4),
                Text(valeur, style: Theme.of(context).textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
                if (sous != null) Text(sous, style: Theme.of(context).textTheme.bodySmall),
              ]),
            ),
          ),
        );
    final coutKm = enDouble(prevision['cout_km']);
    final coutKmEnergie = enDouble(prevision['cout_km_energie']);
    String parKm(double? v) =>
        v == null ? '—' : '${nombre(_unites.miles ? v * Unites.kmParMile : v, decimales: 3)} €/${_unites.symboleDistance}';
    return Column(children: [
      Row(children: [
        tuile(t('Frais prévus'), euros(prevision['total']),
            sous: '${t('sur {n} mois', {'n': '$_horizon'})}\n'
                '${t('Entretien')} ${euros(prevision['total_entretien'])} · ${t('Énergie')} ${euros(prevision['total_energie'])}'),
        tuile(t('À mettre de côté'), '${euros(prevision['provision_mensuelle'])} / ${t('mois')}'),
      ]),
      Row(children: [
        tuile(
            t('Kilométrage annuel'),
            '${km(d['km_par_an'], _unites)} / ${t('an')}',
            sous: d['source_km'] == 'historique' ? t('selon vos relevés') : t('estimation par défaut')),
        tuile(t('Entretien au km'), parKm(coutKm)),
      ]),
      Row(children: [
        tuile(t('Énergie au km'), parKm(coutKmEnergie)),
        tuile(t('Total au km'), parKm(enDouble(prevision['cout_km_total']))),
      ]),
    ]);
  }

  Widget _carte(Map<String, dynamic> p) {
    final prochaine = Map<String, dynamic>.from(p['prochaine'] as Map? ?? {});
    final reglage = Map<String, dynamic>.from(p['reglage'] as Map? ?? {});
    final siMaintenant = p['si_maintenant'] == null ? null : Map<String, dynamic>.from(p['si_maintenant'] as Map);
    final calcul = siMaintenant?['calcul'] == null ? null : Map<String, dynamic>.from(siMaintenant!['calcul'] as Map);
    final perte = enDouble(calcul?['perte']) ?? 0;
    final statut = prochaine['statut']?.toString();
    final kmRestants = enDouble(prochaine['km_restants']);
    final reglable = postesReglables.contains(p['code']);
    final intervalle = [
      if (p['intervalle_km'] != null && (enDouble(p['intervalle_km']) ?? 0) > 0) km(p['intervalle_km'], _unites),
      if (p['intervalle_mois'] != null && (enDouble(p['intervalle_mois']) ?? 0) > 0)
        t('{n} mois', {'n': '${p['intervalle_mois']}'}),
    ].join(' / ');
    return Card(
      child: Padding(
        padding: const EdgeInsets.fromLTRB(16, 12, 8, 8),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Row(children: [
            IconeCouleur(iconesPrevision[p['code']] ?? 'entretien', taille: 30),
            const SizedBox(width: 10),
            Expanded(child: Text(p['libelle'].toString(), style: const TextStyle(fontWeight: FontWeight.bold))),
            Chip(
              label: Text(libelleStatut(statut), style: const TextStyle(color: Colors.white, fontSize: 12)),
              backgroundColor: couleurStatut(statut),
              visualDensity: VisualDensity.compact,
            ),
          ]),
          const SizedBox(height: 4),
          Text(t('Tous les {intervalle}', {'intervalle': intervalle.isEmpty ? '—' : intervalle}),
              style: Theme.of(context).textTheme.bodySmall),
          const SizedBox(height: 4),
          Text([
            t('Prévu le {date}', {'date': dateFr(prochaine['date_prevue'])}),
            if (prochaine['km_prevu'] != null) t('vers {km}', {'km': km(prochaine['km_prevu'], _unites)}),
          ].join(' · ')),
          Text(
            [
              if (prochaine['echeance_km'] != null) t('limite {km}', {'km': km(prochaine['echeance_km'], _unites)}),
              if (prochaine['echeance_date'] != null) t('limite {date}', {'date': dateFr(prochaine['echeance_date'])}),
              if (kmRestants != null)
                kmRestants >= 0
                    ? t('encore {km}', {'km': km(kmRestants, _unites)})
                    : t('dépassé de {km}', {'km': km(-kmRestants, _unites)}),
            ].join(' · '),
            style: Theme.of(context).textTheme.bodySmall,
          ),
          const SizedBox(height: 4),
          Text(t('Coût estimé : {montant} ({source})', {
            'montant': euros(p['cout']),
            'source': _sourceCout(p),
          })),
          if (perte > 0)
            Text(
              t('Si fait aujourd\'hui : {pct} % non utilisés ({km}), soit {perte} perdus', {
                'pct': nombre(calcul?['part_perdue'], decimales: 0),
                'km': km(calcul?['km_non_utilises'], _unites),
                'perte': euros(perte),
              }),
              style: TextStyle(color: Colors.orange.shade800, fontSize: 13),
            ),
          if (reglable)
            Row(children: [
              Expanded(
                child: SwitchListTile(
                  contentPadding: EdgeInsets.zero,
                  dense: true,
                  title: Text(t('Rappel')),
                  value: reglage['rappel_actif'] == true,
                  onChanged: (actif) => _regler(p['code'].toString(), {
                    'rappel': actif,
                    'intervalle_km': p['intervalle_km'],
                    'intervalle_mois': p['intervalle_mois'],
                  }),
                ),
              ),
              IconButton(
                tooltip: t('Modifier l\'intervalle'),
                icon: const Icon(Icons.tune),
                onPressed: () => _modifierIntervalle(p),
              ),
            ])
          else
            Padding(
              padding: const EdgeInsets.only(top: 4, bottom: 4),
              child: Text(t('Rappel et intervalle : plan d\'entretien.'), style: Theme.of(context).textTheme.bodySmall),
            ),
        ]),
      ),
    );
  }

  Widget _simulation(Map<String, dynamic> s) {
    final postes = [for (final p in (s['postes'] as List? ?? [])) Map<String, dynamic>.from(p as Map)];
    return Card(
      color: Theme.of(context).colorScheme.secondaryContainer,
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(t('Simulation : le {date} à {km}', {'date': dateFr(s['date']), 'km': km(s['km'], _unites)}),
              style: const TextStyle(fontWeight: FontWeight.bold)),
          const SizedBox(height: 8),
          for (final p in postes)
            () {
              final c = p['calcul'] == null ? null : Map<String, dynamic>.from(p['calcul'] as Map);
              final perte = enDouble(c?['perte']) ?? 0;
              return Padding(
                padding: const EdgeInsets.symmetric(vertical: 4),
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text(p['libelle'].toString(), style: const TextStyle(fontWeight: FontWeight.w600)),
                  Text(
                    c == null
                        ? '—'
                        : c['retard'] == true
                            ? t('Échéance dépassée : rien de perdu, à faire au plus vite.')
                            : perte > 0
                                ? t('{pct} % de durée de vie non utilisée ({km}) : {perte} perdus', {
                                    'pct': nombre(c['part_perdue'], decimales: 0),
                                    'km': km(c['km_non_utilises'], _unites),
                                    'perte': euros(perte),
                                  })
                                : t('Au bon moment : rien de perdu.'),
                    style: Theme.of(context).textTheme.bodySmall,
                  ),
                  Text(
                    [
                      t('Échéance suivante'),
                      if (p['echeance_suivante_km'] != null) km(p['echeance_suivante_km'], _unites),
                      if (p['echeance_suivante_date'] != null) dateFr(p['echeance_suivante_date']),
                    ].join(' · '),
                    style: Theme.of(context).textTheme.bodySmall,
                  ),
                ]),
              );
            }(),
          Align(
            alignment: Alignment.centerRight,
            child: TextButton(
              onPressed: () => setState(() {
                _simulerKm = null;
                _simulerDate = null;
                _charger();
              }),
              child: Text(t('Fermer')),
            ),
          ),
        ]),
      ),
    );
  }

  Widget _frais(Map<String, dynamic> prevision) {
    final lignes = [for (final l in (prevision['lignes'] as List? ?? [])) Map<String, dynamic>.from(l as Map)];
    final annees = [for (final a in (prevision['par_annee'] as List? ?? [])) Map<String, dynamic>.from(a as Map)];
    final energie = [for (final e in (prevision['energie'] as List? ?? [])) Map<String, dynamic>.from(e as Map)];
    if (lignes.isEmpty && energie.isEmpty) {
      return Card(child: Padding(padding: const EdgeInsets.all(24), child: Text(t('Aucun frais prévu sur cette période.'))));
    }
    final g = Graduation(annees.fold<double>(0, (m, a) => (enDouble(a['total']) ?? 0) > m ? (enDouble(a['total']) ?? 0) : m));
    return Column(children: [
      Card(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(8, 16, 16, 8),
          child: SizedBox(
            height: 180,
            child: BarChart(BarChartData(
              maxY: g.max,
              gridData: g.grille,
              borderData: FlBorderData(show: false),
              titlesData: FlTitlesData(
                topTitles: const AxisTitles(sideTitles: SideTitles(showTitles: false)),
                rightTitles: const AxisTitles(sideTitles: SideTitles(showTitles: false)),
                leftTitles: AxisTitles(sideTitles: g.titres(reservedSize: 48, taille: 10)),
                bottomTitles: AxisTitles(
                  sideTitles: SideTitles(
                    showTitles: true,
                    getTitlesWidget: (v, meta) {
                      final i = v.toInt();
                      return i >= 0 && i < annees.length
                          ? Text('${annees[i]['annee']}', style: const TextStyle(fontSize: 11))
                          : const SizedBox.shrink();
                    },
                  ),
                ),
              ),
              barGroups: [
                for (var i = 0; i < annees.length; i++)
                  () {
                    final ent = enDouble(annees[i]['entretien']) ?? enDouble(annees[i]['total']) ?? 0;
                    final nrj = enDouble(annees[i]['energie']) ?? 0;
                    return BarChartGroupData(x: i, barRods: [
                      BarChartRodData(
                        toY: ent + nrj,
                        width: 22,
                        borderRadius: BorderRadius.circular(4),
                        rodStackItems: [
                          BarChartRodStackItem(0, ent, _couleurEntretien),
                          BarChartRodStackItem(ent, ent + nrj, _couleurEnergie),
                        ],
                      ),
                    ]);
                  }(),
              ],
            )),
          ),
        ),
      ),
      Padding(
        padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
        child: Wrap(spacing: 16, children: [
          for (final (libelle, couleur) in [(t('Entretien'), _couleurEntretien), (t('Énergie'), _couleurEnergie)])
            Row(mainAxisSize: MainAxisSize.min, children: [
              Container(width: 10, height: 10, color: couleur),
              const SizedBox(width: 6),
              Text(libelle, style: Theme.of(context).textTheme.bodySmall),
            ]),
        ]),
      ),
      for (final e in energie) _energie(e),
      if (lignes.isNotEmpty)
      Card(
        child: Column(children: [
          for (final l in lignes)
            ListTile(
              dense: true,
              leading: IconeCouleur(iconesPrevision[l['code']] ?? 'entretien', taille: 28),
              title: Text(l['libelle'].toString()),
              subtitle: Text('${dateFr(l['date'])} · ${km(l['km'], _unites)}'),
              trailing: Text(euros(l['cout']), style: const TextStyle(fontWeight: FontWeight.bold)),
            ),
        ]),
      ),
    ]);
  }

  /// Carburant / recharges prévus : km × consommation × prix moyen
  Widget _energie(Map<String, dynamic> e) {
    final unite = '${e['unite']}';
    final carburant = switch (unite) { 'kWh' => 'electricite', 'kg' => 'gnc', _ => 'sp95' };
    final (conso, uniteConso) = _unites.consommation(enDouble(e['conso']) ?? 0, unite);
    final quantite = _unites.depuisQuantite(enDouble(e['quantite']) ?? 0, carburant);
    final prix = _unites.prixParQuantite(enDouble(e['prix_unitaire']) ?? 0, carburant);
    final symbole = _unites.symboleQuantite(carburant);
    return Card(
      child: ListTile(
        leading: IconeCouleur(iconesPrevision[e['code']] ?? 'pompe_a_essence', taille: 30),
        title: Text('${e['libelle']}'),
        subtitle: Text(
          '${km(e['km'], _unites)} × ${nombre(conso)} $uniteConso'
          '${e['source_conso'] == 'globale' ? ' (${t('consommation globale')})' : ''}\n'
          '${nombre(quantite, decimales: 0)} $symbole × ${nombre(prix, decimales: 3)} €/$symbole',
        ),
        isThreeLine: true,
        trailing: Text(euros(e['total']), style: const TextStyle(fontWeight: FontWeight.bold)),
      ),
    );
  }

  Widget _tropTot(List<Map<String, dynamic>> postes, Map<String, dynamic> d) {
    final lignes = <Widget>[];
    for (final p in postes) {
      final h = Map<String, dynamic>.from(p['historique'] as Map? ?? {});
      for (final l in (h['lignes'] as List? ?? [])) {
        final ligne = Map<String, dynamic>.from(l as Map);
        final c = ligne['calcul'] == null ? null : Map<String, dynamic>.from(ligne['calcul'] as Map);
        if (c == null) continue;
        final perte = enDouble(c['perte']) ?? 0;
        final retard = c['retard'] == true;
        if (perte <= 0 && !retard) continue;
        lignes.add(ListTile(
          dense: true,
          leading: Icon(retard ? Icons.warning_amber : Icons.fast_forward, color: retard ? Colors.red : Colors.orange),
          title: Text('${p['libelle']} · ${dateFr(ligne['date'])}${ligne['km'] == null ? '' : ' · ${km(ligne['km'], _unites)}'}'),
          subtitle: Text(retard
              ? (c['depassement_km'] != null && (enDouble(c['depassement_km']) ?? 0) > 0
                  ? t('Fait en retard de {km}', {'km': km(c['depassement_km'], _unites)})
                  : t('Fait après l\'échéance'))
              : t('Fait {km} trop tôt ({pct} % non utilisés)', {
                  'km': km(c['km_non_utilises'], _unites),
                  'pct': nombre(c['part_perdue'], decimales: 0),
                })),
          trailing: perte > 0 ? Text(euros(perte), style: const TextStyle(fontWeight: FontWeight.bold)) : null,
        ));
      }
    }
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Row(children: [
        Expanded(child: Text(t('Entretiens faits trop tôt ou en retard'), style: Theme.of(context).textTheme.titleMedium)),
        Text(euros(d['perte_totale']), style: const TextStyle(fontWeight: FontWeight.bold)),
      ]),
      const SizedBox(height: 8),
      Card(
        child: lignes.isEmpty
            ? Padding(padding: const EdgeInsets.all(16), child: Text(t('Tous les entretiens encodés ont été faits au bon moment.')))
            : Column(children: lignes),
      ),
    ]);
  }
}

/// Prochaines échéances d'entretien de tous les véhicules (les plus urgentes d'abord).
class RappelsEntretienEcran extends StatefulWidget {
  const RappelsEntretienEcran({super.key});

  @override
  State<RappelsEntretienEcran> createState() => _RappelsEntretienEcranState();
}

class _RappelsEntretienEcranState extends State<RappelsEntretienEcran> {
  late Future<List<Map<String, dynamic>>> _donnees;

  @override
  void initState() {
    super.initState();
    _charger();
  }

  void _charger() {
    _donnees = context
        .read<ApiClient>()
        .get('vehicules/rappels-entretien/')
        .then((r) => [for (final x in (r as List)) Map<String, dynamic>.from(x as Map)]);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(t('Rappels d\'entretien'))),
      body: RefreshIndicator(
        onRefresh: () async {
          setState(_charger);
          await _donnees;
        },
        child: FutureBuilder<List<Map<String, dynamic>>>(
          future: _donnees,
          builder: (context, snap) {
            if (snap.connectionState != ConnectionState.done) return const Center(child: CircularProgressIndicator());
            if (snap.hasError) {
              return ListView(children: [Padding(padding: const EdgeInsets.all(24), child: Text('${snap.error}'))]);
            }
            final lignes = snap.data!;
            if (lignes.isEmpty) {
              return ListView(children: [Padding(padding: const EdgeInsets.all(24), child: Text(t('Aucun rappel pour l\'instant.')))]);
            }
            return ListView(padding: const EdgeInsets.all(12), children: [
              for (final r in lignes)
                Card(
                  child: ListTile(
                    leading: CircleAvatar(radius: 8, backgroundColor: couleurStatut(r['statut']?.toString())),
                    title: Text('${r['libelle']} – ${r['vehicule_libelle']}'),
                    subtitle: Text([
                      libelleStatut(r['statut']?.toString()),
                      t('Prévu le {date}', {'date': dateFr(r['date_prevue'])}),
                      if (r['km_restants'] != null)
                        (enDouble(r['km_restants']) ?? 0) >= 0
                            ? t('encore {km}', {'km': km(r['km_restants'])})
                            : t('dépassé de {km}', {'km': km(-(enDouble(r['km_restants']) ?? 0))}),
                    ].join(' · ')),
                    trailing: const Icon(Icons.chevron_right),
                    onTap: () async {
                      await Navigator.push(
                          context,
                          MaterialPageRoute(
                              builder: (_) => PrevisionEcran(vehicule: {'id': r['vehicule'], 'marque': r['vehicule_libelle']})));
                      if (mounted) setState(_charger);
                    },
                  ),
                ),
            ]);
          },
        ),
      ),
    );
  }
}


/// Origine du coût estimé d'un poste : dernier montant, moyenne du modèle / de la marque (autres
/// utilisateurs, anonyme), ou prix indicatif ajusté à la gamme de la marque.
String _sourceCout(Map p) {
  final refs = (p['references'] as Map?) ?? const {};
  switch (p['source_cout']) {
    case 'historique':
      return t('dernier montant payé');
    case 'modele':
      return t('moyenne du modèle, {n} entretiens', {'n': '${(refs['modele'] as Map?)?['nombre'] ?? ''}'});
    case 'marque':
      return t('moyenne de la marque, {n} entretiens', {'n': '${(refs['marque'] as Map?)?['nombre'] ?? ''}'});
    case 'impose':
      return t('montant imposé');
    default:
      final c = p['coefficient_gamme']?.toString();
      return c == null || p['gamme'] == 'moyenne' || p['gamme'] == null
          ? t('prix indicatif')
          : t('prix indicatif, gamme × {c}', {'c': c});
  }
}
