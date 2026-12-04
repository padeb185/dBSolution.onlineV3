import 'package:material_ui/material_ui.dart';

import '../l10n/langue.dart';
import '../modeles/paiement.dart';
import '../modeles/pays.dart';

/// Compte bancaire + BIC, contrôlés pendant la saisie (mêmes règles que le serveur) :
/// IBAN (Europe, Maghreb, Moyen-Orient, Émirats, Brésil…), ou compte hors IBAN précédé du code pays
/// (US 021000021 123456789, CA 12345-003-1234567, MX + CLABE, AR + CBU, CN + compte) ou rattaché au pays du BIC.
class ChampCompteBancaire extends StatelessWidget {
  const ChampCompteBancaire({
    super.key,
    required this.compte,
    required this.bic,
    this.libelle,
    this.erreurCompte,
    this.erreurBic,
    this.actif = true,
  });

  final TextEditingController compte;
  final TextEditingController bic;
  final String? libelle;
  final String? erreurCompte;
  final String? erreurBic;
  final bool actif;

  @override
  Widget build(BuildContext context) {
    return AnimatedBuilder(
      animation: Listenable.merge([compte, bic]),
      builder: (context, _) {
        final saisie = compte.text.trim();
        final a = analyserCompte(saisie, bic: bic.text);
        // Erreur affichée une fois le numéro assez long (pas pendant les premiers caractères)
        final enCours = saisie.replaceAll(RegExp(r'[^A-Za-z0-9]'), '').length < 8;
        final erreur = erreurCompte ?? (saisie.isEmpty || a.valide || enCours ? null : a.erreur);
        final aide = saisie.isEmpty
            ? t('IBAN, ou code pays devant un compte hors IBAN : US 021000021 123456789, CA 12345-003-1234567, MX + CLABE…')
            : a.valide
                ? '✓ ${a.libelle}${a.pays.isEmpty ? '' : ' · ${paysImmatriculation[a.pays] ?? a.pays}'} · ${formaterCompte(a.normalise)}'
                : (a.pays.isNotEmpty ? formatCompte(a.pays) : null);
        return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Padding(
            padding: const EdgeInsets.only(bottom: 12),
            child: TextField(
              controller: compte,
              enabled: actif,
              textCapitalization: TextCapitalization.characters,
              autocorrect: false,
              decoration: InputDecoration(
                labelText: libelle ?? t('Compte bancaire (IBAN ou compte)'),
                helperText: aide,
                helperMaxLines: 3,
                errorText: erreur,
                errorMaxLines: 3,
                border: const OutlineInputBorder(),
                suffixIcon: saisie.isEmpty
                    ? null
                    : Icon(a.valide ? Icons.check_circle : Icons.error_outline,
                        color: a.valide ? Colors.green : (enCours ? Colors.grey : Colors.red)),
              ),
            ),
          ),
          Padding(
            padding: const EdgeInsets.only(bottom: 12),
            child: TextField(
              controller: bic,
              enabled: actif,
              textCapitalization: TextCapitalization.characters,
              autocorrect: false,
              decoration: InputDecoration(
                labelText: t('BIC / SWIFT'),
                helperText: t('Facultatif avec un IBAN ; hors IBAN, il indique le pays de la banque.'),
                helperMaxLines: 2,
                errorText: erreurBic ?? _erreurBicLocale(bic.text),
                border: const OutlineInputBorder(),
              ),
            ),
          ),
        ]);
      },
    );
  }
}

/// Erreur de format du BIC une fois 8 caractères saisis (fonction de paiement.dart : le champ
/// `erreurBic` du widget porte le même nom, d'où cette fonction hors de la classe)
String? _erreurBicLocale(String texte) => normaliserBic(texte).length < 8 ? null : erreurBic(texte);

/// Contrôle d'une carte (bancaire ou carburant) sur l'appareil : réseau, longueur, clé de Luhn.
/// Le numéro complet n'est jamais envoyé : [onValide] reçoit les 4 derniers chiffres et le code du réseau.
class ChampControleCarte extends StatefulWidget {
  const ChampControleCarte({super.key, required this.onValide, this.reseauActuel});

  final void Function(String fin, String reseau) onValide;
  final String? reseauActuel;

  @override
  State<ChampControleCarte> createState() => ChampControleCarteState();
}

class ChampControleCarteState extends State<ChampControleCarte> {
  final _c = TextEditingController();

  /// Erreur du numéro saisi (null : vide ou correct) — vérifiée avant l'enregistrement
  String? get erreur => _c.text.trim().isEmpty ? null : analyserCarte(_c.text).erreur;

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final saisie = _c.text.trim();
    final a = analyserCarte(saisie);
    final complet = (a.reseau?.longueurs.contains(a.numero.length) ?? false) || a.numero.length >= 19;
    final reseau = a.reseau?.libelle ?? libelleReseau(widget.reseauActuel);
    return Padding(
      padding: const EdgeInsets.only(bottom: 14),
      child: TextFormField(
        controller: _c,
        keyboardType: TextInputType.number,
        autocorrect: false,
        enableSuggestions: false,
        decoration: InputDecoration(
          labelText: t('Numéro complet (contrôle)'),
          helperText: saisie.isEmpty
              ? t('Facultatif : réseau, longueur et clé de Luhn contrôlés sur votre téléphone. '
                  'Seuls les 4 derniers chiffres et le réseau sont enregistrés.')
              : a.valide
                  ? '✓ $reseau · •••• ${a.fin}'
                  : (reseau.isEmpty ? null : reseau),
          helperMaxLines: 3,
          errorText: saisie.isEmpty || a.valide || !complet ? null : a.erreur,
          errorMaxLines: 3,
          border: const OutlineInputBorder(),
          prefixIcon: const Icon(Icons.credit_card),
          suffixIcon: saisie.isEmpty
              ? null
              : Icon(a.valide ? Icons.check_circle : Icons.error_outline,
                  color: a.valide ? Colors.green : (complet ? Colors.red : Colors.grey)),
        ),
        validator: (_) => erreur,
        onChanged: (v) {
          final groupe = grouperCarte(v);
          if (groupe != v) {
            _c.value = TextEditingValue(text: groupe, selection: TextSelection.collapsed(offset: groupe.length));
          }
          final r = analyserCarte(_c.text);
          if (r.valide) widget.onValide(r.fin, r.reseau?.code ?? '');
          setState(() {});
        },
      ),
    );
  }
}
