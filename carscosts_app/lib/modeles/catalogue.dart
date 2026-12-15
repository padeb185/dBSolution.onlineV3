import '../api/api_client.dart';
import '../widgets/champ_pays.dart' show normaliserRecherche;

/// Version d'un modèle : libellé, puissance (ch) et énergie (codes de l'API : essence, diesel, phev…).
class Motorisation {
  const Motorisation(this.version, this.ch, this.energie, [this.periode]);

  final String version;
  final int? ch;
  final String? energie;

  /// Années de production : « 1976-1983 », « 2019- » (facultatif)
  final String? periode;

  /// Libellé de la suggestion : « 1.6 GTI · 110 ch · 1976–1983 »
  String get libelle => [
        version,
        if (ch != null) '$ch ch',
        if (periode != null && periode!.isNotEmpty) periode!.replaceAll('-', '–'),
      ].join(' · ');

  /// Version produite l'année donnée (sans période connue : toujours vrai)
  bool produiteEn(int annee) {
    final p = periode;
    if (p == null || p.isEmpty) return true;
    final m = RegExp(r'^(\d{4})(?:-(\d{4})?)?$').firstMatch(p);
    if (m == null) return true;
    final debut = int.parse(m.group(1)!);
    final fin = m.group(2) == null ? (p.contains('-') ? 9999 : debut) : int.parse(m.group(2)!);
    return annee >= debut && annee <= fin;
  }
}

/// Marques, modèles et versions proposés à la saisie d'un véhicule (fichier du serveur, API catalogue/).
/// Téléchargé une fois par session ; la saisie reste libre (suggestions seulement).
class Catalogue {
  /// marque → modèle → versions
  static Map<String, Map<String, List<Motorisation>>> marques = {};

  /// marque → URL du logo (logos de dBSolution, miniatures du serveur)
  static Map<String, String> logos = {};
  static Future<void>? _chargement;

  static Future<void> charger(ApiClient api) => _chargement ??= () async {
        try {
          final r = Map<String, dynamic>.from(await api.get('catalogue/') as Map);
          marques = lire(Map<String, dynamic>.from(r['marques'] as Map));
          logos = {
            for (final e in Map<String, dynamic>.from((r['logos'] as Map?) ?? {}).entries) e.key: e.value.toString(),
          };
        } catch (_) {
          _chargement = null; // nouvel essai à la prochaine ouverture du formulaire
        }
      }();

  /// Format 2 : {"Peugeot": {"208": [["1.2 PureTech", 100, "essence"], …]}} ; format 1 : {"Peugeot": ["208", …]}
  static Map<String, Map<String, List<Motorisation>>> lire(Map<String, dynamic> brut) => {
        for (final m in brut.entries)
          m.key: m.value is Map
              ? {
                  for (final mo in (m.value as Map).entries)
                    mo.key.toString(): [
                      for (final v in mo.value as List)
                        if (v is List && v.isNotEmpty)
                          Motorisation(v[0].toString(), v.length > 1 ? (v[1] as num?)?.toInt() : null,
                              v.length > 2 ? v[2]?.toString() : null, v.length > 3 ? v[3]?.toString() : null),
                    ],
                }
              : {for (final mo in m.value as List) mo.toString(): const <Motorisation>[]},
      };

  static const _romains = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x'];

