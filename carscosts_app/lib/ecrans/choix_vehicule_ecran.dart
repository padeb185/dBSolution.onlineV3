import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../api/api_client.dart';
import '../l10n/langue.dart';
import '../modeles/catalogue.dart';
import '../modeles/ressources.dart' show energies;
import '../widgets/champ_pays.dart' show normaliserRecherche;
import '../widgets/icone_couleur.dart';
import '../widgets/logo_marque.dart';

/// Création d'un véhicule page par page : marque → modèle → génération → variante (API referentiel/).
/// Renvoie les champs à préremplir ({marque, modele, version, puissance_ch, energie, annee}),
/// {} pour une saisie libre, ou null si l'utilisateur abandonne.
Future<Map<String, dynamic>?> choisirVehicule(BuildContext context) async {
  Catalogue.charger(context.read<ApiClient>()); // logos des marques
  return Navigator.push<Map<String, dynamic>>(context, MaterialPageRoute(builder: (_) => const MarquesPage()));
}

/// Années de production : « 2019 – », « 1998 – 2006 », « 2005 »
String periodeProduction(dynamic debut, dynamic fin) {
  if (debut == null) return '';
  if (fin == null) return '$debut –';
  return debut == fin ? '$debut' : '$debut – $fin';
}

/// Page générique : liste chargée depuis referentiel/, champ de recherche, élément « pas dans la liste ».
class _PageReferentiel extends StatefulWidget {
  const _PageReferentiel({
    required this.titre,
    required this.params,
    required this.ligne,
    required this.choisir,
    required this.texteRecherche,
    required this.libelleAbsent,
    required this.absent,
    this.grille = false,
    this.passerSiUnique = false,
  });

  final String titre;
  final Map<String, String> params;
  final Widget Function(BuildContext, Map<String, dynamic>, VoidCallback) ligne;
  final Future<Map<String, dynamic>?> Function(BuildContext, Map<String, dynamic>) choisir;
  final String Function(Map<String, dynamic>) texteRecherche;
  final String libelleAbsent;
  final Map<String, dynamic> absent;
  final bool grille;

  /// Un seul élément (une seule génération) : choisi automatiquement
  final bool passerSiUnique;

  @override
  State<_PageReferentiel> createState() => _PageReferentielState();
}

class _PageReferentielState extends State<_PageReferentiel> {
  late Future<List<Map<String, dynamic>>> _donnees;
  final _recherche = TextEditingController();
  bool _passe = false;

  @override
  void initState() {
    super.initState();
    _donnees = context.read<ApiClient>().get('referentiel/', params: widget.params).then((r) => [
          for (final e in ((r as Map)['elements'] as List? ?? [])) Map<String, dynamic>.from(e as Map),
        ]);
    if (widget.passerSiUnique) {
      _donnees.then((liste) {
        if (liste.length == 1 && mounted && !_passe) {
          _passe = true;
          _choisir(liste.first, remplacer: true);
        }
      });
    }
  }

  @override
  void dispose() {
    _recherche.dispose();
    super.dispose();
  }

