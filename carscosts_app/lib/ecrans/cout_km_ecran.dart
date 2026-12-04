import 'package:fl_chart/fl_chart.dart';
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../api/api_client.dart';
import '../l10n/langue.dart';
import '../l10n/unites.dart';
import '../widgets/format.dart';

/// Couleur fixe de chaque poste (même couleur pour un véhicule et pour l'ensemble des véhicules).
const couleursPostes = <String, Color>{
  'carburant': Color(0xFF2563EB),
  'recharge': Color(0xFF16A34A),
  'entretien': Color(0xFFF59E0B),
  'freins': Color(0xFFDC2626),
  'pneus': Color(0xFF4B5563),
  'reparations': Color(0xFF7C3AED),
  'carrosserie': Color(0xFFEA580C),
  'controle_technique': Color(0xFF0891B2),
  'assurance': Color(0xFF0EA5E9),
  'taxes': Color(0xFF84CC16),
  'parking': Color(0xFFEC4899),
  'financement': Color(0xFFA16207),
  'autres': Color(0xFFA3A3A3),
  'perte_valeur': Color(0xFF1F2937),
};

/// Coût au kilomètre par poste (carburant, entretien, freins, pneus, assurance…) et camembert des coûts,
/// pour un véhicule (vehicule != null) ou pour tous les véhicules.
class CoutKmEcran extends StatefulWidget {
  const CoutKmEcran({super.key, this.vehicule});

  final Map<String, dynamic>? vehicule;

  @override
  State<CoutKmEcran> createState() => _CoutKmEcranState();
}

class _CoutKmEcranState extends State<CoutKmEcran> {
  bool _avecAchat = true;
  late Future<Map<String, dynamic>> _donnees;
  int? _touche;

  @override
  void initState() {
    super.initState();
    _charger();
  }

  void _charger() {
    final v = widget.vehicule;
    final chemin = v == null ? 'vehicules/cout-km/' : 'vehicules/${v['id']}/cout-km/';
    _donnees = context
        .read<ApiClient>()
        .get(chemin, params: {'achat': _avecAchat ? '1' : '0'})
        .then((r) => Map<String, dynamic>.from(r as Map));
  }

  Unites get _unites => widget.vehicule == null ? Unites.compte : Unites.de(widget.vehicule);

  /// Coût par km (serveur) → par km ou par mile selon les unités
  String _parDistance(dynamic v) {
    final x = enDouble(v);
    if (x == null) return '—';
    final parUnite = _unites.miles ? x * 1.609344 : x;
    return '${nombre(parUnite, decimales: 3)} €/${_unites.symboleDistance}';
  }

  String _par100(dynamic v) {
    final x = enDouble(v);
    if (x == null) return '—';
    final parUnite = _unites.miles ? x * 1.609344 : x;
    return '${nombre(parUnite, decimales: 2)} € / 100 ${_unites.symboleDistance}';
  }

