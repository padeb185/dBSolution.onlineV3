import 'dart:io';

import 'package:file_picker/file_picker.dart';
import 'package:image_picker/image_picker.dart';
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../api/api_client.dart';
import '../l10n/langue.dart';
import '../l10n/unites.dart';
import '../modeles/ressources.dart';
import '../modeles/stations.dart';
import '../modeles/tva.dart';
import '../widgets/champ_compte.dart';
import '../widgets/champ_pays.dart';
import '../widgets/fichiers.dart';
import '../widgets/format.dart';
import '../widgets/saisie_montant.dart';

bool get estMobile => Platform.isIOS || Platform.isAndroid;

/// Formulaire générique (création / modification) d'une ressource rattachée à un véhicule.
class FormulaireEcran extends StatefulWidget {
  const FormulaireEcran(
      {super.key, required this.ressource, required this.vehiculeId, this.element, this.vehicule, this.initiales});

  final Ressource ressource;

  /// Véhicule de la ressource (vide : ressource du compte, ex. cartes carburant)
  final String vehiculeId;

  /// Valeurs proposées à la création (ex. carte choisie depuis « Utiliser la carte »)
  final Map<String, dynamic>? initiales;

  /// Véhicule (énergie : carburant proposé pour un nouveau plein)
  final Map<String, dynamic>? vehicule;
  final Map<String, dynamic>? element; // null : création

  @override
  State<FormulaireEcran> createState() => _FormulaireEcranState();
}

class _FormulaireEcranState extends State<FormulaireEcran> {
  final _cle = GlobalKey<FormState>();
  final Map<String, dynamic> _valeurs = {};
  final Map<String, TextEditingController> _textes = {};
  final Map<String, String> _fichiers = {}; // champ → chemin local choisi
  Map<String, String> _erreurs = {};
  bool _envoi = false;

  /// Pleins et recharges : station avec logo et ajout assisté par photo du ticket
  bool get _avecStation => widget.ressource.chemin == 'pleins' || widget.ressource.chemin == 'recharges';
  String get _typeStation => Stations.typeDe(widget.ressource.chemin);
  final _focusStation = FocusNode();
  bool _lecture = false;
  int _versionChamps = 0;   // reconstruit les champs avec recherche après un remplissage automatique

  /// Choix chargés depuis l'API (Champ.choixDistants) : champ → {code: libellé}
  final Map<String, Map<String, String>> _choixCharges = {};

  /// Familles des choix distants (maintenance : code → famille), pour regrouper la liste
  final Map<String, Map<String, String>> _famillesCharges = {};

  bool get _modification => widget.element != null;