  Future<void> _choisir(Map<String, dynamic> e, {bool remplacer = false}) async {
    final r = await widget.choisir(context, e);
    if (!mounted) return;
    if (r != null) {
      Navigator.pop(context, r);
    } else if (remplacer) {
      Navigator.pop(context); // retour depuis la page suivante : la page « unique » ne sert à rien
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(widget.titre),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context, widget.absent),
            child: Text(t('Saisie libre')),
          ),
        ],
      ),
      body: FutureBuilder<List<Map<String, dynamic>>>(
        future: _donnees,
        builder: (context, snap) {
          if (snap.connectionState != ConnectionState.done) return const Center(child: CircularProgressIndicator());
          if (snap.hasError) {
            return ListView(children: [
              Padding(padding: const EdgeInsets.all(24), child: Text('${snap.error}')),
              _absent(),
            ]);
          }
          final q = normaliserRecherche(_recherche.text);
          final liste = [
            for (final e in snap.data!)
              if (q.isEmpty || normaliserRecherche(widget.texteRecherche(e)).contains(q)) e,
          ];
          return Column(children: [
            Padding(
              padding: const EdgeInsets.fromLTRB(12, 12, 12, 4),
              child: TextField(
                controller: _recherche,
                onChanged: (_) => setState(() {}),
                decoration: InputDecoration(
                  prefixIcon: const Icon(Icons.search),
                  hintText: t('Rechercher'),
                  border: const OutlineInputBorder(),
                  isDense: true,
                  suffixIcon: _recherche.text.isEmpty
                      ? null
                      : IconButton(
                          icon: const Icon(Icons.clear),
                          onPressed: () => setState(_recherche.clear),
                        ),
                ),
              ),
            ),
            Expanded(
              child: widget.grille
                  ? GridView.builder(
                      padding: const EdgeInsets.all(12),
                      gridDelegate: const SliverGridDelegateWithMaxCrossAxisExtent(
                          maxCrossAxisExtent: 120, mainAxisSpacing: 8, crossAxisSpacing: 8, childAspectRatio: 0.95),
                      itemCount: liste.length + 1,
                      itemBuilder: (context, i) => i == liste.length
                          ? Card(
                              child: InkWell(
                                onTap: () => Navigator.pop(context, widget.absent),
                                child: Center(
                                  child: Padding(
                                    padding: const EdgeInsets.all(8),
                                    child: Text(widget.libelleAbsent, textAlign: TextAlign.center,
                                        style: Theme.of(context).textTheme.bodySmall),
                                  ),
                                ),
                              ),
                            )
                          : widget.ligne(context, liste[i], () => _choisir(liste[i])),
                    )
                  : ListView(padding: const EdgeInsets.fromLTRB(12, 4, 12, 24), children: [
                      if (liste.isEmpty)
                        Padding(padding: const EdgeInsets.all(16), child: Text(t('Aucun résultat.'))),
                      for (final e in liste) widget.ligne(context, e, () => _choisir(e)),
                      _absent(),
                    ]),
            ),
          ]);
        },
      ),
    );
  }

  Widget _absent() => Card(
        child: ListTile(
          leading: const IconeCouleur('voiture_liste'),
          title: Text(widget.libelleAbsent),
          subtitle: Text(t('Vous complétez vous-même dans le formulaire.')),
          onTap: () => Navigator.pop(context, widget.absent),
        ),
      );
}

/// Page 1 : marques (logos)
class MarquesPage extends StatelessWidget {
  const MarquesPage({super.key});

  @override
  Widget build(BuildContext context) => _PageReferentiel(
        titre: t('Marque'),
        params: const {},
        grille: true,
        texteRecherche: (e) => '${e['nom']}',
        libelleAbsent: t('Ma marque n\'est pas dans la liste'),
        absent: const {},
        ligne: (context, e, choisir) => Card(
          child: InkWell(
            onTap: choisir,
            child: Padding(
              padding: const EdgeInsets.all(8),
              child: Column(mainAxisAlignment: MainAxisAlignment.center, children: [
                LogoMarque(marque: '${e['nom']}', taille: 52),
                const SizedBox(height: 6),
                Text('${e['nom']}',
                    textAlign: TextAlign.center, maxLines: 2, overflow: TextOverflow.ellipsis,
                    style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w600)),
              ]),
            ),
          ),
        ),
        choisir: (context, e) => Navigator.push<Map<String, dynamic>>(
            context, MaterialPageRoute(builder: (_) => ModelesPage(marque: '${e['nom']}'))),
      );
}

/// Page 2 : modèles de la marque
class ModelesPage extends StatelessWidget {
  const ModelesPage({super.key, required this.marque});

  final String marque;

  @override
  Widget build(BuildContext context) => _PageReferentiel(
        titre: marque,
        params: {'marque': marque},
        texteRecherche: (e) => '${e['nom']}',
        libelleAbsent: t('Mon modèle n\'est pas dans la liste'),
        absent: {'marque': marque},
        ligne: (context, e, choisir) {
          final n = (e['nb_generations'] as num?)?.toInt() ?? 0;
          return Card(
            child: ListTile(
              leading: LogoMarque(marque: marque, taille: 32),
              title: Text('${e['nom']}'),
              subtitle: Text([
                periodeProduction(e['annee_debut'], e['annee_fin']),
                if (n > 1) t('{n} générations', {'n': '$n'}),
              ].where((x) => x.isNotEmpty).join(' · ')),
              trailing: const Icon(Icons.chevron_right),
              onTap: choisir,
            ),
          );
        },
        choisir: (context, e) => Navigator.push<Map<String, dynamic>>(context,
            MaterialPageRoute(builder: (_) => GenerationsPage(marque: marque, modele: '${e['nom']}'))),
      );
}

