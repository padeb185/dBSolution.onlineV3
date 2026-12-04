import 'dart:io' show Platform;

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'package:local_auth/local_auth.dart';

import '../l10n/langue.dart';

/// Déverrouillage biométrique (Face ID / Touch ID sur iPhone et Mac, empreinte ou visage sur Android,
/// Windows Hello) : proposé après une connexion par mot de passe. Durée de bail : l'application reste
/// déverrouillée [delaiVerrou] après sa mise en arrière-plan ou sa fermeture ; au-delà, elle demande la
/// biométrie (au retour ou à la réouverture). Le jeton de session reste dans le stockage sécurisé.
class Biometrie extends ChangeNotifier {
  final LocalAuthentication _auth = LocalAuthentication();
  static const FlutterSecureStorage _stockage = FlutterSecureStorage();
  static const _cleActive = 'biometrie_active';
  static const _cleProposee = 'biometrie_proposee';
  /// Moment où l'application a quitté l'écran (arrière-plan ou fermeture), pour la durée de bail
  static const _cleQuittee = 'biometrie_quittee_le';
  static const delaiVerrou = Duration(minutes: 10);

  /// L'appareil a une biométrie configurée
  bool disponible = false;
  /// L'utilisateur a choisi de déverrouiller l'application par biométrie
  bool active = false;
  /// L'application attend le déverrouillage
  bool verrouille = false;
  /// L'activation a déjà été proposée (on ne la repropose pas à chaque connexion)
  bool proposee = false;

  List<BiometricType> _types = const [];
  DateTime? _arrierePlanDepuis;
  /// Dernière sortie enregistrée (application fermée puis rouverte)
  DateTime? _quitteeLe;

  /// Bail expiré : jamais quittée (premier lancement), date illisible, horloge reculée ou délai dépassé
  bool _bailExpire(DateTime? depuis) {
    if (depuis == null) return true;
    final ecoule = DateTime.now().difference(depuis);
    return ecoule.isNegative || ecoule >= delaiVerrou;
  }

  Future<void> charger() async {
    try {
      disponible = await _auth.isDeviceSupported() && await _auth.canCheckBiometrics;
      if (disponible) _types = await _auth.getAvailableBiometrics();
      disponible = disponible && _types.isNotEmpty;
    } catch (_) {
      disponible = false;
    }
    active = disponible && await _stockage.read(key: _cleActive) == '1';
    proposee = await _stockage.read(key: _cleProposee) == '1';
    _quitteeLe = DateTime.tryParse(await _stockage.read(key: _cleQuittee) ?? '');
  }

  /// Nom de la méthode affiché à l'utilisateur
  String get methode {
    if (Platform.isIOS || Platform.isMacOS) return _types.contains(BiometricType.face) ? 'Face ID' : 'Touch ID';
    if (Platform.isWindows) return 'Windows Hello';
    return t('Empreinte ou visage');
  }

  Future<bool> authentifier() async {
    try {
      return await _auth.authenticate(
        localizedReason: t('Déverrouillez CarsCosts'),
        // Échec répété de la biométrie : le code de l'appareil reste possible
        options: const AuthenticationOptions(biometricOnly: false, stickyAuth: true),
      );
    } on PlatformException {
      return false;
    }
  }

  Future<void> deverrouiller() async {
    if (await authentifier()) {
      verrouille = false;
      notifyListeners();
    }
  }

  /// Activation (après une vérification biométrique) ou désactivation.
  Future<bool> activer(bool valeur) async {
    if (valeur && !await authentifier()) return false;
    active = valeur;
    proposee = true;
    await _stockage.write(key: _cleActive, value: valeur ? '1' : '0');
    await _stockage.write(key: _cleProposee, value: '1');
    notifyListeners();
    return true;
  }

  Future<void> marquerProposee() async {
    proposee = true;
    await _stockage.write(key: _cleProposee, value: '1');
  }

  /// Ouverture de l'application avec une session enregistrée : verrouillée si fermée depuis plus de [delaiVerrou]
  void auDemarrage(bool connecte) => verrouille = connecte && active && _bailExpire(_quitteeLe);

  /// Arrière-plan ou fermeture : début du bail (enregistré pour une réouverture après fermeture).
  /// Si l'application était verrouillée, le bail ne redémarre pas.
  void arrierePlan() {
    if (verrouille) return;
    final maintenant = DateTime.now();
    _arrierePlanDepuis = maintenant;
    _quitteeLe = maintenant;
    _stockage.write(key: _cleQuittee, value: maintenant.toIso8601String()).catchError((_) {});
  }

  void premierPlan(bool connecte) {
    final depuis = _arrierePlanDepuis;
    _arrierePlanDepuis = null;
    if (connecte && active && depuis != null && _bailExpire(depuis)) {
      verrouille = true;
      notifyListeners();
    }
  }

  /// Déconnexion : le prochain compte connecté sur l'appareil choisira lui-même
  Future<void> reinitialiser() async {
    active = false;
    proposee = false;
    verrouille = false;
    _quitteeLe = null;
    await _stockage.delete(key: _cleActive);
    await _stockage.delete(key: _cleProposee);
    await _stockage.delete(key: _cleQuittee);
    notifyListeners();
  }
}
