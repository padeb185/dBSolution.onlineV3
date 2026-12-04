import 'dart:math' as math;

import 'package:fl_chart/fl_chart.dart';
import 'package:material_ui/material_ui.dart';

import 'format.dart';

/// Graduations de l'axe des valeurs (Y) des graphiques : pas « rond » (1, 2, 2,5, 5 × 10ⁿ) pour environ
/// [nombre] graduations, maximum de l'axe aligné sur une graduation ; la valeur du haut de l'axe est
/// toujours affichée et la graduation qu'elle recouvrirait juste en dessous est supprimée.
class Graduation {
  Graduation._(this.pas, this.max);

  factory Graduation(double valeurMax, {int nombre = 4}) {
    if (valeurMax <= 0 || valeurMax.isNaN) return Graduation._(1, 1);
    final brut = valeurMax / nombre;
    final p = math.pow(10, (math.log(brut) / math.ln10).floor()).toDouble();
    final f = brut / p;
    final pas = (f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10) * p;
    return Graduation._(pas, (valeurMax / pas).ceil() * pas);
  }

  final double pas;
  final double max;

  /// Étiquette compacte : 12 500 → « 12,5 k » (largeur limitée, pas de chevauchement horizontal)
  String etiquette(double v) {
    if (v.abs() >= 10000) return '${nombre(v / 1000, decimales: v % 1000 == 0 ? 0 : 1)} k';
    return nombre(v, decimales: pas < 1 ? (pas < 0.1 ? 2 : 1) : 0);
  }

  SideTitles titres({double reservedSize = 44, double taille = 9}) => SideTitles(
        showTitles: true,
        reservedSize: reservedSize,
        interval: pas,
        getTitlesWidget: (v, meta) {
          // La dernière valeur (haut de l'axe) est toujours affichée ; une graduation trop proche en dessous
          // (moins de 3/4 de pas) serait recouverte : elle est supprimée.
          final haut = (v - meta.max).abs() < 1e-9;
          final r = v / pas;
          final graduation = (r - r.roundToDouble()).abs() <= 1e-6;
          if (!haut && (!graduation || meta.max - v < pas * 0.75)) return const SizedBox.shrink();
          return Padding(
            padding: const EdgeInsets.only(right: 4),
            child: Text(etiquette(v), style: TextStyle(fontSize: taille), textAlign: TextAlign.right),
          );
        },
      );

  FlGridData get grille => FlGridData(show: true, drawVerticalLine: false, horizontalInterval: pas);
}