/// Page 3 : générations (et phases) du modèle ; une seule : passée automatiquement
class GenerationsPage extends StatelessWidget {
  const GenerationsPage({super.key, required this.marque, required this.modele});

  final String marque;
  final String modele;

  @override
  Widget build(BuildContext context) => _PageReferentiel(
        titre: '$marque $modele',
        params: {'marque': marque, 'modele': modele},
        passerSiUnique: true,
        texteRecherche: (e) => '${e['libelle']} ${e['annee_debut'] ?? ''} ${e['annee_fin'] ?? ''}',
        libelleAbsent: t('Je ne connais pas la génération'),
        absent: {'marque': marque, 'modele': modele},
        ligne: (context, e, choisir) {
          final n = (e['nb_variantes'] as num?)?.toInt() ?? 0;
          return Card(
            child: ListTile(
              leading: const IconeCouleur('voiture_modeles'),
              title: Text('${e['libelle']}'),
              subtitle: Text([
                periodeProduction(e['annee_debut'], e['annee_fin']),
                if (n > 0) t('{n} versions', {'n': '$n'}),
              ].where((x) => x.isNotEmpty).join(' · ')),
              trailing: const Icon(Icons.chevron_right),
              onTap: choisir,
            ),
          );
        },
        choisir: (context, e) => Navigator.push<Map<String, dynamic>>(
            context,
            MaterialPageRoute(
                builder: (_) => VariantesPage(
                    marque: marque, modele: modele, generation: '${e['cle']}', libelleGeneration: '${e['libelle']}'))),
      );
}

/// Page 4 : variantes (motorisations) de la génération
class VariantesPage extends StatelessWidget {
  const VariantesPage(
      {super.key, required this.marque, required this.modele, required this.generation, required this.libelleGeneration});

  final String marque;
  final String modele;
  final String generation;
  final String libelleGeneration;

  @override
  Widget build(BuildContext context) => _PageReferentiel(
        titre: '$modele ${libelleGeneration == modele ? '' : libelleGeneration}'.trim(),
        params: {'marque': marque, 'modele': modele, 'generation': generation},
        texteRecherche: (e) => '${e['libelle']} ${e['puissance_ch'] ?? ''} ${energies[e['energie']] ?? ''}',
        libelleAbsent: t('Ma version n\'est pas dans la liste'),
        absent: {
          'marque': marque,
          'modele': modele,
          if (libelleGeneration != modele) 'version': libelleGeneration,
        },
        ligne: (context, e, choisir) => Card(
          child: ListTile(
            leading: IconeCouleur(switch (e['energie']) {
              'electrique' || 'hybride' || 'phev' => 'electricite',
              _ => 'pompe_a_essence',
            }),
            title: Text('${e['libelle']}'),
            subtitle: Text([
              if (e['puissance_ch'] != null) '${e['puissance_ch']} ch',
              if (energies[e['energie']] != null) energies[e['energie']]!,
              periodeProduction(e['annee_debut'], e['annee_fin']),
              if ((e['portes'] as num?) != null && (e['portes'] as num) > 0) t('{n} portes', {'n': '${e['portes']}'}),
              if (e['batterie'] != null) '${e['batterie']} kWh',
            ].where((x) => x.isNotEmpty).join(' · ')),
            onTap: choisir,
          ),
        ),
        choisir: (context, e) async => {
          'marque': marque,
          'modele': modele,
          'version': e['version'] ?? e['libelle'],
          if (e['puissance_ch'] != null) 'puissance_ch': e['puissance_ch'],
          if (e['energie'] != null) 'energie': e['energie'],
          // Distribution et préconisation constructeur de la courroie (référentiel du moteur)
          if ((e['distribution'] ?? '') != '') 'distribution': e['distribution'],
          if (e['courroie_km'] != null) 'courroie_km': e['courroie_km'],
          if (e['courroie_ans'] != null) 'courroie_ans': e['courroie_ans'],
          // Année du modèle : seulement si la variante n'a été produite qu'une année
          if (e['annee_debut'] != null && e['annee_debut'] == e['annee_fin']) 'annee': e['annee_debut'],
        },
      );
}
