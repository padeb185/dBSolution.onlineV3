import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';

import '../l10n/langue.dart';
import '../modeles/pays.dart';
import '../modeles/plaques_regions.dart';

/// Style d'une plaque : code sur la bande, fond, texte, bordure, étoiles UE.
/// Mêmes couleurs que dBSolution (parking/models.py STYLES_PLAQUE, components/plaque.html).
class StylePlaque {
  const StylePlaque(this.nom, this.code, this.fond, this.texte, this.bordure, {this.etoiles = true});

  final String nom;
  final String code;
  final Color fond;
  final Color texte;
  final Color bordure;
  final bool etoiles;

  bool get suisse => code == 'CH';
  bool get bande => code.isNotEmpty && !suisse;
}

const _blanc = Color(0xFFFFFFFF);
const _noir = Color(0xFF000000);
const _rouge = Color(0xFFC8102E);

/// Pays dont la plaque a un style propre (code ISO enregistré par l'API).
/// Les autres pays (liste complète : modeles/pays.dart) reçoivent la plaque par défaut.
const stylesPlaque = <String, StylePlaque>{
  'BE': StylePlaque('Belgique', 'B', _blanc, Color(0xFF8B0000), Color(0xFF8B0000)),
  'LU': StylePlaque('Luxembourg', 'L', Color(0xFFFFEB3B), _noir, _noir),
  'NL': StylePlaque('Pays-Bas', 'NL', Color(0xFFF7C600), _noir, _noir),
  'FR': StylePlaque('France', 'F', _blanc, _noir, _noir),
  'DE': StylePlaque('Allemagne', 'D', _blanc, _noir, _noir),
  'AT': StylePlaque('Autriche', 'A', _blanc, _noir, _rouge),
  'IE': StylePlaque('Irlande', 'IRL', _blanc, _noir, _noir),
  'IT': StylePlaque('Italie', 'I', _blanc, _noir, _noir),
  'ES': StylePlaque('Espagne', 'E', _blanc, _noir, _noir),
  'PT': StylePlaque('Portugal', 'P', _blanc, _noir, _noir),
  'GR': StylePlaque('Grèce', 'GR', _blanc, _noir, _noir),
  'CY': StylePlaque('Chypre', 'CY', _blanc, _noir, _noir),
  'MT': StylePlaque('Malte', 'M', _blanc, _noir, _noir),
  'DK': StylePlaque('Danemark', 'DK', _blanc, _noir, _rouge),
  'SE': StylePlaque('Suède', 'S', _blanc, _noir, _noir),
  'FI': StylePlaque('Finlande', 'FIN', _blanc, _noir, _noir),
  'EE': StylePlaque('Estonie', 'EST', _blanc, _noir, _noir),
  'LV': StylePlaque('Lettonie', 'LV', _blanc, _noir, _noir),
  'LT': StylePlaque('Lituanie', 'LT', _blanc, _noir, _noir),
  'PL': StylePlaque('Pologne', 'PL', _blanc, _noir, _noir),
  'CZ': StylePlaque('Tchéquie', 'CZ', _blanc, _noir, _noir),
  'SK': StylePlaque('Slovaquie', 'SK', _blanc, _noir, _noir),
  'HU': StylePlaque('Hongrie', 'H', _blanc, _noir, _noir),
  'SI': StylePlaque('Slovénie', 'SLO', _blanc, _noir, Color(0xFF00843D)),
  'HR': StylePlaque('Croatie', 'HR', _blanc, _noir, _noir),
  'RO': StylePlaque('Roumanie', 'RO', _blanc, _noir, _noir),
  'BG': StylePlaque('Bulgarie', 'BG', _blanc, _noir, _noir),
  'GB': StylePlaque('Royaume-Uni', 'UK', _blanc, _noir, _noir, etoiles: false),
  'NO': StylePlaque('Norvège', 'N', _blanc, _noir, _noir, etoiles: false),
  'CH': StylePlaque('Suisse', 'CH', _blanc, _noir, _noir, etoiles: false),
};

