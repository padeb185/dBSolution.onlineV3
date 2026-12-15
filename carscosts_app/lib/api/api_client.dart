import 'dart:async';
import 'dart:convert';
import 'dart:io' show Platform;
import 'dart:math';
import 'dart:typed_data';

import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'package:http/http.dart' as http;

import '../config.dart';
import '../l10n/langue.dart';
import 'coffre.dart';

/// Erreur renvoyée par l'API (message lisible extrait de la réponse Django REST Framework).
class ApiException implements Exception {
  ApiException(this.statut, this.message, [this.champs = const {}, this.corps]);

  final int statut;
  final String message;

  /// Erreurs par champ : {"kilometrage": "Ce champ est obligatoire."}
  final Map<String, String> champs;

  /// Réponse décodée (code d'erreur, délai d'attente…)
  final dynamic corps;

  @override
  String toString() => message;
}

/// Fichier à envoyer (photo du ticket, document…).
class FichierEnvoi {
  FichierEnvoi(this.champ, this.chemin);

  final String champ;
  final String chemin;
}

/// Client HTTP de l'API particuliers.
///
/// Session par appareil : jeton d'accès court (« Bearer a.… ») renouvelé automatiquement avec un jeton de
/// renouvellement qui change à chaque usage. Avec la biométrie activée, le jeton de renouvellement est gardé
/// dans le coffre biométrique (Face ID / Touch ID / empreinte) et le jeton d'accès n'est jamais enregistré.
/// Les anciens jetons permanents (« Token … ») sont convertis automatiquement (auth/migrer/).
class ApiClient {
  ApiClient({http.Client? client}) : _http = client ?? http.Client();

  final http.Client _http;

  /// Uniquement sur cet appareil : pas de synchronisation iCloud, pas de sauvegarde Android en clair.
  final FlutterSecureStorage _stockage = const FlutterSecureStorage(
    iOptions: IOSOptions(accessibility: KeychainAccessibility.first_unlock_this_device),
    mOptions: MacOsOptions(accessibility: KeychainAccessibility.first_unlock_this_device),
    aOptions: AndroidOptions(encryptedSharedPreferences: true),
  );

  /// Stockage des versions précédentes (ancien jeton permanent), relu une fois pour la conversion
  final FlutterSecureStorage _stockageAncien = const FlutterSecureStorage();
  final CoffreBiometrique coffre = CoffreBiometrique();

  static const _cleAncien = 'carscosts_jeton';
  static const _cleAcces = 'carscosts_acces';
  static const _cleAccesExpire = 'carscosts_acces_expire';
  static const _cleRenouvellement = 'carscosts_renouvellement';
  static const _cleProtege = 'carscosts_renouvellement_protege';
  static const _cleAppareil = 'carscosts_appareil_id';

  String? _acces;
  DateTime? _accesExpire;
  String? _renouvellement;
  String? _ancien;
  bool _protege = false;
  String? _appareilId;
  Future<bool>? _renouvellementEnCours;

  /// Appelé quand la session est révoquée ou expirée (retour à l'écran de connexion).
  void Function()? surSessionExpiree;

  bool get connecte => _acces != null || _renouvellement != null || _ancien != null || _protege;

  /// Jeton de renouvellement dans le coffre biométrique.
  bool get renouvellementProtege => _protege;

  /// Ancien jeton permanent encore utilisé (versions précédentes).
  bool get ancienJeton => _ancien != null && _acces == null;

  bool get _accesValide =>
      _acces != null && _accesExpire != null && _accesExpire!.isAfter(DateTime.now().add(const Duration(seconds: 30)));

  Future<void> charger() async {
    _protege = await _stockage.read(key: _cleProtege) == '1';
    _renouvellement = _protege ? null : await _stockage.read(key: _cleRenouvellement);
    _acces = _protege ? null : await _stockage.read(key: _cleAcces);
    _accesExpire = DateTime.tryParse(await _stockage.read(key: _cleAccesExpire) ?? '');
    _ancien = await _stockageAncien.read(key: _cleAncien);
    _appareilId = await _stockage.read(key: _cleAppareil);
  }

  /// Identité de l'appareil envoyée à la connexion (le code par e-mail n'est demandé qu'une fois par appareil).
  Future<Map<String, String>> appareil() async {
    if (_appareilId == null) {
      final r = Random.secure();
      _appareilId = List.generate(16, (_) => r.nextInt(256).toRadixString(16).padLeft(2, '0')).join();
      await _stockage.write(key: _cleAppareil, value: _appareilId);
    }
    final os = switch (Platform.operatingSystem) {
      'ios' => 'iPhone / iPad',
      'android' => 'Android',
      'macos' => 'Mac',
      'windows' => 'Windows',
      _ => Platform.operatingSystem,
    };
    final version = Platform.operatingSystemVersion;
    final nom = '$os ${version.length > 40 ? version.substring(0, 40) : version}'.trim();
    return {'id': _appareilId!, 'nom': nom, 'plateforme': Platform.operatingSystem};
  }

