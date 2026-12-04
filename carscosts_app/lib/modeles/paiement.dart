// Contrôle des moyens de paiement, mêmes règles que le serveur (core/paiement.py) :
// cartes bancaires et carburant (réseau, longueur, clé de Luhn), comptes bancaires (IBAN ; États-Unis :
// routing ABA + compte ; Canada : transit + institution + compte ; Mexique : CLABE ; Argentine : CBU / CVU ;
// Chine : compte de 8 à 34 chiffres ; autres pays sans IBAN : code pays + compte), BIC.
// Le numéro complet d'une carte est contrôlé sur l'appareil et n'est jamais envoyé : seuls les 4 derniers
// chiffres et le réseau partent au serveur.

import '../l10n/langue.dart';
import 'pays.dart';

// ------------------------------------------------------------------ Cartes
class Reseau {
  const Reseau(this.code, this.libelle, this.motifs, this.longueurs);
  final String code;
  final String libelle;
  final List<String> motifs;
  final List<int> longueurs;
}

List<int> _de(int a, int b) => [for (var i = a; i <= b; i++) i];

/// Du plus précis au plus général (ISO/IEC 7812 ; plages IIN des réseaux)
final reseauxCartes = <Reseau>[
  Reseau('mir', 'Mir', ['2200-2204'], _de(16, 19)),
  const Reseau('borica', 'BORICA', ['2205'], [16]),
  const Reseau('mastercard', 'Mastercard', ['2221-2720', '51-55'], [16]),
  const Reseau('amex', 'American Express', ['34', '37'], [15]),
  Reseau('jcb', 'JCB', ['3528-3589'], _de(16, 19)),
  Reseau('diners', 'Diners Club', ['36', '300-305', '38-39'], _de(14, 19)),
  const Reseau('tunion', 'China T-Union', ['31'], [19]),
  const Reseau('uatp', 'UATP', ['1'], [15]),
  const Reseau('dankort', 'Dankort', ['5019'], [16]),
  const Reseau('verve', 'Verve', ['506099-506198', '507865-507964', '650002-650027'], [16, 18, 19]),
  Reseau('maestro', 'Maestro', ['5018', '5020', '5038', '5893', '6304', '6759', '6761-6763'], _de(12, 19)),
  const Reseau('rupay', 'RuPay', ['508', '6521-6522', '60', '81', '82'], [16]),
  Reseau('unionpay', 'UnionPay', ['62'], _de(16, 19)),
  Reseau('discover', 'Discover', ['6011', '644-649', '65'], _de(16, 19)),
  const Reseau('troy', 'Troy', ['9792'], [16]),
  const Reseau('humo', 'Humo', ['9860'], [16]),
  const Reseau('uzcard', 'Uzcard', ['8600', '5614'], [16]),
  const Reseau('visa', 'Visa', ['4'], [13, 16, 19]),
];

/// Libellé d'un code réseau enregistré (visa → Visa, carburant → Carte carburant)
String libelleReseau(String? code) {
  if (code == null || code.isEmpty) return '';
  if (code == 'carburant') return t('Carte carburant');
  for (final r in reseauxCartes) {
    if (r.code == code) return r.libelle;
  }
  return '';
}

String chiffres(String? v) => (v ?? '').replaceAll(RegExp(r'\D'), '');

bool luhnValide(String numero) {
  final n = chiffres(numero);
  if (n.isEmpty) return false;
  var total = 0;
  for (var i = 0; i < n.length; i++) {
    var d = int.parse(n[n.length - 1 - i]);
    if (i.isOdd) {
      d *= 2;
      if (d > 9) d -= 9;
    }
    total += d;
  }
  return total % 10 == 0;
}

bool _correspond(String numero, String motif) {
  final p = motif.split('-');
  if (p.length == 2) {
    if (numero.length < p[0].length) return false;
    final tete = int.parse(numero.substring(0, p[0].length));
    return int.parse(p[0]) <= tete && tete <= int.parse(p[1]);
  }
  return numero.startsWith(motif);
}

/// Réseau d'après le préfixe ; carte commençant par 7 : carte carburant (industrie pétrolière, MII 7)
Reseau? reseauCarte(String numero) {
  final n = chiffres(numero);
  if (n.startsWith('7')) return Reseau('carburant', t('Carte carburant'), const ['7'], _de(16, 19));
  for (final r in reseauxCartes) {
    if (r.motifs.any((m) => _correspond(n, m))) return r;
  }
  return null;
}