/// Plaque par défaut (pays sans style propre) : fond blanc, texte et bordure noirs,
/// bande gris foncé avec le code ISO du pays.
const _grisBande = Color(0xFF374151);

StylePlaque stylePlaque(String? pays) {
  final code = (pays ?? '').toUpperCase();
  return stylesPlaque[code] ?? StylePlaque(paysImmatriculation[code] ?? code, code, _blanc, _noir, _noir, etoiles: false);
}

/// Plaque d'immatriculation dessinée comme dans dBSolution : bande bleue UE (étoiles + code pays)
/// ou écusson suisse, fond, couleur du texte et bordure propres au pays.
/// Nombre de caractères réservés sur la plaque (les numéros plus courts sont centrés)
const caracteresPlaque = 9;

double _largeurTexte(String texte, TextStyle style, TextScaler echelle) {
  final tp = TextPainter(
      text: TextSpan(text: texte, style: style), textDirection: TextDirection.ltr, maxLines: 1, textScaler: echelle)
    ..layout();
  return tp.width.ceilToDouble();
}

/// Plaques comme dans dBSolution (theme/templates/components/plaque*.html) :
///  • Union européenne : bande bleue (étoiles + code) ; Italie : bande bleue aussi à droite ;
///  • France : bandes bleu clair à gauche et à droite, numéro du département ([region]) à droite ;
///  • Royaume-Uni : Union Jack au-dessus de « UK » ; Suisse : écusson ; Norvège : bande sans étoiles ;
///  • Monaco : caractères bleus, écu losangé + « MC », « PRINCIPAUTE DE MONACO » sous le numéro ;
///  • États-Unis, Canada, Mexique : plaque 2:1 avec le nom de l'État / de la province en haut et la
///    devise (ou le comté) en bas ([region] : code de l'État / de la province, [comte] : comté américain).
class Plaque extends StatelessWidget {
  const Plaque({super.key, required this.numero, this.pays, this.hauteur = 28, this.region, this.comte});

  final String numero;
  final String? pays;
  final double hauteur;
  final String? region;
  final String? comte;