  /// Jetons reçus à la connexion, à l'inscription, après le code ou un renouvellement.
  Future<void> ouvrirSession(Map<String, dynamic> r) async {
    if (r['acces'] == null) {
      // Réponse d'un serveur pas encore à jour : ancien jeton permanent
      final jeton = r['token'] as String?;
      if (jeton != null) {
        _ancien = jeton;
        await _stockageAncien.write(key: _cleAncien, value: jeton);
      }
      return;
    }
    _acces = r['acces'] as String;
    _accesExpire = DateTime.tryParse('${r['acces_expire']}');
    _renouvellement = r['renouvellement'] as String;
    if (_ancien != null) {
      _ancien = null;
      await _stockageAncien.delete(key: _cleAncien);
    }
    await _enregistrer();
  }

  Future<void> _enregistrer() async {
    if (_protege) {
      // Jeton d'accès en mémoire seulement ; jeton de renouvellement dans le coffre biométrique
      await _stockage.delete(key: _cleAcces);
      await _stockage.delete(key: _cleRenouvellement);
      if (_renouvellement != null) await coffre.ecrire(_renouvellement!);
    } else {
      await _stockage.write(key: _cleAcces, value: _acces);
      await _stockage.write(key: _cleRenouvellement, value: _renouvellement);
    }
    await _stockage.write(key: _cleAccesExpire, value: _accesExpire?.toIso8601String());
  }

  /// Active ou retire la protection biométrique du jeton de renouvellement.
  Future<bool> proteger(bool oui) async {
    if (oui == _protege) return true;
    if (ancienJeton) await migrer();
    final jeton = _renouvellement;
    if (jeton == null) return false;
    if (oui) {
      if (!await coffre.ecrire(jeton)) return false;
      _protege = true;
      await _stockage.write(key: _cleProtege, value: '1');
    } else {
      _protege = false;
      await _stockage.delete(key: _cleProtege);
      await coffre.effacer();
    }
    await _enregistrer();
    return true;
  }

  /// Déverrouillage : lecture du coffre (Face ID / Touch ID / empreinte) puis nouveaux jetons.
  /// false : annulé ou biométrie modifiée (le mot de passe est alors nécessaire).
  Future<bool> deverrouiller() async {
    if (!_protege) return true;
    final jeton = await coffre.lire();
    if (jeton == null) return false;
    _renouvellement = jeton;
    return renouveler();
  }

  /// Conversion d'un ancien jeton permanent en session par appareil (sans reconnexion).
  Future<void> migrer() async {
    if (!ancienJeton) return;
    try {
      final r = await post('auth/migrer/', {'appareil': await appareil()});
      if (r is Map) await ouvrirSession(Map<String, dynamic>.from(r));
    } on ApiException catch (_) {
      // Serveur pas encore à jour : l'ancien jeton reste utilisé
    }
  }

  /// Nouveaux jetons (un seul renouvellement à la fois).
  Future<bool> renouveler() => _renouvellementEnCours ??= _renouveler().whenComplete(() => _renouvellementEnCours = null);

  Future<bool> _renouveler() async {
    final jeton = _renouvellement;
    if (jeton == null) return false;
    http.Response reponse;
    try {
      reponse = await _http.post(_uri('auth/renouveler/'),
          headers: {'Content-Type': 'application/json', 'Accept': 'application/json', 'Accept-Language': Langue.courante},
          body: jsonEncode({'renouvellement': jeton}));
    } catch (_) {
      throw ApiException(0, t('Serveur injoignable. Vérifiez votre connexion internet.'));
    }
    if (reponse.statusCode == 200) {
      await ouvrirSession(Map<String, dynamic>.from(_decoder(reponse) as Map));
      return true;
    }
    if (reponse.statusCode == 409) return _accesValide;      // renouvelé en parallèle
    if (reponse.statusCode == 401 || reponse.statusCode == 403) {
      await effacer();
      surSessionExpiree?.call();
    }
    return false;
  }

  /// Oubli de la session sur cet appareil (déconnexion, session révoquée). L'identifiant d'appareil reste.
  Future<void> effacer() async {
    final protege = _protege;
    _acces = _renouvellement = _ancien = null;
    _accesExpire = null;
    _protege = false;
    for (final cle in [_cleAcces, _cleAccesExpire, _cleRenouvellement, _cleProtege]) {
      await _stockage.delete(key: cle);
    }
    await _stockageAncien.delete(key: _cleAncien);
    if (protege) await coffre.effacer();
  }

  Map<String, String> get entetesAuth => {
        if (_acces != null) 'Authorization': 'Bearer $_acces' else if (_ancien != null) 'Authorization': 'Token $_ancien',
      };