String _plage(List<int> l) {
  if (l.length == 1) return '${l.first}';
  final suite = l.last - l.first == l.length - 1;
  return suite ? '${l.first}–${l.last}' : l.join(', ');
}

class AnalyseCarte {
  const AnalyseCarte(this.numero, this.reseau, this.erreur);
  final String numero;
  final Reseau? reseau;
  final String? erreur;
  bool get valide => erreur == null && numero.isNotEmpty;
  String get fin => numero.length >= 4 ? numero.substring(numero.length - 4) : numero;
}

AnalyseCarte analyserCarte(String saisie) {
  final n = chiffres(saisie);
  final r = reseauCarte(n);
  String? erreur;
  if (n.isEmpty) {
    erreur = t('Numéro de carte vide.');
  } else if (RegExp(r'[^\d\s-]').hasMatch(saisie)) {
    erreur = t('Un numéro de carte ne contient que des chiffres.');
  } else if (r != null && !r.longueurs.contains(n.length)) {
    erreur = t('Une carte {reseau} compte {attendu} chiffres ({saisi} saisis).',
        {'reseau': r.libelle, 'attendu': _plage(r.longueurs), 'saisi': n.length});
  } else if (r == null && (n.length < 12 || n.length > 19)) {
    erreur = t('Un numéro de carte compte 12 à 19 chiffres ({saisi} saisis).', {'saisi': n.length});
  } else if (!luhnValide(n)) {
    erreur = t('Numéro de carte incorrect (clé de Luhn) : vérifiez les chiffres saisis.');
  }
  return AnalyseCarte(n, r, erreur);
}

/// Numéro groupé par 4 pendant la saisie (Amex : 4-6-5)
String grouperCarte(String saisie) {
  final n = chiffres(saisie);
  final groupes = n.startsWith('34') || n.startsWith('37') ? [4, 6, 5] : [4, 4, 4, 4, 3];
  final parties = <String>[];
  var i = 0;
  for (final g in groupes) {
    if (i >= n.length) break;
    parties.add(n.substring(i, i + g > n.length ? n.length : i + g));
    i += g;
  }
  if (i < n.length) parties.add(n.substring(i));
  return parties.join(' ');
}

// ------------------------------------------------------------------ IBAN
/// Longueurs officielles (registre SWIFT ISO 13616) puis pays « IBAN partiel » (Afrique, Iran)
const longueursIban = <String, List<int>>{
  'AD': [24], 'AE': [23], 'AL': [28], 'AT': [20], 'AZ': [28], 'BA': [20], 'BE': [16], 'BG': [22], 'BH': [22],
  'BI': [16, 27], 'BR': [29], 'BY': [28], 'CH': [21], 'CR': [22], 'CY': [28], 'CZ': [24], 'DE': [22], 'DJ': [27],
  'DK': [18], 'DO': [28], 'EE': [20], 'EG': [29], 'ES': [24], 'FI': [18], 'FK': [18], 'FO': [18], 'FR': [27],
  'GB': [22], 'GE': [22], 'GI': [23], 'GL': [18], 'GR': [27], 'GT': [28], 'HN': [28], 'HR': [21], 'HU': [28],
  'IE': [22], 'IL': [23], 'IQ': [23], 'IS': [26], 'IT': [27], 'JO': [30], 'KW': [30], 'KZ': [20], 'LB': [28],
  'LC': [32], 'LI': [21], 'LT': [20], 'LU': [20], 'LV': [21], 'LY': [25], 'MC': [27], 'MD': [24], 'ME': [22],
  'MK': [19], 'MN': [20], 'MR': [27], 'MT': [31], 'MU': [30], 'NI': [28], 'NL': [18], 'NO': [15], 'OM': [23],
  'PK': [24], 'PL': [28], 'PS': [29], 'PT': [25], 'QA': [29], 'RO': [24], 'RS': [22], 'RU': [33], 'SA': [24],
  'SC': [31], 'SD': [18], 'SE': [24], 'SI': [19], 'SK': [24], 'SM': [27], 'SO': [23], 'ST': [25], 'SV': [28],
  'TL': [23], 'TN': [24], 'TR': [26], 'UA': [29], 'VA': [22], 'VG': [24], 'XK': [20], 'YE': [30],
  'AO': [25], 'BF': [28], 'BJ': [28], 'CF': [27], 'CG': [27], 'CI': [28], 'CM': [27], 'CV': [25], 'DZ': [24, 26],
  'GA': [27], 'GQ': [27], 'GW': [25], 'IR': [26], 'KM': [27], 'MA': [28], 'MG': [27], 'ML': [28], 'MZ': [25],
  'NE': [28], 'SN': [28], 'TD': [27], 'TG': [28],
};