  @override
  Widget build(BuildContext context) {
    final code = (pays ?? '').toUpperCase();
    if (code == 'MC') return _PlaqueMonaco(numero: numero, hauteur: hauteur);
    if (regionsPlaque.containsKey(code)) {
      return _PlaqueAmerique(numero: numero, pays: code, region: region, comte: comte, hauteur: hauteur);
    }
    final s = stylePlaque(pays);
    final defaut = !stylesPlaque.containsKey((pays ?? '').toUpperCase());
    final h = hauteur;
    final texte = numero.toUpperCase();
    final echelle = MediaQuery.textScalerOf(context);
    final style = TextStyle(
      color: s.texte,
      fontWeight: FontWeight.w700,
      fontSize: h * 0.58,
      letterSpacing: h * 0.02,
      height: 1,
      fontFamily: 'Arial',
      fontFamilyFallback: const ['Helvetica', 'Roboto'],
    );
    return Semantics(
      label: t('Plaque {pays} {numero}', {'pays': paysImmatriculation[(pays ?? '').toUpperCase()] ?? s.nom, 'numero': numero}),
      child: Container(
        height: h,
        decoration: BoxDecoration(
          color: s.fond,
          border: Border.all(color: s.bordure, width: math.max(1, h * 0.06)),
          borderRadius: BorderRadius.circular(h * 0.12),
          boxShadow: const [BoxShadow(color: Color(0x40000000), blurRadius: 2, offset: Offset(0, 1))],
        ),
        clipBehavior: Clip.antiAlias,
        child: Row(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          if (code == 'GB')
            Container(
              width: h * 0.62,
              decoration: const BoxDecoration(
                  color: _blanc, border: Border(right: BorderSide(color: Color(0xFFD1D5DB)))),
              child: Column(mainAxisAlignment: MainAxisAlignment.center, children: [
                SizedBox(width: h * 0.46, height: h * 0.28, child: const CustomPaint(painter: _UnionJack())),
                SizedBox(height: h * 0.04),
                Text('UK', style: TextStyle(color: _noir, fontWeight: FontWeight.bold, fontSize: h * 0.25, height: 1)),
              ]),
            )
          else if (s.bande)
            Container(
              // France : bande 15 % plus étroite
              width: code == 'FR' ? h * 0.527 : h * 0.62,
              color: defaut ? _grisBande : (code == 'FR' ? bleuFrance : const Color(0xFF003399)),
              child: Column(mainAxisAlignment: MainAxisAlignment.center, children: [
                if (s.etoiles) SizedBox.square(dimension: h * 0.4, child: const CustomPaint(painter: _EtoilesUe())),
                SizedBox(height: h * 0.02),
                Text(s.code,
                    style: TextStyle(
                        color: _blanc, fontWeight: FontWeight.bold, fontSize: h * 0.27, height: 1)),
              ]),
            )
          else if (s.suisse)
            SizedBox(
              width: h * 0.62,
              child: Center(
                child: SizedBox(width: h * 0.45, height: h * 0.53, child: const CustomPaint(painter: _EcussonSuisse())),
              ),
            ),
          Padding(
            padding: EdgeInsets.symmetric(horizontal: h * 0.2),
            // Largeur fixe de 9 caractères (même plaque pour tous les numéros), numéro centré ;
            // un numéro plus long élargit la plaque.
            child: SizedBox(
              width: math.max(_largeurTexte('H' * caracteresPlaque, style, echelle), _largeurTexte(texte, style, echelle)),
              child: Center(child: Text(texte, maxLines: 1, softWrap: false, textAlign: TextAlign.center, style: style)),
            ),
          ),
          // Italie : bande bleue à droite (année et province facultatives, non reproduites)
          if (code == 'IT') Container(width: h * 0.32, color: const Color(0xFF003399)),
          // France : bande bleue à droite, logo régional (non reproduit) et numéro du département
          if (code == 'FR')
            Container(
              width: h * 0.527,
              color: bleuFrance,
              alignment: Alignment.bottomCenter,
              padding: EdgeInsets.only(bottom: h * 0.08),
              child: Text((region ?? '').toUpperCase(),
                  style: TextStyle(
                      color: _blanc,
                      fontWeight: FontWeight.bold,
                      fontSize: (region ?? '').length < 3 ? h * 0.27 : h * 0.22,
                      height: 1)),
            ),
        ]),
      ),
    );
  }
}

/// Cercle de 12 étoiles jaunes (rendues en points, comme dans dBSolution).
class _EtoilesUe extends CustomPainter {
  const _EtoilesUe();

  @override
  void paint(Canvas canvas, Size taille) {
    final p = Paint()..color = const Color(0xFFFFDD00);
    final c = taille.center(Offset.zero);
    final r = taille.width * 0.35;
    for (var i = 0; i < 12; i++) {
      final a = -math.pi / 2 + i * math.pi / 6;
      canvas.drawCircle(c + Offset(math.cos(a) * r, math.sin(a) * r), taille.width * 0.065, p);
    }
  }

  @override
  bool shouldRepaint(covariant CustomPainter ancien) => false;
}

/// Écusson rouge à croix blanche (plaques suisses).
class _EcussonSuisse extends CustomPainter {
  const _EcussonSuisse();

  @override
  void paint(Canvas canvas, Size t) {
    final sx = t.width / 32, sy = t.height / 38;
    final ecusson = Path()
      ..moveTo(2 * sx, 2 * sy)
      ..lineTo(30 * sx, 2 * sy)
      ..lineTo(30 * sx, 17 * sy)
      ..cubicTo(30 * sx, 27 * sy, 23 * sx, 33 * sy, 16 * sx, 36 * sy)
      ..cubicTo(9 * sx, 33 * sy, 2 * sx, 27 * sy, 2 * sx, 17 * sy)
      ..close();
    canvas.drawPath(ecusson, Paint()..color = const Color(0xFFDA291C));
    final blanc = Paint()..color = _blanc;
    canvas.drawRect(Rect.fromLTWH(13.25 * sx, 8 * sy, 5.5 * sx, 18 * sy), blanc);
    canvas.drawRect(Rect.fromLTWH(7 * sx, 14.25 * sy, 18 * sx, 5.5 * sy), blanc);
  }