  /// Jeton d'accès valide avant une requête (renouvelé s'il expire dans moins de 30 s).
  Future<void> _preparer() async {
    if (_accesValide || _renouvellement == null) return;
    await renouveler();
  }

  Uri _uri(String chemin, [Map<String, String>? params]) {
    final url = chemin.startsWith('http') ? chemin : '$apiUrl/${chemin.replaceFirst(RegExp(r'^/'), '')}';
    return Uri.parse(url).replace(queryParameters: params);
  }

  // ------------------------------------------------------------------ JSON
  Future<dynamic> get(String chemin, {Map<String, String>? params}) =>
      _envoyer(() => _http.get(_uri(chemin, params), headers: _entetes()));

  Future<dynamic> post(String chemin, [Map<String, dynamic>? donnees]) =>
      _envoyer(() => _http.post(_uri(chemin), headers: _entetes(), body: jsonEncode(donnees ?? {})));

  Future<dynamic> put(String chemin, Map<String, dynamic> donnees) =>
      _envoyer(() => _http.put(_uri(chemin), headers: _entetes(), body: jsonEncode(donnees)));

  Future<dynamic> patch(String chemin, Map<String, dynamic> donnees) =>
      _envoyer(() => _http.patch(_uri(chemin), headers: _entetes(), body: jsonEncode(donnees)));

  Future<dynamic> delete(String chemin, [Map<String, dynamic>? donnees]) => _envoyer(
      () => _http.delete(_uri(chemin), headers: _entetes(), body: donnees == null ? null : jsonEncode(donnees)));

  Map<String, String> _entetes() => {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Accept-Language': Langue.courante,
        ...entetesAuth,
      };

  // ------------------------------------------------------------------ Multipart (fichiers)
  /// POST (création) ou PATCH (modification) avec fichiers joints.
  Future<dynamic> envoyerAvecFichiers(String methode, String chemin, Map<String, dynamic> donnees,
      List<FichierEnvoi> fichiers) {
    return _envoyer(() async {
      final requete = http.MultipartRequest(methode, _uri(chemin))..headers.addAll({...entetesAuth, 'Accept-Language': Langue.courante});
      donnees.forEach((cle, valeur) {
        if (valeur != null) requete.fields[cle] = valeur.toString();
      });
      for (final f in fichiers) {
        requete.files.add(await http.MultipartFile.fromPath(f.champ, f.chemin));
      }
      return http.Response.fromStream(await _http.send(requete));
    });
  }

  /// Fichier privé (ticket, document) : téléchargé avec le jeton.
  Future<Uint8List> telecharger(String url) async {
    await _preparer();
    final reponse = await _http.get(_uri(url), headers: entetesAuth);
    if (reponse.statusCode != 200) throw ApiException(reponse.statusCode, t('Fichier indisponible.'));
    return reponse.bodyBytes;
  }

  // ------------------------------------------------------------------ Réponses
  Future<dynamic> _envoyer(Future<http.Response> Function() appel) async {
    await _preparer();
    var reponse = await _appeler(appel);
    // Jeton d'accès refusé (expiré entre-temps) : un renouvellement puis un seul nouvel essai
    if (reponse.statusCode == 401 && _renouvellement != null && await renouveler()) {
      reponse = await _appeler(appel);
    }
    final corps = reponse.body.isEmpty ? null : _decoder(reponse);
    if (reponse.statusCode >= 200 && reponse.statusCode < 300) return corps;
    if (reponse.statusCode == 401) {
      if (_protege && _renouvellement == null) {
        throw ApiException(401, t('Déverrouillez CarsCosts'));       // application verrouillée : rien n'est perdu
      }
      await effacer();
      surSessionExpiree?.call();
      throw ApiException(401, t('Session expirée : reconnectez-vous.'));
    }
    throw _erreur(reponse.statusCode, corps);
  }

  Future<http.Response> _appeler(Future<http.Response> Function() appel) async {
    try {
      return await appel();
    } catch (e) {
      throw ApiException(0, t('Serveur injoignable. Vérifiez votre connexion internet.'));
    }
  }

  dynamic _decoder(http.Response r) {
    try {
      return jsonDecode(utf8.decode(r.bodyBytes));
    } catch (_) {
      return null;
    }
  }

  ApiException _erreur(int statut, dynamic corps) {
    final champs = <String, String>{};
    String? message;
    if (corps is Map) {
      corps.forEach((cle, valeur) {
        final texte = valeur is List ? valeur.join(' ') : valeur.toString();
        if (cle == 'detail' || cle == 'non_field_errors') {
          message = texte;
        } else {
          champs[cle.toString()] = texte;
        }
      });
    }
    message ??= champs.isNotEmpty ? t('Vérifiez les champs indiqués.') : t('Erreur du serveur ({statut}).', {'statut': statut});
    return ApiException(statut, message!, champs, corps);
  }
}
