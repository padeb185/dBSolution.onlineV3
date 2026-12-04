import 'package:material_ui/material_ui.dart';

import '../api/api_client.dart';

/// Enseigne de station-service ou réseau de recharge (mêmes listes et logos que dBSolution).
class Station {
  const Station(this.nom, this.zone, this.logo);

  factory Station.json(Map<String, dynamic> j) =>
      Station('${j['nom'] ?? ''}', '${j['zone'] ?? ''}', '${j['logo'] ?? ''}');

  final String nom;
  final String zone;
  final String logo;
}

/// Stations chargées une fois par session : type « carburant » (pleins) ou « recharge » (recharges).
class Stations {
  static final Map<String, List<Station>> _cache = {};
  static final Map<String, Future<List<Station>>> _enCours = {};

  /// Type de la ressource : recharges → « recharge », pleins → « carburant »
  static String typeDe(String chemin) => chemin == 'recharges' ? 'recharge' : 'carburant';

  static List<Station> deja(String type) => _cache[type] ?? const [];

  static Future<List<Station>> charger(ApiClient api, String type) {
    final connues = _cache[type];
    if (connues != null) return Future.value(connues);
    return _enCours[type] ??= api.get('stations/', params: {'type': type}).then((r) {
      final liste = [for (final e in r as List) Station.json(Map<String, dynamic>.from(e as Map))];
      _cache[type] = liste;
      return liste;
    }).whenComplete(() => _enCours.remove(type));
  }

  /// Station de la liste portant ce nom (casse ignorée), sinon null (saisie libre)
  static Station? trouver(String type, String? nom) {
    final n = (nom ?? '').trim().toLowerCase();
    if (n.isEmpty) return null;
    for (final s in deja(type)) {
      if (s.nom.toLowerCase() == n) return s;
    }
    return null;
  }

  /// Stations dont le nom contient le texte saisi (celles qui commencent par le texte d'abord)
  static List<Station> filtrer(String type, String texte) {
    final q = texte.trim().toLowerCase();
    final toutes = deja(type);
    if (q.isEmpty) return toutes;
    final debut = toutes.where((s) => s.nom.toLowerCase().startsWith(q));
    final milieu = toutes.where((s) => !s.nom.toLowerCase().startsWith(q) && s.nom.toLowerCase().contains(q));
    return [...debut, ...milieu];
  }
}

/// Logo d'une station (pastille blanche) ; icône si pas de logo.
class LogoStation extends StatelessWidget {
  const LogoStation({super.key, required this.station, this.taille = 36, this.icone = Icons.local_gas_station});

  final Station? station;
  final double taille;
  final IconData icone;

  @override
  Widget build(BuildContext context) {
    final logo = station?.logo ?? '';
    return Container(
      width: taille,
      height: taille,
      padding: EdgeInsets.all(taille * 0.1),
      decoration: BoxDecoration(
        color: Colors.white,
        shape: BoxShape.circle,
        border: Border.all(color: Colors.black12),
      ),
      child: logo.isEmpty
          ? Icon(icone, size: taille * 0.6, color: Colors.grey)
          : ClipOval(
              child: Image.network(logo, fit: BoxFit.contain,
                  errorBuilder: (_, __, ___) => Icon(icone, size: taille * 0.6, color: Colors.grey)),
            ),
    );
  }
}
