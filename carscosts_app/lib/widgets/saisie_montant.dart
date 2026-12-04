import 'package:flutter/services.dart';

import '../l10n/langue.dart';
import 'format.dart';

/// Séparateur décimal affiché pendant la saisie (point en anglais, virgule sinon)
String get separateurDecimal => Langue.courante == 'en' ? '.' : ',';

/// Montant du serveur → texte à deux décimales (96.19 → « 96,19 »), vide si absent
String texteMontant(dynamic v) {
  final d = enDouble(v);
  return d == null ? '' : d.toStringAsFixed(2).replaceAll('.', separateurDecimal);
}

/// Champs en euros qui gardent plus de deux décimales (prix du litre, du km…)
const _sansSaisieMontant = {'prix_energie', 'prix_km_supplementaire'};

/// Formateur à appliquer à un champ : saisie « caisse enregistreuse » pour les montants en €
List<TextInputFormatter>? formateursMontant(String nom, String? suffixe) =>
    suffixe == '€' && !_sansSaisieMontant.contains(nom) ? const [SaisieMontant()] : null;

/// Saisie d'un montant façon caisse enregistreuse : les chiffres entrent par la droite,
/// les deux derniers sont les centimes. 9 → 0,09 · 96 → 0,96 · 961 → 9,61 · 9619 → 96,19.
/// Effacer retire le dernier chiffre.
class SaisieMontant extends TextInputFormatter {
  const SaisieMontant({this.maxChiffres = 10});

  final int maxChiffres;

  @override
  TextEditingValue formatEditUpdate(TextEditingValue ancien, TextEditingValue nouveau) {
    final chiffres = nouveau.text.replaceAll(RegExp(r'[^0-9]'), '').replaceFirst(RegExp(r'^0+'), '');
    if (chiffres.length > maxChiffres) return ancien;
    if (chiffres.isEmpty) return const TextEditingValue(text: '', selection: TextSelection.collapsed(offset: 0));
    final p = chiffres.padLeft(3, '0');
    final texte = '${p.substring(0, p.length - 2)}$separateurDecimal${p.substring(p.length - 2)}';
    return TextEditingValue(text: texte, selection: TextSelection.collapsed(offset: texte.length));
  }
}