String _compact(String? v) => (v ?? '').replaceAll(RegExp(r'[^A-Za-z0-9]'), '').toUpperCase();

bool cleMod97Valide(String iban) {
  final v = _compact(iban);
  if (v.length < 5) return false;
  final deplace = v.substring(4) + v.substring(0, 4);
  var reste = 0;
  for (final c in deplace.codeUnits) {
    if (c >= 48 && c <= 57) {
      reste = (reste * 10 + (c - 48)) % 97;
    } else if (c >= 65 && c <= 90) {
      reste = (reste * 100 + (c - 55)) % 97;
    } else {
      return false;
    }
  }
  return reste == 1;
}

String? erreurIban(String valeur) {
  final v = _compact(valeur);
  if (v.isEmpty) return null;
  if (!RegExp(r'^[A-Z]{2}[0-9]{2}[A-Z0-9]+$').hasMatch(v)) {
    return t('L\'IBAN doit commencer par le code pays (2 lettres) suivi de 2 chiffres de contrôle.');
  }
  final attendu = longueursIban[v.substring(0, 2)];
  if (attendu != null && !attendu.contains(v.length)) {
    return t('Un IBAN {pays} compte {attendu} caractères ({saisi} saisis).',
        {'pays': v.substring(0, 2), 'attendu': attendu.join(' / '), 'saisi': v.length});
  }
  if (v.length < 15 || v.length > 34) return t('Longueur d\'IBAN invalide.');
  if (!cleMod97Valide(v)) return t('Clé de contrôle IBAN incorrecte (mod 97) : vérifiez le numéro saisi.');
  return null;
}

// ------------------------------------------------------------------ BIC
String normaliserBic(String? v) => _compact(v);

String? erreurBic(String? valeur) {
  final b = normaliserBic(valeur);
  if (b.isEmpty) return null;
  if (!RegExp(r'^[A-Z]{4}[A-Z]{2}[A-Z0-9]{2}([A-Z0-9]{3})?$').hasMatch(b)) {
    return t('Un BIC compte 8 ou 11 caractères : 4 lettres (banque), 2 lettres (pays), '
        '2 caractères (ville) et éventuellement 3 (agence).');
  }
  return null;
}

String paysBic(String? valeur) {
  final b = normaliserBic(valeur);
  return b.length >= 6 ? b.substring(4, 6) : '';
}

// ------------------------------------------------------------------ Comptes nationaux
bool abaValide(String routing) {
  final r = chiffres(routing);
  if (r.length != 9) return false;
  const poids = [3, 7, 1, 3, 7, 1, 3, 7, 1];
  var s = 0;
  for (var i = 0; i < 9; i++) {
    s += int.parse(r[i]) * poids[i];
  }
  return s % 10 == 0;
}

bool clabeValide(String clabe) {
  final c = chiffres(clabe);
  if (c.length != 18) return false;
  var s = 0;
  for (var i = 0; i < 17; i++) {
    s += (int.parse(c[i]) * const [3, 7, 1][i % 3]) % 10;
  }
  return (10 - s % 10) % 10 == int.parse(c[17]);
}

int _cleCbu(String partie, List<int> poids) {
  var s = 0;
  for (var i = 0; i < partie.length; i++) {
    s += int.parse(partie[i]) * poids[i];
  }
  return (10 - s % 10) % 10;
}

bool cbuValide(String cbu) {
  final c = chiffres(cbu);
  if (c.length != 22) return false;
  return _cleCbu(c.substring(0, 7), const [7, 1, 3, 9, 7, 1, 3]) == int.parse(c[7]) &&
      _cleCbu(c.substring(8, 21), const [3, 9, 7, 1, 3, 9, 7, 1, 3, 9, 7, 1, 3]) == int.parse(c[21]);
}