  Future<void> _chargerChoix(Champ c) async {
    try {
      final r = await context.read<ApiClient>().get(c.choixDistants!.replaceAll('{vehicule}', widget.vehiculeId));
      if (!mounted) return;
      final liste = [for (final e in r as List) Map<String, dynamic>.from(e as Map)];
      setState(() {
        _choixCharges[c.nom] = {for (final e in liste) '${e['code']}': '${e['libelle']}'};
        // Valeur enregistrée absente de la liste (ancienne saisie libre) : gardée comme option
        final actuelle = _valeurs[c.nom];
        if (actuelle is String && actuelle.isNotEmpty && !_choixCharges[c.nom]!.containsKey(actuelle)) {
          _choixCharges[c.nom]![actuelle] = actuelle;
        }
        if (liste.any((e) => e['famille'] != null)) {
          _famillesCharges[c.nom] = {for (final e in liste) '${e['code']}': '${e['famille'] ?? 'autres'}'};
        }
      });
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  /// Unités du véhicule (km / mi, L / gal) : conversion à l'affichage et à l'enregistrement
  Unites get _unites => Unites.de(widget.vehicule);

  bool _estDistance(Champ c) => c.suffixe == 'km';

  /// Carburant du plein (recharge : électricité, quantité en kWh, jamais convertie en gallons)
  String? get _carburant =>
      widget.ressource.chemin == 'recharges' ? 'electricite' : _valeurs['carburant'] as String?;

  /// Valeur du serveur (km, litres) → texte dans l'unité du véhicule
  String _texteInitial(Champ c, dynamic existant) {
    final montant = formateursMontant(c.nom, c.suffixe) != null;
    if (existant == null) return montant ? texteMontant(c.parDefaut) : (c.parDefaut ?? '').toString();
    final v = enDouble(existant);
    if (montant && v != null) return texteMontant(v);
    if (v == null) return existant.toString();
    if (_estDistance(c) && _unites.miles) return _unites.depuisKm(v).round().toString();
    if (c.nom == 'quantite') {
      final q = _unites.depuisQuantite(v, widget.ressource.chemin == 'recharges' ? 'electricite' : widget.element?['carburant'] as String?);
      return q.toStringAsFixed(2).replaceFirst(RegExp(r'\.?0+$'), '');
    }
    return existant.toString();
  }

  @override
  void initState() {
    super.initState();
    for (final c in widget.ressource.champs) {
      var existant = widget.element?[c.nom] ?? widget.initiales?[c.nom];
      // Choix : codes en texte (clé étrangère renvoyée en nombre par l'API)
      if (c.type == TypeChamp.choix && existant is num) existant = existant.toString();
      if (c.estFichier) continue;
      if (c.type == TypeChamp.texte || c.type == TypeChamp.entier || c.type == TypeChamp.decimal) {
        _textes[c.nom] = TextEditingController(text: _texteInitial(c, existant));
      } else if (c.type == TypeChamp.date) {
        _valeurs[c.nom] = existant ?? (c.obligatoire ? dateIso(DateTime.now()) : null);
      } else {
        _valeurs[c.nom] = existant ?? c.parDefaut;
      }
    }
    if (_avecStation) {
      Stations.charger(context.read<ApiClient>(), _typeStation).then((_) {
        if (mounted) setState(() {});
      }, onError: (Object _) {}); // liste indisponible : saisie libre, sans logo
    }
    // Carte : réseau (Visa, carte carburant…) déduit du numéro complet contrôlé sur l'appareil
    if (widget.ressource.chemin == 'cartes') _valeurs['reseau'] = widget.element?['reseau'] ?? '';
    if (widget.ressource.champs.any((c) => c.nom == 'carburant') && _valeurs['carburant'] == null) {
      _valeurs['carburant'] = carburantParDefaut(widget.vehicule?['energie'] as String?);
    }
    // Plein : pays de la station (par défaut celui de la plaque) et taux de TVA de ce pays
    if (widget.ressource.champs.any((c) => c.nom == 'pays') && _valeurs['pays'] == null) {
      _valeurs['pays'] = (widget.vehicule?['pays_immatriculation'] as String?)?.toUpperCase() ?? 'BE';
    }
    final taux = _textes['taux_tva'];
    if (taux != null && taux.text.isEmpty && !_modification) _proposerTaux();
    for (final c in widget.ressource.champs) {
      if (c.choixDistants != null) _chargerChoix(c);
    }
    // Entretien : total = pièces + main-d'œuvre (mis à jour pendant la saisie)
    final pieces = _textes['pieces'], mo = _textes['main_oeuvre'];
    if (pieces != null && mo != null && _textes['montant'] != null) {
      pieces.addListener(_calculerTotal);
      mo.addListener(_calculerTotal);
    }
  }

  void _calculerTotal() {
    double? lire(TextEditingController c) => double.tryParse(c.text.trim().replaceAll(',', '.'));
    final p = lire(_textes['pieces']!), m = lire(_textes['main_oeuvre']!);
    if (p == null && m == null) return;
    final total = (p ?? 0) + (m ?? 0);
    _textes['montant']!.text = texteMontant(total);
  }

  /// Assurance : prime mensuelle → prime annuelle (× 12), prime annuelle → prime mensuelle (÷ 12).
  Widget _primes() {
    final montant = _textes['montant'];
    final mode = _valeurs['mode_paiement'];
    if (montant == null || (mode != 'mensuel' && mode != 'annuel')) return const SizedBox.shrink();
    return AnimatedBuilder(
      animation: montant,
      builder: (context, _) {
        final v = double.tryParse(montant.text.trim().replaceAll(',', '.'));
        if (v == null) return const SizedBox.shrink();
        return Padding(
          padding: const EdgeInsets.only(left: 12, top: 4),
          child: Text(
            mode == 'mensuel'
                ? t('Prime annuelle : {montant}', {'montant': euros(v * 12)})
                : t('Prime mensuelle : {montant}', {'montant': euros(v / 12)}),
            style: Theme.of(context).textTheme.bodySmall?.copyWith(fontWeight: FontWeight.w600),
          ),
        );
      },
    );
  }

  /// Maintenance : pièces / main-d'œuvre TVAC et total (mis à jour pendant la saisie).
  /// Choix regroupés par famille (titres non sélectionnables), familles puis types par ordre alphabétique ;
  /// « Autres » en dernier.
  List<DropdownMenuItem<String>> _itemsParFamille(Map<String, String> options, Map<String, String> familles) {
    final libelles = famillesMaintenance;
    String nomFamille(String f) => libelles[f] ?? f;
    final groupes = <String, List<MapEntry<String, String>>>{};
    for (final e in options.entries) {
      groupes.putIfAbsent(familles[e.key] ?? 'autres', () => []).add(e);
    }
    final ordre = groupes.keys.toList()
      ..sort((a, b) => a == 'autres'
          ? 1
          : b == 'autres'
              ? -1
              : normaliserRecherche(nomFamille(a)).compareTo(normaliserRecherche(nomFamille(b))));
    final style = Theme.of(context).textTheme.labelLarge?.copyWith(
        color: Theme.of(context).colorScheme.primary, fontWeight: FontWeight.bold);
    return [
      for (final f in ordre) ...[
        DropdownMenuItem<String>(
            value: '#$f', enabled: false, child: Text(nomFamille(f).toUpperCase(), style: style)),
        for (final e in groupes[f]!
          ..sort((a, b) => normaliserRecherche(a.value).compareTo(normaliserRecherche(b.value))))
          DropdownMenuItem<String>(
            value: e.key,
            child: Padding(
              padding: const EdgeInsets.only(left: 12),
              child: Text(e.value, overflow: TextOverflow.ellipsis),
            ),
          ),
      ],
    ];
  }

  /// Libellé du montant selon le mode de paiement (prime mensuelle / annuelle)
  Champ _champMontantPrime(Champ c) => switch (_valeurs['mode_paiement']) {
        'mensuel' => Champ(c.nom, t('Prime mensuelle'), c.type, suffixe: c.suffixe),
        'annuel' => Champ(c.nom, t('Prime annuelle'), c.type, suffixe: c.suffixe),
        _ => c,
      };

  Widget _totauxMaintenance() {
    final pieces = _textes['pieces_htva'], mo = _textes['main_oeuvre_htva'], taux = _textes['taux_tva'];
    if (pieces == null || mo == null || taux == null) return const SizedBox.shrink();
    return AnimatedBuilder(
      animation: Listenable.merge([pieces, mo, taux]),
      builder: (context, _) {
        double lire(TextEditingController c) => double.tryParse(c.text.trim().replaceAll(',', '.')) ?? 0;
        final tx = lire(taux) / 100;
        final p = lire(pieces), m = lire(mo);
        final style = Theme.of(context).textTheme.bodySmall;
        final gras = style?.copyWith(fontWeight: FontWeight.bold);
        TableRow ligne(String libelle, double htva, {bool total = false}) => TableRow(children: [
              Padding(padding: const EdgeInsets.symmetric(vertical: 3), child: Text(libelle, style: total ? gras : style)),
              Text(euros(htva), textAlign: TextAlign.right, style: total ? gras : style),
              Text(euros(htva * tx), textAlign: TextAlign.right, style: total ? gras : style),
              Text(euros(htva * (1 + tx)), textAlign: TextAlign.right, style: total ? gras : style),
            ]);
        return Card(
          margin: const EdgeInsets.only(top: 8),
          child: Padding(
            padding: const EdgeInsets.all(12),
            child: Table(
              columnWidths: const {0: FlexColumnWidth(1.4)},
              children: [
                TableRow(children: [
                  const SizedBox(),
                  Text(t('HTVA'), textAlign: TextAlign.right, style: gras),
                  Text(t('TVA'), textAlign: TextAlign.right, style: gras),
                  Text(t('TVAC'), textAlign: TextAlign.right, style: gras),
                ]),
                ligne(t('Pièces'), p),
                ligne(t('Main-d\'œuvre'), m),
                ligne(t('Total'), p + m, total: true),
              ],
            ),
          ),
        );
      },
    );
  }

  /// Taux de TVA du pays choisi (vide si le pays n'est pas dans la table : à saisir).
  void _proposerTaux() {
    final taux = tvaCarburant[_valeurs['pays']];
    _textes['taux_tva']?.text = taux == null ? '' : nombre(taux, decimales: taux % 1 == 0 ? 0 : 1).replaceAll(' ', '');
  }

  /// Ventilation du montant TVAC : HTVA et TVA (mise à jour pendant la saisie).
  Widget _ventilationTva() {
    final montant = _textes['montant'];
    final taux = _textes['taux_tva'];
    if (montant == null || taux == null) return const SizedBox.shrink();
    return AnimatedBuilder(
      animation: Listenable.merge([montant, taux]),
      builder: (context, _) {
        double? lire(TextEditingController c) => double.tryParse(c.text.trim().replaceAll(',', '.'));
        final v = ventilerTva(lire(montant), lire(taux));
        if (v == null) return const SizedBox.shrink();
        return Padding(
          padding: const EdgeInsets.only(left: 12, top: 4),
          child: Text(t('HTVA {htva} · TVA {tva}', {'htva': euros(v.$1), 'tva': euros(v.$2)}),
              style: Theme.of(context).textTheme.bodySmall),
        );
      },
    );
  }

  @override
  void dispose() {
    for (final t in _textes.values) {
      t.dispose();
    }
    _focusStation.dispose();
    super.dispose();
  }

  // ------------------------------------------------------------------ Ajout assisté (photo du ticket)
  Widget _ajoutAssiste() => Card(
        margin: const EdgeInsets.only(bottom: 16),
        child: Padding(
          padding: const EdgeInsets.all(12),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Row(children: [
              const Icon(Icons.document_scanner_outlined),
              const SizedBox(width: 8),
              Expanded(child: Text(t('Ajout assisté'), style: Theme.of(context).textTheme.titleMedium)),
            ]),
            const SizedBox(height: 6),
            Text(widget.ressource.chemin == 'recharges'
                ? t('Photographiez le ticket ou l\'écran de la borne : date, énergie, montant et réseau sont remplis automatiquement.')
                : t('Photographiez le ticket ou la pompe : date, quantité, montant, carburant et station sont remplis automatiquement.')),
            const SizedBox(height: 10),
            Wrap(spacing: 8, runSpacing: 8, children: [
              FilledButton.tonalIcon(
                onPressed: _lecture ? null : () => _lireTicket(ImageSource.camera),
                icon: const Icon(Icons.photo_camera),
                label: Text(t('Photo du ticket')),
              ),
              OutlinedButton.icon(
                onPressed: _lecture ? null : () => _lireTicket(ImageSource.gallery),
                icon: const Icon(Icons.photo_library_outlined),
                label: Text(t('Galerie')),
              ),
            ]),
            if (_lecture) ...[
              const SizedBox(height: 10),
              const LinearProgressIndicator(),
              const SizedBox(height: 4),
              Text(t('Lecture du ticket…'), style: Theme.of(context).textTheme.bodySmall),
            ],
          ]),
        ),
      );

