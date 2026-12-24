import 'dart:io' show Platform;

import 'package:intl/date_symbol_data_local.dart';
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import 'achats/abonnement.dart';
import 'achats/notifications_push.dart';
import 'api/api_client.dart';
import 'api/biometrie.dart';
import 'api/session.dart';
import 'ecrans/accueil_ecran.dart';
import 'ecrans/connexion_ecran.dart';
import 'ecrans/pro_ecran.dart';
import 'ecrans/verrou_ecran.dart';
import 'l10n/langue.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await initializeDateFormatting(); // formats de date de toutes les langues
  final langue = Langue();
  await langue.charger();
  final api = ApiClient();
  await api.charger();
  final biometrie = Biometrie(api);
  await biometrie.charger();
  final session = Session(api, langue)..biometrie = biometrie;
  final abonnement = Abonnement(api)..demarrer();
  // Push : un message reçu (paiement refusé, renouvellement…) recharge l'état de l'abonnement
  session.push = NotificationsPush(api, auMessage: () {
    if (api.connecte) abonnement.charger().catchError((_) {});
  });
  runApp(
    MultiProvider(
      providers: [
        Provider<ApiClient>.value(value: api),
        ChangeNotifierProvider<Langue>.value(value: langue),
        ChangeNotifierProvider<Session>.value(value: session),
        ChangeNotifierProvider<Biometrie>.value(value: biometrie),
        ChangeNotifierProvider<Abonnement>.value(value: abonnement),
      ],
      child: const CarsCostsApp(),
    ),
  );
  await session.demarrer();
}

class CarsCostsApp extends StatelessWidget {
  const CarsCostsApp({super.key});

  static const _locales = {
    'fr': Locale('fr', 'BE'),
    'nl': Locale('nl', 'BE'),
    'en': Locale('en', 'GB'),
    'de': Locale('de'),
    'es': Locale('es'),
    'it': Locale('it'),
    'el': Locale('el'),
  };

  @override
  Widget build(BuildContext context) {
    // Changement de langue : l'application est reconstruite entièrement (tous les textes passent par t()).
    final langue = context.watch<Langue>();
    final code = langue.code;
    return MaterialApp(
      key: ValueKey(langue.cle),
      title: 'CarsCosts',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(colorSchemeSeed: const Color(0xFF1E3A8A), useMaterial3: true),
      darkTheme: ThemeData(colorSchemeSeed: const Color(0xFF1E3A8A), brightness: Brightness.dark, useMaterial3: true),
      locale: _locales[code],
      supportedLocales: _locales.values,
      // Textes de Flutter, Material et Cupertino (material_ui)
      localizationsDelegates: GlobalMaterialLocalizations.delegates,
      // Paquets qui importent encore package:flutter/material.dart (fl_chart, flutter_map…) : thème et
      // traductions transmis à leurs widgets
      builder: (context, child) => MaterialUiCompatibilityBridge(child: CacheApercu(child: child!)),
      home: const Racine(),
    );
  }
}

/// Écran de connexion, de déverrouillage ou accueil selon la session.
class Racine extends StatefulWidget {
  const Racine({super.key});

  @override
  State<Racine> createState() => _RacineState();
}

class _RacineState extends State<Racine> with WidgetsBindingObserver {
  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    super.dispose();
  }

  /// Retour après un moment en arrière-plan : verrouillage
  @override
  void didChangeAppLifecycleState(AppLifecycleState etat) {
    final biometrie = context.read<Biometrie>();
    if (etat == AppLifecycleState.paused || etat == AppLifecycleState.hidden) biometrie.arrierePlan();
    if (etat == AppLifecycleState.resumed) biometrie.premierPlan(context.read<Session>().connecte);
  }

  /// Après une connexion par mot de passe : proposer Face ID / empreinte (une seule fois)
  Future<void> _proposerBiometrie() async {
    final session = context.read<Session>();
    final biometrie = context.read<Biometrie>();
    session.connexionParMotDePasse = false;
    if (!biometrie.disponible || biometrie.active || biometrie.proposee) return;
    await biometrie.marquerProposee();
    if (!mounted) return;
    final oui = await showDialog<bool>(
      context: context,
      builder: (c) => AlertDialog(
        icon: Icon(biometrie.methode == 'Face ID' ? Icons.face : Icons.fingerprint),
        title: Text(t('Activer {methode} ?', {'methode': biometrie.methode})),
        content: Text(t('La prochaine fois, ouvrez CarsCosts avec {methode} au lieu du mot de passe.',
            {'methode': biometrie.methode})),
        actions: [
          TextButton(onPressed: () => Navigator.pop(c, false), child: Text(t('Plus tard'))),
          FilledButton(onPressed: () => Navigator.pop(c, true), child: Text(t('Activer'))),
        ],
      ),
    );
    if (oui == true) await biometrie.activer(true);
  }

  @override
  Widget build(BuildContext context) {
    final session = context.watch<Session>();
    final biometrie = context.watch<Biometrie>();
    if (!session.pret) return const Scaffold(body: Center(child: CircularProgressIndicator()));
    if (!session.connecte) return const ConnexionEcran();
    if (biometrie.verrouille) return const VerrouEcran();
    if (session.connexionParMotDePasse) {
      WidgetsBinding.instance.addPostFrameCallback((_) {
        if (mounted && session.connexionParMotDePasse) _proposerBiometrie();
      });
    }
    if (session.pro) return const ProAccueilEcran();     // compte d'une société de dBSolution
    return const AccueilEcran();
  }
}


/// Aperçu masqué dans le sélecteur d'applications (iPhone, Android) : au-dessus de tous les écrans et
/// dialogues, dès que l'application n'est plus au premier plan.
class CacheApercu extends StatefulWidget {
  const CacheApercu({super.key, required this.child});

  final Widget child;

  @override
  State<CacheApercu> createState() => _CacheApercuState();
}

class _CacheApercuState extends State<CacheApercu> with WidgetsBindingObserver {
  static final bool _mobile = Platform.isIOS || Platform.isAndroid;
  bool _cache = false;

  @override
  void initState() {
    super.initState();
    if (_mobile) WidgetsBinding.instance.addObserver(this);
  }

  @override
  void dispose() {
    if (_mobile) WidgetsBinding.instance.removeObserver(this);
    super.dispose();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState etat) {
    final cacher = etat != AppLifecycleState.resumed;
    if (cacher != _cache) setState(() => _cache = cacher);
  }

  @override
  Widget build(BuildContext context) {
    if (!_cache) return widget.child;
    final theme = Theme.of(context);
    return Stack(children: [
      widget.child,
      Positioned.fill(
        child: ColoredBox(
          color: theme.colorScheme.surface,
          child: Center(child: Icon(Icons.directions_car_filled, size: 72, color: theme.colorScheme.primary)),
        ),
      ),
    ]);
  }
}