  @override
  bool shouldRepaint(covariant CustomPainter ancien) => false;
}


/// Union Jack (plaques du Royaume-Uni, identifiant « UK » depuis 2021).
class _UnionJack extends CustomPainter {
  const _UnionJack();

  @override
  void paint(Canvas canvas, Size t) {
    canvas.save();
    canvas.scale(t.width / 30, t.height / 18);
    canvas.drawRect(const Rect.fromLTWH(0, 0, 30, 18), Paint()..color = const Color(0xFF012169));
    Paint trait(Color c, double l) => Paint()
      ..color = c
      ..strokeWidth = l
      ..style = PaintingStyle.stroke;
    for (final (c, l) in [(_blanc, 3.6), (_rouge, 1.2)]) {
      canvas.drawLine(Offset.zero, const Offset(30, 18), trait(c, l));
      canvas.drawLine(const Offset(30, 0), const Offset(0, 18), trait(c, l));
    }
    for (final (c, l) in [(_blanc, 6.0), (_rouge, 3.6)]) {
      canvas.drawLine(const Offset(15, 0), const Offset(15, 18), trait(c, l));
      canvas.drawLine(const Offset(0, 9), const Offset(30, 9), trait(c, l));
    }
    canvas.restore();
  }

  @override
  bool shouldRepaint(covariant CustomPainter ancien) => false;
}

/// Plaque de Monaco : caractères bleus sur fond blanc, écu losangé rouge et blanc + « MC » à gauche,
/// « PRINCIPAUTE DE MONACO » sous le numéro.
class _PlaqueMonaco extends StatelessWidget {
  const _PlaqueMonaco({required this.numero, required this.hauteur});

  final String numero;
  final double hauteur;

  static const _bleu = Color(0xFF1F4FA3);

  @override
  Widget build(BuildContext context) {
    final h = hauteur * 1.15;
    return Semantics(
      label: t('Plaque {pays} {numero}', {'pays': 'Monaco', 'numero': numero}),
      child: Container(
        height: h,
        constraints: BoxConstraints(minWidth: h * 3),
        decoration: BoxDecoration(
          color: _blanc,
          border: Border.all(color: _bleu, width: math.max(1, h * 0.05)),
          borderRadius: BorderRadius.circular(h * 0.11),
          boxShadow: const [BoxShadow(color: Color(0x40000000), blurRadius: 2, offset: Offset(0, 1))],
        ),
        clipBehavior: Clip.antiAlias,
        padding: EdgeInsets.symmetric(horizontal: h * 0.08),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          Column(mainAxisAlignment: MainAxisAlignment.center, children: [
            SizedBox(width: h * 0.4, height: h * 0.48, child: const CustomPaint(painter: _EcuMonaco())),
            Text('MC', style: TextStyle(color: _bleu, fontWeight: FontWeight.bold, fontSize: h * 0.19, height: 1)),
          ]),
          SizedBox(width: h * 0.12),
          Column(mainAxisAlignment: MainAxisAlignment.center, mainAxisSize: MainAxisSize.min, children: [
            Text(numero.toUpperCase(),
                maxLines: 1,
                style: TextStyle(
                    color: _bleu, fontWeight: FontWeight.w700, fontSize: h * 0.5, height: 1, letterSpacing: h * 0.04)),
            SizedBox(height: h * 0.02),
            Text('PRINCIPAUTE DE MONACO',
                maxLines: 1, style: TextStyle(color: _bleu, fontSize: h * 0.13, height: 1, letterSpacing: h * 0.01)),
          ]),
          SizedBox(width: h * 0.1),
        ]),
      ),
    );
  }
}

/// Écu losangé rouge et blanc des Grimaldi.
class _EcuMonaco extends CustomPainter {
  const _EcuMonaco();