  @override
  Widget build(BuildContext context) {
    final v = widget.vehicule;
    return Scaffold(
      appBar: AppBar(
        title: Text(v == null ? t('Coût au km – tous les véhicules') : '${t('Coût au km')} – ${v['marque']} ${v['modele']}'),
      ),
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
            final vehicules = [for (final x in (d['vehicules'] as List? ?? [])) Map<String, dynamic>.from(x as Map)];
            return ListView(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
              children: [
                SegmentedButton<bool>(
                  segments: [
                    ButtonSegment(value: true, label: Text(t('Coût complet'))),
                    ButtonSegment(value: false, label: Text(t('Utilisation seule'))),
                  ],
                  selected: {_avecAchat},
                  onSelectionChanged: (s) => setState(() {
                    _avecAchat = s.first;
                    _touche = null;
                    _charger();
                  }),
                ),
                const SizedBox(height: 4),
                Text(
                  _avecAchat
                      ? t('Avec la perte de valeur du véhicule (prix d\'achat − valeur de revente).')
                      : t('Carburant, entretien, réparations, assurance, taxes… sans le prix d\'achat.'),
                  style: Theme.of(context).textTheme.bodySmall,
                ),
                const SizedBox(height: 12),
                _chiffres(d),
                const SizedBox(height: 12),
                if (postes.isEmpty)
                  Card(child: Padding(padding: const EdgeInsets.all(24), child: Text(t('Aucun coût enregistré.'))))
                else
                  _camembert(postes, d),
                const SizedBox(height: 12),
                if (postes.isNotEmpty) _tableau(postes, d),
                if (vehicules.isNotEmpty) ...[
                  const SizedBox(height: 16),
                  Text(t('Par véhicule'), style: Theme.of(context).textTheme.titleMedium),
                  const SizedBox(height: 8),
                  Card(
                    child: Column(children: [
                      for (final x in vehicules)
                        ListTile(
                          title: Text(x['libelle'].toString()),
                          subtitle: Text([
                            if ((x['immatriculation'] ?? '').toString().isNotEmpty) x['immatriculation'],
                            km(x['km'], _unites),
                            if ((x['principal'] ?? '').toString().isNotEmpty) t('surtout : {poste}', {'poste': x['principal']}),
                          ].join(' · ')),
                          trailing: Column(mainAxisAlignment: MainAxisAlignment.center, crossAxisAlignment: CrossAxisAlignment.end, children: [
                            Text(_parDistance(x['cout_km']), style: const TextStyle(fontWeight: FontWeight.bold)),
                            Text(euros(x['total']), style: Theme.of(context).textTheme.bodySmall),
                          ]),
                        ),
                    ]),
                  ),
                ],
                const SizedBox(height: 12),
                Text(
                  t('Montants payés TVAC. Kilomètres parcourus depuis l\'achat (ou depuis le premier kilométrage saisi). '
                      'Pleins payés avec une carte de l\'employeur non comptés.'),
                  style: Theme.of(context).textTheme.bodySmall,
                ),
              ],
            );
          },
        ),
      ),
    );
  }

  Widget _chiffres(Map<String, dynamic> d) {
    Widget tuile(String libelle, String valeur, {String? sous, bool gras = false}) => Expanded(
          child: Card(
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(libelle, style: Theme.of(context).textTheme.bodySmall),
                const SizedBox(height: 4),
                Text(valeur,
                    style: gras
                        ? Theme.of(context).textTheme.titleLarge?.copyWith(fontWeight: FontWeight.bold)
                        : Theme.of(context).textTheme.titleMedium),
                if (sous != null) Text(sous, style: Theme.of(context).textTheme.bodySmall),
              ]),
            ),
          ),
        );
    return Row(children: [
      tuile(t('Coût au km'), _parDistance(d['cout_km']), sous: _par100(d['cout_km']), gras: true),
      tuile(t('Coût total'), euros(d['total']), sous: km(d['km'], _unites)),
    ]);
  }

  Widget _camembert(List<Map<String, dynamic>> postes, Map<String, dynamic> d) {
    final total = enDouble(d['total']) ?? 0;
    final touche = _touche != null && _touche! < postes.length ? postes[_touche!] : null;
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(t('Répartition des coûts'), style: Theme.of(context).textTheme.titleMedium),
          const SizedBox(height: 12),
          SizedBox(
            height: 240,
            child: Stack(alignment: Alignment.center, children: [
              PieChart(PieChartData(
                sectionsSpace: 2,
                centerSpaceRadius: 64,
                pieTouchData: PieTouchData(touchCallback: (evenement, reponse) {
                  if (!evenement.isInterestedForInteractions || reponse?.touchedSection == null) return;
                  final i = reponse!.touchedSection!.touchedSectionIndex;
                  if (i >= 0 && i != _touche) setState(() => _touche = i);
                }),
                sections: [
                  for (var i = 0; i < postes.length; i++)
                    () {
                      final p = postes[i];
                      final pct = enDouble(p['part']) ?? 0;
                      return PieChartSectionData(
                        value: enDouble(p['montant']) ?? 0,
                        color: couleursPostes[p['code']] ?? Colors.grey,
                        radius: i == _touche ? 58 : 50,
                        title: pct >= 6 ? '${pct.round()} %' : '',
                        titleStyle: const TextStyle(fontSize: 11, fontWeight: FontWeight.bold, color: Colors.white),
                      );
                    }(),
                ],
              )),
              Column(mainAxisSize: MainAxisSize.min, children: [
                Text(touche == null ? t('Coût total') : touche['libelle'].toString(),
                    textAlign: TextAlign.center, style: Theme.of(context).textTheme.bodySmall),
                Text(euros(touche == null ? total : touche['montant']), style: const TextStyle(fontWeight: FontWeight.bold)),
                if (touche != null) Text(_parDistance(touche['par_km']), style: Theme.of(context).textTheme.bodySmall),
              ]),
            ]),
          ),
          const SizedBox(height: 12),
          Wrap(spacing: 12, runSpacing: 6, children: [
            for (final p in postes)
              Row(mainAxisSize: MainAxisSize.min, children: [
                Container(
                    width: 10,
                    height: 10,
                    decoration: BoxDecoration(color: couleursPostes[p['code']] ?? Colors.grey, shape: BoxShape.circle)),
                const SizedBox(width: 4),
                Text(p['libelle'].toString(), style: Theme.of(context).textTheme.bodySmall),
              ]),
          ]),
        ]),
      ),
    );
  }

  Widget _tableau(List<Map<String, dynamic>> postes, Map<String, dynamic> d) {
    final style = Theme.of(context).textTheme.bodySmall;
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(children: [
          Row(children: [
            Expanded(child: Text(t('Poste'), style: style)),
            SizedBox(width: 90, child: Text(t('Montant'), style: style, textAlign: TextAlign.right)),
            SizedBox(width: 92, child: Text('€/${_unites.symboleDistance}', style: style, textAlign: TextAlign.right)),
            SizedBox(width: 52, child: Text(t('Part'), style: style, textAlign: TextAlign.right)),
          ]),
          const Divider(),
          for (final p in postes)
            Padding(
              padding: const EdgeInsets.symmetric(vertical: 4),
              child: Row(children: [
                Container(
                    width: 10,
                    height: 10,
                    decoration: BoxDecoration(color: couleursPostes[p['code']] ?? Colors.grey, shape: BoxShape.circle)),
                const SizedBox(width: 8),
                Expanded(child: Text(p['libelle'].toString())),
                SizedBox(width: 90, child: Text(euros(p['montant']), textAlign: TextAlign.right)),
                SizedBox(
                    width: 92,
                    child: Text(_parDistance(p['par_km']).replaceAll(' €/${_unites.symboleDistance}', ''),
                        textAlign: TextAlign.right)),
                SizedBox(width: 52, child: Text('${nombre(p['part'], decimales: 1)} %', textAlign: TextAlign.right)),
              ]),
            ),
          const Divider(),
          Row(children: [
            Expanded(child: Text(t('Total'), style: const TextStyle(fontWeight: FontWeight.bold))),
            SizedBox(width: 90, child: Text(euros(d['total']), textAlign: TextAlign.right, style: const TextStyle(fontWeight: FontWeight.bold))),
            SizedBox(
                width: 92,
                child: Text(_parDistance(d['cout_km']).replaceAll(' €/${_unites.symboleDistance}', ''),
                    textAlign: TextAlign.right, style: const TextStyle(fontWeight: FontWeight.bold))),
            const SizedBox(width: 52, child: Text('100 %', textAlign: TextAlign.right)),
          ]),
        ]),
      ),
    );
  }
}
