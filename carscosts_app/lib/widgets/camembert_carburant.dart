import 'package:fl_chart/fl_chart.dart';
import 'package:intl/intl.dart';
import 'package:material_ui/material_ui.dart';

import '../l10n/langue.dart';
import '../l10n/unites.dart';
import 'format.dart';

/// Pleins / recharges : camembert du coût ou de la quantité, découpé par mois (année choisie),
/// par année, ou sur tout l'historique (une part par mois) — comme les camemberts de dBSolution.
class CamembertCarburant extends StatefulWidget {
  const CamembertCarburant({super.key, required this.elements, required this.unites, this.recharges = false});

  final List<Map<String, dynamic>> elements;
  final Unites unites;
  final bool recharges;

  @override
  State<CamembertCarburant> createState() => _CamembertCarburantState();
}

enum _Decoupe { mois, annees, tout }

class _CamembertCarburantState extends State<CamembertCarburant> {
  _Decoupe _decoupe = _Decoupe.mois;
  bool _quantite = false;
  int? _annee;

  static const _palette = [
    Color(0xFF2563EB), Color(0xFFF59E0B), Color(0xFF10B981), Color(0xFFEF4444), Color(0xFF8B5CF6), Color(0xFF06B6D4),
    Color(0xFFF97316), Color(0xFF84CC16), Color(0xFFEC4899), Color(0xFF64748B), Color(0xFF14B8A6), Color(0xFFA855F7),
  ];

  static String _maj(String s) => s.isEmpty ? s : s[0].toUpperCase() + s.substring(1);

  /// Éléments datés : (date, montant, quantité dans l'unité affichée)
  List<(DateTime, double, double)> get _lignes => [
        for (final e in widget.elements)
          if (DateTime.tryParse('${e['date']}') case final d?)
            (
              d,
              enDouble(e['montant']) ?? 0,
              widget.unites.depuisQuantite(enDouble(e['quantite']) ?? 0, widget.recharges ? 'electricite' : '${e['carburant']}'),
            ),
      ];

  /// Une seule unité de quantité (L / gal, kWh ou kg) : sinon la somme des quantités n'a pas de sens.
  String? get _symbole {
    if (widget.recharges) return 'kWh';
    final s = {for (final e in widget.elements) widget.unites.symboleQuantite('${e['carburant']}')};
    return s.length == 1 ? s.first : null;
  }

  @override
  Widget build(BuildContext context) {
    final lignes = _lignes;
    if (lignes.isEmpty) return const SizedBox.shrink();
    final symbole = _symbole;
    final quantite = _quantite && symbole != null;
    final annees = {for (final l in lignes) l.$1.year}.toList()..sort((a, b) => b.compareTo(a));
    final annee = annees.contains(_annee) ? _annee! : annees.first;

    // Regroupement : clé triable → (libellé, valeur)
    final parts = <int, (String, double)>{};
    for (final (d, montant, q) in lignes) {
      if (_decoupe == _Decoupe.mois && d.year != annee) continue;
      final (cle, libelle) = switch (_decoupe) {
        _Decoupe.mois => (d.month, _maj(DateFormat.MMMM(localeIntl).format(d))),
        _Decoupe.annees => (d.year, '${d.year}'),
        _Decoupe.tout => (d.year * 100 + d.month, _maj(DateFormat.yMMM(localeIntl).format(d))),
      };
      final avant = parts[cle]?.$2 ?? 0;
      parts[cle] = (libelle, avant + (quantite ? q : montant));
    }
    final cles = parts.keys.toList()..sort();
    final total = parts.values.fold<double>(0, (s, p) => s + p.$2);
    String valeur(double v) => quantite ? '${nombre(v)} $symbole' : euros(v);
    Color couleur(int i) => _palette[i % _palette.length];

    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(t('Répartition'), style: Theme.of(context).textTheme.titleSmall),
      const SizedBox(height: 8),
      SegmentedButton<_Decoupe>(
        showSelectedIcon: false,
        segments: [
          ButtonSegment(value: _Decoupe.mois, label: Text(t('Par mois'))),
          ButtonSegment(value: _Decoupe.annees, label: Text(t('Années'))),
          ButtonSegment(value: _Decoupe.tout, label: Text(t('Tout'))),
        ],
        selected: {_decoupe},
        onSelectionChanged: (s) => setState(() => _decoupe = s.first),
      ),
      const SizedBox(height: 8),
      Wrap(spacing: 8, runSpacing: 4, crossAxisAlignment: WrapCrossAlignment.center, children: [
        if (_decoupe == _Decoupe.mois)
          DropdownButton<int>(
            value: annee,
            items: [for (final a in annees) DropdownMenuItem(value: a, child: Text('$a'))],
            onChanged: (a) => setState(() => _annee = a),
          ),
        ChoiceChip(label: Text(t('Montant')), selected: !quantite, onSelected: (_) => setState(() => _quantite = false)),
        if (symbole != null)
          ChoiceChip(
              label: Text('${t('Quantité')} ($symbole)'),
              selected: quantite,
              onSelected: (_) => setState(() => _quantite = true)),
      ]),
      if (total <= 0)
        Padding(padding: const EdgeInsets.symmetric(vertical: 16), child: Text(t('Aucune donnée')))
      else ...[
        SizedBox(
          height: 180,
          child: PieChart(PieChartData(
            sectionsSpace: 2,
            centerSpaceRadius: 40,
            sections: [
              for (var i = 0; i < cles.length; i++)
                PieChartSectionData(
                  value: parts[cles[i]]!.$2,
                  color: couleur(i),
                  radius: 46,
                  title: parts[cles[i]]!.$2 * 100 / total >= 7 ? '${(parts[cles[i]]!.$2 * 100 / total).round()} %' : '',
                  titleStyle: const TextStyle(fontSize: 11, fontWeight: FontWeight.bold, color: Colors.white),
                ),
            ],
          )),
        ),
        const SizedBox(height: 8),
        for (var i = 0; i < cles.length; i++)
          Padding(
            padding: const EdgeInsets.symmetric(vertical: 2),
            child: Row(children: [
              Container(width: 10, height: 10, decoration: BoxDecoration(color: couleur(i), shape: BoxShape.circle)),
              const SizedBox(width: 8),
              Expanded(child: Text(parts[cles[i]]!.$1)),
              Text(valeur(parts[cles[i]]!.$2), style: const TextStyle(fontWeight: FontWeight.bold)),
              SizedBox(
                width: 48,
                child: Text('${(parts[cles[i]]!.$2 * 100 / total).round()} %',
                    textAlign: TextAlign.right, style: Theme.of(context).textTheme.bodySmall),
              ),
            ]),
          ),
        const Divider(),
        Row(children: [
          Expanded(child: Text(t('Total'), style: const TextStyle(fontWeight: FontWeight.bold))),
          Text(valeur(total), style: const TextStyle(fontWeight: FontWeight.bold)),
          const SizedBox(width: 48),
        ]),
      ],
    ]);
  }
}