  /// Le texte commence par la saisie, ou l'un de ses mots (« glc » → « Classe GLC »).
  /// Les chiffres valent aussi en romains : « golf 7 » → « Golf VII », « megane 3 » → « Mégane III ».
  static bool correspond(String texte, String saisie) {
    final q = normaliserRecherche(saisie);
    if (q.isEmpty) return true;
    final t = normaliserRecherche(texte);
    bool commence(String texte, String v, {bool motEntier = false}) {
      if (!texte.startsWith(v)) return false;
      // Chiffre converti : « vii » ne doit pas trouver « viii »
      return !motEntier || texte.length == v.length || !RegExp(r'[a-z0-9]').hasMatch(texte[v.length]);
    }

    bool trouve(String v, {bool motEntier = false}) =>
        commence(t, v, motEntier: motEntier) ||
        t.split(RegExp(r'[\s\-(),/]+')).any((mot) => commence(mot, v, motEntier: motEntier));

    final romain = q.replaceAllMapped(RegExp(r'\b([1-9]|10)\b'), (m) => _romains[int.parse(m.group(1)!) - 1]);
    if (trouve(q) || (romain != q && trouve(romain, motEntier: true))) return true;
    // Plusieurs mots : chacun doit se trouver (« 911 992 » → « 911 (992.1, 2019-2024) »)
    final mots = q.split(RegExp(r'\s+')).where((m) => m.isNotEmpty).toList();
    bool motTrouve(String m) {
      if (RegExp(r'^([1-9]|10)$').hasMatch(m)) {
        return trouve(m, motEntier: true) || trouve(_romains[int.parse(m) - 1], motEntier: true);
      }
      return trouve(m);
    }

    return mots.length > 1 && mots.every(motTrouve);
  }

  /// Logo d'une marque saisie (sans tenir compte des majuscules ni des accents)
  static String? logo(String marque) {
    final cle = normaliserRecherche(marque);
    if (cle.isEmpty) return null;
    return logos.entries.where((e) => normaliserRecherche(e.key) == cle).firstOrNull?.value;
  }

  /// Tri alphabétique sans tenir compte des majuscules ni des accents
  /// Ordre naturel : les nombres sont comparés par leur valeur (208, 308, 2008, 3008 ; Golf 7 avant Golf 8).
  static List<String> _alpha(Iterable<String> noms) =>
      noms.toList()..sort((a, b) => _comparerNaturel(normaliserRecherche(a), normaliserRecherche(b)));

  static final RegExp _morceaux = RegExp(r'\d+|\D+');

  static int _comparerNaturel(String a, String b) {
    final ma = _morceaux.allMatches(a).map((m) => m[0]!).toList();
    final mb = _morceaux.allMatches(b).map((m) => m[0]!).toList();
    for (var i = 0; i < ma.length && i < mb.length; i++) {
      final na = int.tryParse(ma[i]);
      final nb = int.tryParse(mb[i]);
      final c = na != null && nb != null ? na.compareTo(nb) : ma[i].compareTo(mb[i]);
      if (c != 0) return c;
    }
    return ma.length != mb.length ? ma.length.compareTo(mb.length) : a.compareTo(b);
  }

  static List<String> suggestionsMarques(String saisie) =>
      _alpha([for (final m in marques.keys) if (correspond(m, saisie)) m]);

  static Map<String, List<Motorisation>> _modelesDe(String marque) {
    final cle = normaliserRecherche(marque);
    return marques.entries.where((e) => normaliserRecherche(e.key) == cle).firstOrNull?.value ?? const {};
  }

  /// Modèles de la marque saisie (sans tenir compte des majuscules ni des accents)
  static List<String> suggestionsModeles(String marque, String saisie) =>
      _alpha([for (final m in _modelesDe(marque).keys) if (correspond(m, saisie)) m]);

  /// Versions (motorisations) du modèle saisi
  static List<Motorisation> motorisations(String marque, String modele) {
    final cle = normaliserRecherche(modele);
    return _modelesDe(marque).entries.where((e) => normaliserRecherche(e.key) == cle).firstOrNull?.value ??
        const [];
  }

  /// Versions dont le libellé (ou la puissance) correspond à la saisie ;
  /// année du modèle connue : versions produites cette année-là (toutes si aucune ne correspond).
  static List<Motorisation> suggestionsVersions(String marque, String modele, String saisie, {int? annee}) {
    final liste = [
      for (final v in motorisations(marque, modele))
        if (correspond(v.libelle, saisie) || '${v.ch}'.startsWith(saisie.trim())) v,
    ];
    if (annee == null) return liste;
    final deLAnnee = liste.where((v) => v.produiteEn(annee)).toList();
    return deLAnnee.isEmpty ? liste : deLAnnee;
  }
}