/// Format attendu pour un pays (texte d'aide sous le champ)
String formatCompte(String? pays) {
  final p = (pays ?? '').toUpperCase();
  final iban = longueursIban[p];
  if (iban != null) {
    return t('IBAN de {n} caractères ({pays} + 2 chiffres de contrôle…)', {'n': iban.join(' / '), 'pays': p});
  }
  return switch (p) {
    'US' => t('routing number (9 chiffres) puis numéro de compte (4 à 17 chiffres), ex. 021000021 123456789'),
    'CA' => t('transit (5 chiffres), institution (3) et compte (7 à 12), ex. 12345-003-1234567'),
    'MX' => t('CLABE de 18 chiffres'),
    'AR' => t('CBU ou CVU de 22 chiffres'),
    'CN' => t('numéro de compte de 8 à 34 chiffres'),
    _ => t('numéro de compte (4 à 34 caractères) et BIC de la banque'),
  };
}

class AnalyseCompte {
  AnalyseCompte({this.type = '', this.pays = '', this.normalise = '', this.erreur});
  String type;
  String pays;
  String normalise;
  String? erreur;
  bool get valide => erreur == null && normalise.isNotEmpty;

  /// Libellé du format reconnu (IBAN, routing ABA, CLABE…)
  String get libelle => switch (type) {
        'iban' => 'IBAN',
        'aba' => t('Compte américain (routing ABA)'),
        'canada' => t('Compte canadien'),
        'clabe' => 'CLABE',
        'cbu' => 'CBU / CVU',
        'chine' => t('Compte chinois'),
        'autre' => t('Compte hors IBAN'),
        _ => '',
      };
}