  Future<void> _lireTicket(ImageSource source) async {
    final image = await ImagePicker().pickImage(source: source, maxWidth: 2000, imageQuality: 85);
    if (image == null || !mounted) return;
    final api = context.read<ApiClient>();
    final messager = ScaffoldMessenger.of(context);
    setState(() {
      _lecture = true;
      // La photo devient la photo du ticket du plein
      if (widget.ressource.champs.any((c) => c.nom == 'ticket')) _fichiers['ticket'] = image.path;
    });
    try {
      final r = Map<String, dynamic>.from(await api.envoyerAvecFichiers(
          'POST', 'lire-ticket/', {'type': _typeStation}, [FichierEnvoi('image', image.path)]) as Map);
      if (!mounted) return;
      var remplis = 0;
      setState(() {
        final date = '${r['date'] ?? ''}';
        if (date.isNotEmpty) {
          _valeurs['date'] = date;
          remplis++;
        }
        final carburant = '${r['carburant'] ?? ''}';
        if (widget.ressource.chemin == 'pleins' && carburantsPlein.containsKey(carburant)) {
          _valeurs['carburant'] = carburant;
          remplis++;
        }
        final quantite = enDouble(r['quantite']);
        if (quantite != null && _textes['quantite'] != null) {
          _textes['quantite']!.text =
              _unites.depuisQuantite(quantite, _carburant).toStringAsFixed(2).replaceFirst(RegExp(r'\.?0+$'), '');
          remplis++;
        }
        final montant = enDouble(r['montant']);
        if (montant != null && _textes['montant'] != null) {
          _textes['montant']!.text = texteMontant(montant);
          remplis++;
        }
        final station = '${r['station'] ?? ''}';
        if (station.isNotEmpty && _textes['station'] != null) {
          _textes['station']!.text = station;
          remplis++;
        }
      });
      messager.showSnackBar(SnackBar(
          content: Text(t('Ticket lu : {n} valeur(s) remplie(s). Vérifiez-les avant d\'enregistrer.', {'n': remplis}))));
    } on ApiException catch (e) {
      messager.showSnackBar(SnackBar(content: Text(e.message)));
    } finally {
      if (mounted) setState(() => _lecture = false);
    }
  }

