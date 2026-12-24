import 'package:flutter/foundation.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';

import '../achats/notifications_push.dart';
import '../l10n/langue.dart';
import 'api_client.dart';
import 'biometrie.dart';

/// Session de l'utilisateur : connexion, inscription, déconnexion, suppression du compte.
class Session extends ChangeNotifier {
  Session(this.api, this.langue);

  final ApiClient api;
  final Langue langue;

  /// Notifications push (jeton de l'appareil enregistré à la connexion, retiré à la déconnexion).
  NotificationsPush? push;

  /// Déverrouillage biométrique (réinitialisé à la déconnexion).
  Biometrie? biometrie;

  /// Connexion par mot de passe dans cette session : on propose ensuite la biométrie.
  bool connexionParMotDePasse = false;
  Map<String, dynamic>? utilisateur;
  bool pret = false;

  bool get connecte => api.connecte;

  /// Espace du compte : « particulier » (application complète) ou « pro » (compte d'une société de
  /// dBSolution : véhicules et pleins de la société). Mémorisé sur l'appareil pour le démarrage hors ligne.
  static const FlutterSecureStorage _stockage = FlutterSecureStorage();
  static const _cleEspace = 'espace_compte';
  String _espace = 'particulier';

  bool get pro => _espace == 'pro';

  Future<void> _noterEspace(String espace) async {
    _espace = espace == 'pro' ? 'pro' : 'particulier';
    try {
      if (pro) {
        await _stockage.write(key: _cleEspace, value: 'pro');
      } else {
        await _stockage.delete(key: _cleEspace);
      }
    } catch (_) {}
  }

  /// Démarrage : jetons déjà chargés par [ApiClient.charger] (main). Ancien jeton permanent converti en
  /// session par appareil ; biométrie déjà choisie : le jeton passe dans le coffre biométrique.
  Future<void> demarrer() async {
    api.surSessionExpiree = sessionExpiree;
    try {
      _espace = await _stockage.read(key: _cleEspace) == 'pro' ? 'pro' : 'particulier';
    } catch (_) {}
    biometrie?.apresDeverrouillage = () => chargerUtilisateur();
    if (api.ancienJeton) await api.migrer();
    if (api.connecte && (biometrie?.active ?? false) && !api.renouvellementProtege) {
      await api.proteger(true);
    }
    biometrie?.auDemarrage(api.connecte);
    if (api.connecte && !(biometrie?.verrouille ?? false)) await chargerUtilisateur();
    pret = true;
    notifyListeners();
  }

  /// Profil du compte (après le démarrage ou un déverrouillage biométrique).
  Future<void> chargerUtilisateur() async {
    try {
      utilisateur = Map<String, dynamic>.from(await api.get(pro ? 'pro/moi/' : 'moi/') as Map);
      await _appliquerLangue();
      if (!pro) push?.enregistrer();
      notifyListeners();
    } on ApiException catch (_) {
      // 401 : la session a été effacée par le client (retour à la connexion) ; réseau : réessayé plus tard
    }
  }

  /// Connexion. Sur un appareil jamais utilisé par le compte, le serveur envoie un code par e-mail :
  /// [VerificationRequise] est renvoyée et la connexion se termine avec [verifier].
  Future<VerificationRequise?> connexion(String email, String motDePasse) async {
    final r = Map<String, dynamic>.from(await api.post('auth/connexion/', {
      'email': email,
      'password': motDePasse,
      'appareil': await api.appareil(),
      'pro': true,                 // cette version sait afficher l'espace société (comptes de dBSolution)
    }) as Map);
    if (r['verification'] != null) {
      return VerificationRequise(r['verification'] as String, '${r['email'] ?? ''}');
    }
    await _ouvrir(r);
    return null;
  }

  Future<void> verifier(VerificationRequise v, String code) async =>
      _ouvrir(Map<String, dynamic>.from(await api.post('auth/verifier/', {'verification': v.defi, 'code': code}) as Map));

  /// Inscription dans la langue choisie ; le pays donne le pays par défaut et les unités (miles, gallons…).
  Future<void> inscription(String email, String motDePasse, String prenom, String nom, String pays) async =>
      _ouvrir(Map<String, dynamic>.from(await api.post('auth/inscription/', {
        'email': email,
        'password': motDePasse,
        'prenom': prenom,
        'nom': nom,
        'langue': Langue.courante,
        'pays': pays,
        'appareil': await api.appareil(),
      }) as Map));

  Future<void> _ouvrir(Map<String, dynamic> reponse) async {
    await api.ouvrirSession(reponse);
    connexionParMotDePasse = true;
    utilisateur = Map<String, dynamic>.from(reponse['utilisateur'] as Map);
    await _noterEspace('${utilisateur?['espace'] ?? ''}');
    await _appliquerLangue();
    notifyListeners();
    if (!pro) push?.enregistrer();
  }

  /// La langue du compte (choisie à l'inscription ou dans les réglages) s'applique sur cet appareil.
  Future<void> _appliquerLangue() async {
    final u = utilisateur;
    if (u == null) return;
    langue.choisirUnites(u['unite_distance'] as String?, u['unite_volume'] as String?);
    final code = u['langue'] as String?;
    if (code != null) await langue.choisir(code);
  }

  /// Profil et préférences (prénom, nom, téléphone, langue, pays par défaut).
  Future<void> modifierProfil(Map<String, dynamic> champs) async {
    utilisateur = Map<String, dynamic>.from(await api.patch('moi/', champs) as Map);
    await _appliquerLangue();
    notifyListeners();
  }

  /// Changement du mot de passe : les autres appareils sont déconnectés, celui-ci reste connecté.
  Future<void> changerMotDePasse(String ancien, String nouveau) async {
    final r = Map<String, dynamic>.from(await api.post('moi/mot-de-passe/', {'ancien': ancien, 'nouveau': nouveau}) as Map);
    if (r['token'] != null) await api.ouvrirSession(r);     // ancien jeton permanent remplacé
  }

  Future<void> changerEmail(String email, String motDePasse) async {
    utilisateur = Map<String, dynamic>.from(await api.post('moi/email/', {'email': email, 'password': motDePasse}) as Map);
    notifyListeners();
  }

  Future<void> deconnexion() async {
    if (!pro) await push?.desinscrire();
    try {
      await api.post(pro ? 'pro/deconnexion/' : 'auth/deconnexion/');
    } catch (_) {}
    await api.effacer();
    await biometrie?.reinitialiser();
    await _noterEspace('particulier');
    utilisateur = null;
    notifyListeners();
  }

  Future<void> supprimerCompte(String motDePasse) async {
    await api.delete('moi/', {'password': motDePasse});
    await api.effacer();
    await biometrie?.reinitialiser();
    utilisateur = null;
    notifyListeners();
  }

  /// Session révoquée ou expirée (appareil déconnecté à distance, mot de passe changé ailleurs…).
  void sessionExpiree() {
    utilisateur = null;
    _noterEspace('particulier');
    biometrie?.verrouille = false;
    notifyListeners();
  }
}

/// Connexion en attente du code envoyé par e-mail (nouvel appareil).
class VerificationRequise {
  VerificationRequise(this.defi, this.email);

  final String defi;

  /// Adresse masquée (pi•••@exemple.be)
  final String email;
}