AnalyseCompte _analyser(String valeur, String pays) {
  final brut = valeur.trim();
  final compact = _compact(brut);
  final res = AnalyseCompte(pays: pays, normalise: compact);
  if (compact.isEmpty) return res;
  final tete = compact.length >= 2 ? compact.substring(0, 2) : '';
  if (RegExp(r'^[A-Z]{2}$').hasMatch(tete)) {
    if (longueursIban.containsKey(tete)) {
      return res
        ..type = 'iban'
        ..pays = tete
        ..erreur = erreurIban(compact);
    }
    if (paysImmatriculation.containsKey(tete)) {
      return _analyser(brut.replaceFirst(RegExp(r'^\s*[A-Za-z]{2}'), ''), tete);
    }
    return res..erreur = t('Code pays inconnu au début du numéro de compte.');
  }
  if (longueursIban.containsKey(pays)) {
    return res..erreur = t('Les comptes de ce pays s\'indiquent en IBAN : {format}.', {'format': formatCompte(pays)});
  }
  final g = RegExp(r'\d+').allMatches(brut).map((m) => m.group(0)!).toList();
  final tout = g.join();
  if (pays == 'US' || (pays.isEmpty && g.length == 2 && g[0].length == 9 && abaValide(g[0]))) {
    res
      ..type = 'aba'
      ..pays = 'US';
    final routing = g.length >= 2 ? g[0] : (tout.length >= 9 ? tout.substring(0, 9) : tout);
    final compte = g.length >= 2 ? g.sublist(1).join() : (tout.length > 9 ? tout.substring(9) : '');
    if (!abaValide(routing)) {
      res.erreur = t('Routing number ABA incorrect (9 chiffres, clé 3-7-1) : vérifiez les chiffres.');
    } else if (compte.length < 4 || compte.length > 17) {
      res.erreur = t('Le numéro de compte américain compte 4 à 17 chiffres ({saisi} saisis).', {'saisi': compte.length});
    } else {
      res.normalise = '$routing-$compte';
    }
    return res;
  }
  if (pays == 'CA' || (pays.isEmpty && g.length == 3 && g[0].length == 5 && g[1].length == 3)) {
    res
      ..type = 'canada'
      ..pays = 'CA';
    String transit, institution, compte;
    if (g.length >= 3 && g[0].length == 4 && g[0].startsWith('0') && g[1].length == 5) {
      institution = g[0].substring(1);
      transit = g[1];
      compte = g.sublist(2).join();
    } else if (g.length >= 2 && g[0].length == 9 && g[0].startsWith('0')) {
      institution = g[0].substring(1, 4);
      transit = g[0].substring(4);
      compte = g.sublist(1).join();
    } else if (g.length >= 3) {
      transit = g[0];
      institution = g[1];
      compte = g.sublist(2).join();
    } else {
      transit = tout.length >= 5 ? tout.substring(0, 5) : tout;
      institution = tout.length >= 8 ? tout.substring(5, 8) : '';
      compte = tout.length > 8 ? tout.substring(8) : '';
    }
    if (transit.length != 5 || institution.length != 3) {
      res.erreur = t('Compte canadien : transit (5 chiffres), institution (3) puis compte, ex. 12345-003-1234567.');
    } else if (compte.length < 7 || compte.length > 12) {
      res.erreur = t('Le numéro de compte canadien compte 7 à 12 chiffres ({saisi} saisis).', {'saisi': compte.length});
    } else {
      res.normalise = '$transit-$institution-$compte';
    }
    return res;
  }
  if (pays == 'MX' || (pays.isEmpty && tout.length == 18 && clabeValide(tout))) {
    res
      ..type = 'clabe'
      ..pays = 'MX'
      ..normalise = tout;
    if (tout.length != 18) {
      res.erreur = t('La CLABE compte 18 chiffres ({saisi} saisis).', {'saisi': tout.length});
    } else if (!clabeValide(tout)) {
      res.erreur = t('CLABE incorrecte (chiffre de contrôle) : vérifiez les chiffres saisis.');
    }
    return res;
  }
  if (pays == 'AR' || (pays.isEmpty && tout.length == 22 && cbuValide(tout))) {
    res
      ..type = 'cbu'
      ..pays = 'AR'
      ..normalise = tout;
    if (tout.length != 22) {
      res.erreur = t('Le CBU / CVU compte 22 chiffres ({saisi} saisis).', {'saisi': tout.length});
    } else if (!cbuValide(tout)) {
      res.erreur = t('CBU / CVU incorrect (chiffres de contrôle) : vérifiez les chiffres saisis.');
    }
    return res;
  }
  if (pays == 'CN') {
    res
      ..type = 'chine'
      ..normalise = tout;
    if (!RegExp(r'^[\d\s-]+$').hasMatch(brut) || tout.length < 8 || tout.length > 34) {
      res.erreur = t('Le numéro de compte chinois compte 8 à 34 chiffres.');
    }
    return res;
  }
  res.type = 'autre';
  if (compact.length < 4 || compact.length > 34) {
    res.erreur = t('Le numéro de compte compte 4 à 34 caractères.');
  } else if (pays.isEmpty) {
    res.erreur = t('Indiquez un IBAN, ou le code pays devant un compte hors IBAN '
        '(ex. US 021000021 123456789, CA 12345-003-1234567, MX + CLABE).');
  }
  return res;
}

/// Compte bancaire : IBAN, ou compte hors IBAN précédé du code pays (US 021000021 123456789),
/// ou pays du BIC. Hors IBAN, « normalise » garde le code pays devant (US021000021-123456789).
AnalyseCompte analyserCompte(String valeur, {String? pays, String? bic}) {
  final r = _analyser(valeur, (pays ?? '').isNotEmpty ? pays!.toUpperCase() : paysBic(bic));
  if (r.valide && r.type != 'iban' && r.pays.isNotEmpty && !r.normalise.startsWith(r.pays)) {
    r.normalise = '${r.pays}${r.normalise}';
  }
  return r;
}

/// IBAN groupé par 4 ; compte hors IBAN : « US 021000021-123456789 »
String formaterCompte(String? valeur) {
  final brut = (valeur ?? '').trim();
  final v = _compact(brut);
  if (v.length > 2 && RegExp(r'^[A-Z]{2}$').hasMatch(v.substring(0, 2)) && !longueursIban.containsKey(v.substring(0, 2))) {
    return '${v.substring(0, 2)} ${brut.replaceFirst(RegExp(r'^[A-Za-z]{2}\s*'), '')}';
  }
  final parties = <String>[];
  for (var i = 0; i < v.length; i += 4) {
    parties.add(v.substring(i, i + 4 > v.length ? v.length : i + 4));
  }
  return parties.join(' ');
}