  /// Station : enseignes de la liste avec leur logo (saisie libre possible)
  Widget _champStation(Champ c) {
    final icone = widget.ressource.chemin == 'recharges' ? Icons.ev_station : Icons.local_gas_station;
    return RawAutocomplete<Station>(
      textEditingController: _textes[c.nom]!,
      focusNode: _focusStation,
      displayStringForOption: (s) => s.nom,
      optionsBuilder: (v) => Stations.filtrer(_typeStation, v.text).take(30),
      onSelected: (_) => setState(() {}),
      fieldViewBuilder: (context, controleur, focus, valider) => AnimatedBuilder(
        animation: controleur,
        builder: (context, _) => TextFormField(
          controller: controleur,
          focusNode: focus,
          textCapitalization: TextCapitalization.words,
          onFieldSubmitted: (_) => valider(),
          decoration: InputDecoration(
            labelText: c.libelle,
            helperText: t('Choisissez l\'enseigne dans la liste ou saisissez un autre nom.'),
            helperMaxLines: 2,
            errorText: _erreurs[c.nom],
            border: const OutlineInputBorder(),
            prefixIcon: Padding(
              padding: const EdgeInsets.all(8),
              child: LogoStation(station: Stations.trouver(_typeStation, controleur.text), taille: 32, icone: icone),
            ),
          ),
        ),
      ),
      optionsViewBuilder: (context, choisir, options) => Align(
        alignment: Alignment.topLeft,
        child: Material(
          elevation: 4,
          borderRadius: BorderRadius.circular(8),
          child: ConstrainedBox(
            constraints: BoxConstraints(maxHeight: 280, maxWidth: MediaQuery.of(context).size.width - 32),
            child: ListView(
              padding: EdgeInsets.zero,
              shrinkWrap: true,
              children: [
                for (final s in options)
                  ListTile(
                    leading: LogoStation(station: s, taille: 32, icone: icone),
                    title: Text(s.nom),
                    subtitle: s.zone.isEmpty ? null : Text(s.zone),
                    onTap: () => choisir(s),
                  ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  // ------------------------------------------------------------------ Pneus conseillés
  /// Pneus du référentiel pour la dimension saisie (ou celle des pneus actuels), homologués par la marque du
  /// véhicule en premier, avec un prix approximatif ; un choix remplit marque, modèle, indices et prix.
  Future<void> _conseilsPneus() async {
    final api = context.read<ApiClient>();
    String texte(String nom) => _textes[nom]?.text.trim() ?? '';
    Map<String, dynamic> r;
    try {
      r = Map<String, dynamic>.from(await api.get('pneus/conseils/', params: {
        'vehicule': widget.vehiculeId,
        if (texte('largeur').isNotEmpty) 'largeur': texte('largeur'),
        if (texte('hauteur').isNotEmpty) 'hauteur': texte('hauteur'),
        if (texte('jante').isNotEmpty) 'jante': texte('jante'),
        if (_valeurs['type_pneus'] != null) 'type': '${_valeurs['type_pneus']}',
      }) as Map);
    } catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('$e')));
      return;
    }
    if (!mounted) return;
    final pneus = [for (final p in (r['pneus'] as List? ?? [])) Map<String, dynamic>.from(p as Map)];
    final nombre = _valeurs['position'] == 'les_deux' ? 4 : 2;
    final choisi = await showModalBottomSheet<Map<String, dynamic>>(
      context: context,
      isScrollControlled: true,
      showDragHandle: true,
      builder: (ctx) => DraggableScrollableSheet(
        expand: false,
        initialChildSize: 0.75,
        builder: (ctx, defilement) => ListView(controller: defilement, padding: const EdgeInsets.all(12), children: [
          Text('${t('Pneus conseillés')} · ${r['dimension']}', style: Theme.of(ctx).textTheme.titleMedium),
          Text(t('{n} pneu(s) dont {h} homologué(s) par {marque}.', {
            'n': '${r['total']}', 'h': '${r['homologues']}', 'marque': '${r['marque'] ?? '—'}'}),
              style: Theme.of(ctx).textTheme.bodySmall),
          if (pneus.isEmpty)
            Padding(padding: const EdgeInsets.all(16), child: Text(t('Aucun pneu de cette dimension dans le référentiel.'))),
          for (final p in pneus)
            Card(
              color: p['homologue'] == true ? Colors.green.shade50 : null,
              child: ListTile(
                onTap: () => Navigator.pop(ctx, p),
                title: Text('${p['manufacturier']} ${p['gamme']}'),
                subtitle: Text([
                  '${p['indice_charge']}${p['indice_vitesse']}',
                  typesPneus[p['type_pneus']] ?? '${p['type_pneus']}',
                  if ((p['homologation'] ?? '').toString().isNotEmpty) '✔ ${p['homologation']}',
                  if ((p['marquages'] ?? '').toString().isNotEmpty) '${p['marquages']}',
                  if ((p['vehicules'] ?? '').toString().isNotEmpty) '${p['vehicules']}',
                ].join(' · ')),
                trailing: p['prix'] == null
                    ? null
                    : Column(mainAxisAlignment: MainAxisAlignment.center, crossAxisAlignment: CrossAxisAlignment.end,
                        children: [
                          Text('≈ ${euros(p['prix'])}', style: const TextStyle(fontWeight: FontWeight.bold)),
                          Text(p['prix_mode'] == 'releve' ? t('constaté') : t('estimé'),
                              style: Theme.of(ctx).textTheme.bodySmall),
                        ]),
              ),
            ),
          const SizedBox(height: 8),
          Text('${t('Prix TVAC par pneu, ordre de grandeur')} – ${r['source_prix'] ?? ''}',
              style: Theme.of(ctx).textTheme.bodySmall),
        ]),
      ),
    );
    if (choisi == null || !mounted) return;
    setState(() {
      // Marque : libellé de la liste des fabricants s'il existe, sinon le nom du référentiel
      final fabricants = _choixCharges['marque'] ?? const <String, String>{};
      final nom = '${choisi['manufacturier']}'.replaceAll('_', ' ').toLowerCase();
      _valeurs['marque'] = fabricants.keys.firstWhere((k) => k.toLowerCase() == nom || (fabricants[k] ?? '').toLowerCase() == nom,
          orElse: () => nom.split(' ').map((m) => m.isEmpty ? m : '${m[0].toUpperCase()}${m.substring(1)}').join(' '));
      _valeurs['type_pneus'] = choisi['type_pneus'];
      _textes['modele']?.text = '${choisi['gamme']}';
      _textes['largeur']?.text = '${choisi['largeur']}';
      _textes['hauteur']?.text = '${choisi['hauteur']}';
      _textes['jante']?.text = '${choisi['jante']}';
      _textes['indice_charge']?.text = '${choisi['indice_charge']}';
      _textes['indice_vitesse']?.text = '${choisi['indice_vitesse']}';
      final prix = enDouble(choisi['prix']);
      if (prix != null && (_textes['prix']?.text.trim().isEmpty ?? false)) {
        _textes['prix']?.text = (prix * nombre).toStringAsFixed(2);   // prix total des pneus du (des) essieu(x)
      }
      _versionChamps++;
    });
    ScaffoldMessenger.of(context).showSnackBar(SnackBar(
        content: Text(t('Pneu choisi ; prix approximatif pour {n} pneus, à corriger avec le prix payé.', {'n': '$nombre'}))));
  }

  // ------------------------------------------------------------------ Envoi
  Future<void> _enregistrer() async {
    if (!_cle.currentState!.validate()) return;
    final api = context.read<ApiClient>();
    final donnees = <String, dynamic>{if (widget.vehiculeId.isNotEmpty) 'vehicule': widget.vehiculeId};
    for (final c in widget.ressource.champs) {
      if (c.estFichier) continue;
      if (_textes.containsKey(c.nom)) {
        final t = _textes[c.nom]!.text.trim().replaceAll(',', '.');
        donnees[c.nom] = t.isEmpty ? null : (c.type == TypeChamp.entier ? int.tryParse(t) : t);
        // Saisie en miles / gallons : envoyée en km / litres
        final n = double.tryParse(t);
        if (n != null && _estDistance(c)) donnees[c.nom] = _unites.versKm(n).round();
        if (n != null && c.nom == 'quantite') {
          donnees[c.nom] = _unites.versQuantite(n, _carburant).toStringAsFixed(2);
        }
        if (c.type == TypeChamp.texte && t.isEmpty) donnees[c.nom] = '';
      } else {
        donnees[c.nom] = _valeurs[c.nom];
      }
    }
    // Carte : seuls les 4 derniers chiffres et le réseau partent au serveur (jamais le numéro complet)
    if (widget.ressource.chemin == 'cartes') donnees['reseau'] = _valeurs['reseau'] ?? '';
    final chemin = _modification
        ? '${widget.ressource.chemin}/${widget.element!['id']}/'
        : '${widget.ressource.chemin}/';
    setState(() {
      _envoi = true;
      _erreurs = {};
    });
    try {
      if (_fichiers.isEmpty) {
        _modification ? await api.patch(chemin, donnees) : await api.post(chemin, donnees);
      } else {
        await api.envoyerAvecFichiers(
          _modification ? 'PATCH' : 'POST',
          chemin,
          donnees,
          [for (final e in _fichiers.entries) FichierEnvoi(e.key, e.value)],
        );
      }
      if (mounted) Navigator.pop(context, true);
    } on ApiException catch (e) {
      if (!mounted) return;
      setState(() => _erreurs = e.champs);
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    } finally {
      if (mounted) setState(() => _envoi = false);
    }
  }

  Future<void> _supprimer() async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(widget.ressource.texteSupprimer),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: Text(t('Annuler'))),
          FilledButton(onPressed: () => Navigator.pop(ctx, true), child: Text(t('Supprimer'))),
        ],
      ),
    );
    if (ok != true || !mounted) return;
    try {
      await context.read<ApiClient>().delete('${widget.ressource.chemin}/${widget.element!['id']}/');
      if (mounted) Navigator.pop(context, true);
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  // ------------------------------------------------------------------ Fichiers
  Future<void> _choisirImage(Champ c, ImageSource source) async {
    final image = await ImagePicker().pickImage(source: source, maxWidth: 2000, imageQuality: 85);
    if (image != null) setState(() => _fichiers[c.nom] = image.path);
  }

  Future<void> _choisirFichier(Champ c) async {
    final resultat = await FilePicker.platform.pickFiles(
      type: FileType.custom,
      allowedExtensions: ['pdf', 'jpg', 'jpeg', 'png', 'heic'],
    );
    final chemin = resultat?.files.single.path;
    if (chemin != null) setState(() => _fichiers[c.nom] = chemin);
  }

  // ------------------------------------------------------------------ Champs
  Widget _champ(Champ c) {
    final erreur = _erreurs[c.nom];
    final decoration = InputDecoration(
      labelText: c.libelle + (c.obligatoire ? ' *' : ''),
      // Quantité d'un plein : unité du carburant choisi (L, kWh, kg)
      suffixText: c.nom == 'quantite' && _valeurs.containsKey('carburant')
          ? _unites.symboleQuantite(_valeurs['carburant'] as String?)
          : (_estDistance(c) ? _unites.symboleDistance : c.suffixe),
      helperText: c.aide,
      helperMaxLines: 2,
      errorText: erreur,
      border: const OutlineInputBorder(),
    );
    switch (c.type) {
      case TypeChamp.texte:
      case TypeChamp.entier:
      case TypeChamp.decimal:
        return TextFormField(
          controller: _textes[c.nom],
          decoration: decoration,
          keyboardType: c.type == TypeChamp.texte
              ? TextInputType.text
              : TextInputType.numberWithOptions(decimal: c.type == TypeChamp.decimal),
          inputFormatters: c.type == TypeChamp.decimal ? formateursMontant(c.nom, c.suffixe) : null,
          validator: (v) => c.obligatoire && (v == null || v.trim().isEmpty) ? t('Champ obligatoire') : null,
        );
      case TypeChamp.date:
        final valeur = _valeurs[c.nom] as String?;
        return InkWell(
          onTap: () async {
            final choisie = await showDatePicker(
              context: context,
              initialDate: DateTime.tryParse(valeur ?? '') ?? DateTime.now(),
              firstDate: DateTime(1950),
              lastDate: DateTime(2100),
            );
            if (choisie != null) setState(() => _valeurs[c.nom] = dateIso(choisie));
          },
          child: InputDecorator(
            decoration: decoration.copyWith(
              suffixIcon: valeur != null && !c.obligatoire
                  ? IconButton(
                      icon: const Icon(Icons.clear),
                      onPressed: () => setState(() => _valeurs[c.nom] = null),
                    )
                  : const Icon(Icons.calendar_today),
            ),
            child: Text(valeur == null ? '—' : dateFr(valeur)),
          ),
        );
      case TypeChamp.booleen:
        return SwitchListTile(
          contentPadding: EdgeInsets.zero,
          title: Text(c.libelle),
          subtitle: c.aide == null ? null : Text(c.aide!),
          value: _valeurs[c.nom] == true,
          onChanged: (v) => setState(() => _valeurs[c.nom] = v),
        );
      case TypeChamp.choix when c.nom == 'pays':
        // Pays : saisie filtrée (« Lu » → Luxembourg)
        return ChampPays(
          valeur: _valeurs[c.nom] as String?,
          libelle: c.libelle + (c.obligatoire ? ' *' : ''),
          erreur: erreur,
          onChanged: (code) => setState(() {
            _valeurs[c.nom] = code;
            _proposerTaux();
          }),
        );
      case TypeChamp.choix:
        final options = c.choixDistants != null ? (_choixCharges[c.nom] ?? <String, String>{}) : c.choix;
        if (c.recherche) return _champRecherche(c, options, decoration);
        return DropdownButtonFormField<String>(
          // Choix distants : reconstruit une fois la liste chargée (la valeur doit exister dans la liste)
          key: ValueKey('${c.nom}-${options.length}-$_versionChamps'),
          initialValue: options.containsKey(_valeurs[c.nom]) ? _valeurs[c.nom] as String? : null,
          isExpanded: true,
          decoration: decoration,
          menuMaxHeight: 420,
          items: [
            if (!c.obligatoire) const DropdownMenuItem(value: null, child: Text('—')),
            if (_famillesCharges[c.nom] == null)
              for (final e in options.entries)
                DropdownMenuItem(value: e.key, child: Text(e.value, overflow: TextOverflow.ellipsis))
            else
              ..._itemsParFamille(options, _famillesCharges[c.nom]!),
          ],
          onChanged: (v) => setState(() {
            _valeurs[c.nom] = v;
            if (c.nom == 'pays') _proposerTaux();
          }),
          validator: (v) => c.obligatoire && v == null ? t('Champ obligatoire') : null,
        );
      case TypeChamp.image:
      case TypeChamp.fichier:
        return _champFichier(c, erreur);
    }
  }

  /// Choix avec recherche : on tape les premières lettres, la liste se réduit (début de mot d'abord).
  Widget _champRecherche(Champ c, Map<String, String> options, InputDecoration decoration) {
    String norm(String x) => x.toLowerCase().trim();
    final actuelle = _valeurs[c.nom] as String?;
    return Autocomplete<String>(
      key: ValueKey('${c.nom}-$_versionChamps'),
      initialValue: TextEditingValue(text: actuelle == null ? '' : (options[actuelle] ?? actuelle)),
      displayStringForOption: (code) => options[code] ?? code,
      optionsBuilder: (saisie) {
        final q = norm(saisie.text);
        if (q.isEmpty) return options.keys;
        final debut = [for (final e in options.entries) if (norm(e.value).startsWith(q)) e.key];
        final mot = [
          for (final e in options.entries)
            if (!debut.contains(e.key) && norm(e.value).split(RegExp(r'[\s\-]')).any((m) => m.startsWith(q))) e.key
        ];
        return [...debut, ...mot];
      },
      onSelected: (code) => setState(() => _valeurs[c.nom] = code),
      fieldViewBuilder: (context, controller, focus, onSubmit) => TextFormField(
        controller: controller,
        focusNode: focus,
        decoration: decoration.copyWith(suffixIcon: const Icon(Icons.arrow_drop_down)),
        textCapitalization: TextCapitalization.words,
        onChanged: (texte) {
          // Libellé exact de la liste → son code ; sinon le texte saisi (marque hors liste)
          final q = norm(texte);
          final code = options.entries.where((e) => norm(e.value) == q).map((e) => e.key).firstOrNull;
          _valeurs[c.nom] = q.isEmpty ? null : (code ?? texte.trim());
        },
        onFieldSubmitted: (_) => onSubmit(),
        validator: (v) => c.obligatoire && (v == null || v.trim().isEmpty) ? t('Champ obligatoire') : null,
      ),
    );
  }

  Widget _champFichier(Champ c, String? erreur) {
    final local = _fichiers[c.nom];
    final distant = widget.element?[c.nom] as String?;
    final image = c.type == TypeChamp.image;
    return InputDecorator(
      decoration: InputDecoration(labelText: c.libelle, errorText: erreur, border: const OutlineInputBorder()),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          if (local != null)
            image
                ? ClipRRect(
                    borderRadius: BorderRadius.circular(8),
                    child: Image.file(File(local), height: 160, fit: BoxFit.cover),
                  )
                : Text(local.split(Platform.pathSeparator).last)
          else if (distant != null)
            image ? ImageProtegee(url: distant, hauteur: 160) : OuvrirFichierBouton(url: distant),
          Wrap(
            spacing: 8,
            children: [
              if (image && estMobile)
                OutlinedButton.icon(
                  onPressed: () => _choisirImage(c, ImageSource.camera),
                  icon: const Icon(Icons.photo_camera),
                  label: Text(t('Photo')),
                ),
              if (image)
                OutlinedButton.icon(
                  onPressed: () => _choisirImage(c, ImageSource.gallery),
                  icon: const Icon(Icons.photo_library),
                  label: Text(estMobile ? t('Galerie') : t('Choisir une image')),
                )
              else ...[
                if (estMobile)
                  OutlinedButton.icon(
                    onPressed: () => _choisirImage(c, ImageSource.camera),
                    icon: const Icon(Icons.document_scanner),
                    label: Text(t('Photographier')),
                  ),
                OutlinedButton.icon(
                  onPressed: () => _choisirFichier(c),
                  icon: const Icon(Icons.attach_file),
                  label: Text(t('Choisir un fichier')),
                ),
              ],
            ],
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final r = widget.ressource;
    return Scaffold(
      appBar: AppBar(
        title: Text(_modification ? r.titreModifier : r.titreNouveau),
        actions: [
          if (_modification) IconButton(icon: const Icon(Icons.delete_outline), onPressed: _supprimer),
        ],
      ),
      body: Form(
        key: _cle,
        child: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            if (_avecStation) _ajoutAssiste(),
            for (final c in r.champs)
              Padding(
                padding: const EdgeInsets.only(bottom: 14),
                child: c.nom == 'station' && _avecStation
                    ? _champStation(c)
                    : c.nom == 'numero_fin' && r.chemin == 'cartes'
                    ? Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        ChampControleCarte(
                          reseauActuel: _valeurs['reseau'] as String?,
                          onValide: (fin, reseau) {
                            _textes['numero_fin']?.text = fin;
                            setState(() => _valeurs['reseau'] = reseau);
                          },
                        ),
                        _champ(c),
                      ])
                    : c.nom == 'indice_vitesse' && r.chemin == 'pneus'
                    ? Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        _champ(c),
                        const SizedBox(height: 8),
                        OutlinedButton.icon(
                          onPressed: _conseilsPneus,
                          icon: const Icon(Icons.verified_outlined),
                          label: Text(t('Pneus conseillés et prix approximatif')),
                        ),
                      ])
                    : c.nom == 'taux_tva'
                    ? Column(crossAxisAlignment: CrossAxisAlignment.start,
                        children: [_champ(c), _ventilationTva(), _totauxMaintenance()])
                    : c.nom == 'montant' && r.champs.any((x) => x.nom == 'mode_paiement')
                        ? Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                            _champ(_champMontantPrime(c)),
                            _primes(),
                          ])
                        : _champ(c),
              ),
            FilledButton.icon(
              onPressed: _envoi ? null : _enregistrer,
              icon: _envoi
                  ? const SizedBox(width: 18, height: 18, child: CircularProgressIndicator(strokeWidth: 2))
                  : const Icon(Icons.check),
              label: Text(t('Enregistrer')),
            ),
          ],
        ),
      ),
    );
  }
}
