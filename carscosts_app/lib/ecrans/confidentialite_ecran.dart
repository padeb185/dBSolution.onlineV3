import 'package:material_ui/material_ui.dart';
import 'package:url_launcher/url_launcher.dart';

import '../config.dart';
import '../l10n/langue.dart';

/// Confidentialité : pas de cookies, ce qui est gardé sur le téléphone et sur le serveur, services tiers,
/// autorisations, droits de l'utilisateur et lien vers la politique de confidentialité complète.
class ConfidentialiteEcran extends StatelessWidget {
  const ConfidentialiteEcran({super.key});

  /// Page publique de la politique de confidentialité (même serveur que l'API).
  static Uri politiqueUri() {
    final base = Uri.parse(apiUrl);
    return base.replace(path: '/${Langue.courante}/connexion/confidentialite-app/');
  }

  Future<void> _ouvrirPolitique(BuildContext context) async {
    final ok = await launchUrl(politiqueUri(), mode: LaunchMode.externalApplication);
    if (!ok && context.mounted) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(t('Impossible d\'ouvrir la page.'))));
    }
  }

  Widget _section(BuildContext context, IconData icone, String titre, List<String> lignes) {
    final style = Theme.of(context).textTheme;
    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 16, 16, 0),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(children: [
            Icon(icone, color: Theme.of(context).colorScheme.primary),
            const SizedBox(width: 10),
            Expanded(child: Text(titre, style: style.titleMedium)),
          ]),
          const SizedBox(height: 8),
          for (final l in lignes)
            Padding(
              padding: const EdgeInsets.only(left: 34, bottom: 6),
              child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                const Text('•  '),
                Expanded(child: Text(l, style: style.bodyMedium)),
              ]),
            ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(t('Confidentialité'))),
      body: ListView(
        padding: const EdgeInsets.only(bottom: 32),
        children: [
          _section(context, Icons.cookie_outlined, t('Pas de cookies'), [
            t('L\'application n\'utilise ni cookies, ni publicité, ni outil de statistiques ou de suivi.'),
          ]),
          _section(context, Icons.phone_iphone, t('Sur votre téléphone'), [
            t('Dans le stockage chiffré de l\'appareil : votre jeton de connexion, la langue choisie et vos réglages de déverrouillage biométrique.'),
            t('Ces données sont effacées quand vous vous déconnectez ou supprimez l\'application.'),
          ]),
          _section(context, Icons.cloud_outlined, t('Sur les serveurs de CarsCosts'), [
            t('Votre compte (e-mail, nom, téléphone) et ce que vous saisissez : véhicules, pleins, entretiens, dépenses, documents et photos.'),
            t('Ces données servent uniquement à faire fonctionner l\'application ; elles ne sont ni vendues ni utilisées pour de la publicité.'),
          ]),
          _section(context, Icons.hub_outlined, t('Services tiers'), [
            t('OpenStreetMap : affiche les fonds de carte (reçoit l\'adresse IP du téléphone).'),
            t('Overpass (OpenStreetMap) : recherche des stations et garages autour de la position choisie, via nos serveurs, sans votre identité.'),
            t('Firebase Cloud Messaging (Google) : envoie les notifications (reçoit un identifiant de l\'appareil).'),
            t('App Store et Google Play : gèrent les abonnements et les paiements.'),
            t('Anthropic (Claude) : lit la photo d\'un ticket de carburant quand vous utilisez la lecture automatique.'),
            t('Brevo : envoie les e-mails (réinitialisation du mot de passe, rappels).'),
          ]),
          _section(context, Icons.verified_user_outlined, t('Autorisations'), [
            t('Localisation : seulement quand vous ouvrez la carte, pour chercher autour de vous.'),
            t('Appareil photo : scan du VIN, photos des tickets et des documents.'),
            t('Notifications : rappels d\'entretien et d\'échéances. Modifiables à tout moment dans les réglages du téléphone.'),
          ]),
          _section(context, Icons.gavel_outlined, t('Vos droits'), [
            t('Vous pouvez consulter et corriger vos données dans l\'application, et supprimer votre compte et toutes ses données dans Réglages › Supprimer mon compte.'),
            t('Pour toute autre demande (accès, portabilité, opposition), contactez-nous à l\'adresse indiquée dans la politique de confidentialité.'),
          ]),
          Padding(
            padding: const EdgeInsets.fromLTRB(16, 24, 16, 0),
            child: FilledButton.icon(
              icon: const Icon(Icons.open_in_new),
              label: Text(t('Politique de confidentialité complète')),
              onPressed: () => _ouvrirPolitique(context),
            ),
          ),
        ],
      ),
    );
  }
}