  @override
  void paint(Canvas canvas, Size t) {
    canvas.save();
    canvas.scale(t.width / 20, t.height / 24);
    final ecu = Path()
      ..moveTo(1, 1)
      ..lineTo(19, 1)
      ..lineTo(19, 11)
      ..cubicTo(19, 17, 15, 21, 10, 23)
      ..cubicTo(5, 21, 1, 17, 1, 11)
      ..close();
    canvas.drawPath(ecu, Paint()..color = _blanc);
    final rouge = Paint()..color = _rouge;
    canvas.save();
    canvas.clipPath(ecu);
    for (final (x, y) in [(4.0, 1.0), (10.0, 1.0), (16.0, 1.0), (7.0, 11.0), (13.0, 11.0)]) {
      canvas.drawPath(
          Path()
            ..moveTo(x, y)
            ..lineTo(x + 3, y + 5)
            ..lineTo(x, y + 10)
            ..lineTo(x - 3, y + 5)
            ..close(),
          rouge);
    }
    canvas.restore();
    canvas.drawPath(
        ecu,
        Paint()
          ..color = _rouge
          ..style = PaintingStyle.stroke
          ..strokeWidth = 1);
    canvas.restore();
  }

  @override
  bool shouldRepaint(covariant CustomPainter ancien) => false;
}

/// Bas d'une plaque américaine : comté (si l'État l'imprime sur la plaque) ou devise.
String basPlaqueAmerique(String pays, String? region, String? comte) {
  final s = regionsPlaque[pays]?[region ?? ''];
  if (s == null) return '';
  final c = (comte ?? '').trim();
  if (c.isNotEmpty && s.comte) {
    return c.endsWith(' County') ? '${c.substring(0, c.length - 7).toUpperCase()} COUNTY' : c.toUpperCase();
  }
  return s.bas;
}

/// Plaque nord-américaine (format 2:1) : nom de l'État / de la province en haut, numéro, devise ou comté.
class _PlaqueAmerique extends StatelessWidget {
  const _PlaqueAmerique(
      {required this.numero, required this.pays, required this.hauteur, this.region, this.comte});

  final String numero;
  final String pays;
  final String? region;
  final String? comte;
  final double hauteur;

  @override
  Widget build(BuildContext context) {
    final s = regionsPlaque[pays]?[region ?? ''];
    final defaut = switch (pays) { 'CA' => 'CANADA', 'MX' => 'MÉXICO', _ => 'USA' };
    final nom = s?.nom ?? defaut;
    final fond = s?.fond ?? _blanc;
    final texte = s?.texte ?? (pays == 'MX' ? _noir : const Color(0xFF1B3F8B));
    final bas = basPlaqueAmerique(pays, region, comte);
    final h = hauteur * 1.6;
    TextStyle style(double taille, {bool gras = false}) =>
        TextStyle(color: texte, fontSize: taille, height: 1, fontWeight: gras ? FontWeight.w700 : FontWeight.w400);
    return Semantics(
      label: t('Plaque {pays} {numero}', {'pays': nom, 'numero': numero}),
      child: Container(
        height: h,
        width: h * 2,
        decoration: BoxDecoration(
          color: fond,
          border: Border.all(color: texte, width: math.max(1, h * 0.035)),
          borderRadius: BorderRadius.circular(h * 0.09),
          boxShadow: const [BoxShadow(color: Color(0x40000000), blurRadius: 2, offset: Offset(0, 1))],
        ),
        clipBehavior: Clip.antiAlias,
        padding: EdgeInsets.symmetric(horizontal: h * 0.06, vertical: h * 0.04),
        child: Column(children: [
          Text(nom.toUpperCase(),
              maxLines: 1, overflow: TextOverflow.ellipsis, style: style(h * 0.15, gras: true).copyWith(letterSpacing: h * 0.008)),
          Expanded(
            child: Center(
              child: FittedBox(
                fit: BoxFit.scaleDown,
                child: Text(numero.toUpperCase(), maxLines: 1, style: style(h * 0.42, gras: true).copyWith(letterSpacing: h * 0.01)),
              ),
            ),
          ),
          SizedBox(
            height: h * 0.13,
            child: Text(bas.toUpperCase(), maxLines: 1, overflow: TextOverflow.ellipsis, style: style(h * 0.11)),
          ),
        ]),
      ),
    );
  }
}
