import 'package:biometric_storage/biometric_storage.dart';

import '../l10n/langue.dart';

/// Jeton de renouvellement protégé par la biométrie : Keychain (.biometryCurrentSet) sur iPhone et Mac,
/// Keystore (authentification obligatoire) sur Android. Ajouter une empreinte ou un visage sur l'appareil
/// rend le jeton illisible : le mot de passe est alors redemandé.
class CoffreBiometrique {
  static const _nom = 'carscosts_renouvellement';

  BiometricStorageFile? _fichier;

  /// Biométrie forte utilisable pour protéger un secret sur cet appareil.
  static Future<bool> disponible() async {
    try {
      return await BiometricStorage().canAuthenticate() == CanAuthenticateResponse.success;
    } catch (_) {
      return false;
    }
  }

  PromptInfo get _invite => PromptInfo(
        androidPromptInfo: AndroidPromptInfo(title: t('Déverrouillez CarsCosts'), negativeButton: t('Annuler')),
        iosPromptInfo: IosPromptInfo(saveTitle: t('Protéger la connexion'), accessTitle: t('Déverrouillez CarsCosts')),
        macOsPromptInfo: IosPromptInfo(saveTitle: t('Protéger la connexion'), accessTitle: t('Déverrouillez CarsCosts')),
      );

  Future<BiometricStorageFile> _ouvrir() async => _fichier ??= await BiometricStorage().getStorage(
        _nom,
        options: StorageFileInitOptions(
          // Android : une authentification vaut 1 h (le jeton tourne à chaque renouvellement et doit être réécrit)
          authenticationValidityDurationSeconds: 3600,
          authenticationRequired: true,
          androidBiometricOnly: true,
          darwinBiometricOnly: true,
        ),
        promptInfo: _invite,
      );

  /// Lecture avec Face ID / Touch ID / empreinte. null : annulé, échoué ou biométrie modifiée.
  Future<String?> lire() async {
    try {
      return await (await _ouvrir()).read(promptInfo: _invite);
    } catch (_) {
      return null;
    }
  }

  Future<bool> ecrire(String valeur) async {
    try {
      await (await _ouvrir()).write(valeur, promptInfo: _invite);
      return true;
    } catch (_) {
      return false;
    }
  }

  Future<void> effacer() async {
    try {
      await (await _ouvrir()).delete(promptInfo: _invite);
    } catch (_) {}
  }
}
