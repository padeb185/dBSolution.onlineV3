import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../api/api_client.dart';
import '../api/session.dart';
import '../l10n/langue.dart';
import '../widgets/champ_pays.dart';
import '../widgets/format.dart';
import '../widgets/plaque.dart';
import 'pro_vtc_ecran.dart';

/// Espace société : compte d'un utilisateur d'une société de dBSolution (tenant).
/// Véhicules et pleins de la société (API `pro/…`), saisie d'un plein depuis le téléphone.
class ProAccueilEcran extends StatefulWidget {
  const ProAccueilEcran({super.key});

  @override
  State<ProAccueilEcran> createState() => _ProAccueilEcranState();
}

class _ProAccueilEcranState extends State<ProAccueilEcran> {
  int _onglet = 0;
  final _recherche = TextEditingController();
  late Future<Map<String, dynamic>> _vehicules;
  late Future<Map<String, dynamic>> _pleins;

  @override
  void initState() {
    super.initState();
    // Chauffeur VTC : l'application s'ouvre sur ses courses
    final vtc = context.read<Session>().utilisateur?['vtc'] as Map?;
    if (vtc?['actif'] == true && vtc?['chauffeur'] == true) _onglet = 2;
    _charger();
  }

  @override
  void dispose() {
    _recherche.dispose();
    super.dispose();
  }

  void _charger() {
    final api = context.read<ApiClient>();
    final q = _recherche.text.trim();
    _vehicules = api
        .get('pro/vehicules/', params: q.isEmpty ? null : {'q': q})
        .then((r) => Map<String, dynamic>.from(r as Map));
    _pleins = api.get('pro/pleins/', params: {'limite': '100'}).then((r) => Map<String, dynamic>.from(r as Map));
    // Les erreurs sont affichées par les FutureBuilder
    _vehicules.catchError((Object _) => <String, dynamic>{});
    _pleins.catchError((Object _) => <String, dynamic>{});
  }

  Future<void> _deconnexion() async {
    final session = context.read<Session>();
    final oui = await showDialog<bool>(
      context: context,
      builder: (c) => AlertDialog(
        title: Text(t('Se déconnecter')),
        content: Text(t('Se déconnecter de cet appareil ?')),
        actions: [
          TextButton(onPressed: () => Navigator.pop(c, false), child: Text(t('Annuler'))),
          FilledButton(onPressed: () => Navigator.pop(c, true), child: Text(t('Se déconnecter'))),
        ],
      ),
    );
    if (oui == true) await session.deconnexion();
  }

  Future<void> _ouvrir(Map<String, dynamic> v) async {
    await Navigator.push(context, MaterialPageRoute(builder: (_) => ProVehiculeEcran(vehicule: v)));
    if (mounted) setState(_charger);
  }

  @override
  Widget build(BuildContext context) {
    final session = context.watch<Session>();
    final societe = (session.utilisateur?['societe'] as Map?)?['nom'] as String? ?? 'CarsCosts';
    // Onglet « Courses » : module VTC actif pour la société (les rapports restent sur le site)
    final vtc = (session.utilisateur?['vtc'] as Map?)?['actif'] == true;
    if (!vtc && _onglet > 1) _onglet = 0;
    return Scaffold(
      appBar: AppBar(
        title: Text(societe),
        actions: [
          IconButton(icon: const Icon(Icons.logout), tooltip: t('Se déconnecter'), onPressed: _deconnexion),
        ],
      ),
      bottomNavigationBar: NavigationBar(
        selectedIndex: _onglet,
        onDestinationSelected: (i) => setState(() => _onglet = i),
        destinations: [
          NavigationDestination(icon: const Icon(Icons.directions_car_outlined), label: t('Véhicules')),
          NavigationDestination(icon: const Icon(Icons.local_gas_station_outlined), label: t('Carburant')),
          if (vtc) NavigationDestination(icon: const Icon(Icons.local_taxi_outlined), label: t('Courses')),
        ],
      ),
      body: _onglet == 2
          ? const ProVtcCourses()
          : RefreshIndicator(
        onRefresh: () async {
          setState(_charger);
          try {
            await (_onglet == 0 ? _vehicules : _pleins);
          } catch (_) {}
        },
              child: _onglet == 0 ? _ongletVehicules() : _ongletPleins(),
            ),
    );
  }

  Widget _ongletVehicules() {
    return Column(
      children: [
        Padding(
          padding: const EdgeInsets.fromLTRB(12, 12, 12, 4),
          child: TextField(
            controller: _recherche,
            textInputAction: TextInputAction.search,
            decoration: InputDecoration(
              prefixIcon: const Icon(Icons.search),
              hintText: t('Rechercher'),
              border: const OutlineInputBorder(),
              isDense: true,
              suffixIcon: _recherche.text.isEmpty
                  ? null
                  : IconButton(
                      icon: const Icon(Icons.clear),
                      onPressed: () => setState(() {
                        _recherche.clear();
                        _charger();
                      }),
                    ),
            ),
            onSubmitted: (_) => setState(_charger),
          ),
        ),
        Expanded(
          child: FutureBuilder<Map<String, dynamic>>(
            future: _vehicules,
            builder: (context, snap) {
              if (snap.connectionState != ConnectionState.done) {
                return const Center(child: CircularProgressIndicator());
              }
              if (snap.hasError) return _message('${snap.error}');
              final liste = [
                for (final v in (snap.data?['vehicules'] as List? ?? [])) Map<String, dynamic>.from(v as Map)
              ];
              if (liste.isEmpty) return _message(t('Aucun véhicule'));
              return ListView.separated(
                physics: const AlwaysScrollableScrollPhysics(),
                itemCount: liste.length,
                separatorBuilder: (_, __) => const Divider(height: 1),
                itemBuilder: (context, i) {
                  final v = liste[i];
                  return ListTile(
                    onTap: () => _ouvrir(v),
                    title: Text(titreVehiculePro(v)),
                    subtitle: Padding(
                      padding: const EdgeInsets.only(top: 6),
                      child: Wrap(
                        spacing: 12,
                        runSpacing: 4,
                        crossAxisAlignment: WrapCrossAlignment.center,
                        children: [
                          plaqueVehiculePro(v),
                          Text(km(v['kilometres'])),
                          if (v['dernier_plein'] != null)
                            Text(t('Dernier plein : {date}', {'date': dateFr(v['dernier_plein'])})),
                        ],
                      ),
                    ),
                    trailing: const Icon(Icons.chevron_right),
                  );
                },
              );
            },
          ),
        ),
      ],
    );
  }

  Widget _ongletPleins() {
    return FutureBuilder<Map<String, dynamic>>(
      future: _pleins,
      builder: (context, snap) {
        if (snap.connectionState != ConnectionState.done) return const Center(child: CircularProgressIndicator());
        if (snap.hasError) return _message('${snap.error}');
        final liste = [for (final p in (snap.data?['pleins'] as List? ?? [])) Map<String, dynamic>.from(p as Map)];
        if (liste.isEmpty) return _message(t('Aucun plein'));
        return ListView.separated(
          physics: const AlwaysScrollableScrollPhysics(),
          itemCount: liste.length,
          separatorBuilder: (_, __) => const Divider(height: 1),
          itemBuilder: (context, i) => TuilePleinPro(plein: liste[i], avecVehicule: true),
        );
      },
    );
  }

  Widget _message(String texte) => ListView(
        physics: const AlwaysScrollableScrollPhysics(),
        children: [Padding(padding: const EdgeInsets.all(24), child: Text(texte, textAlign: TextAlign.center))],
      );
}

String titreVehiculePro(Map<String, dynamic> v) =>
    [v['marque'], v['modele'], v['variante']].where((e) => e != null && '$e'.isNotEmpty).join(' ');

Widget plaqueVehiculePro(Map<String, dynamic> v, {double hauteur = 26}) {
  final numero = '${v['immatriculation'] ?? ''}';
  if (numero.isEmpty) return const SizedBox.shrink();
  final code = '${v['pays_code'] ?? ''}';
  final region = '${v['region'] ?? ''}';
  final comte = '${v['comte'] ?? ''}';
  return Plaque(
    numero: numero,
    pays: code.isEmpty ? null : code,
    hauteur: hauteur,
    region: region.isEmpty ? null : region,
    comte: comte.isEmpty ? null : comte,
  );
}

/// Ligne d'un plein : date, litres, montant, kilométrage, station.
class TuilePleinPro extends StatelessWidget {
  const TuilePleinPro({super.key, required this.plein, this.avecVehicule = false});

  final Map<String, dynamic> plein;
  final bool avecVehicule;

  @override
  Widget build(BuildContext context) {
    final p = plein;
    final details = [
      if (avecVehicule && '${p['immatriculation'] ?? ''}'.isNotEmpty) '${p['immatriculation']}',
      '${p['type_carburant_libelle'] ?? ''}',
      if (p['kilometrage'] != null) km(p['kilometrage']),
      if ('${p['station'] ?? ''}'.isNotEmpty) '${p['station']}',
      if (p['plein_complet'] == false) t('Plein partiel'),
    ].where((e) => e.isNotEmpty).join(' · ');
    return ListTile(
      leading: const Icon(Icons.local_gas_station_outlined),
      title: Text('${dateFr(p['date'])} · ${nombre(p['litres'])} L'),
      subtitle: Text(details),
      trailing: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        crossAxisAlignment: CrossAxisAlignment.end,
        children: [
          Text(euros(p['prix']), style: Theme.of(context).textTheme.titleSmall),
          if (p['prix_litre'] != null)
            Text('${nombre(p['prix_litre'], decimales: 3)} €/L', style: Theme.of(context).textTheme.bodySmall),
        ],
      ),
    );
  }
}

/// Un véhicule de la société : bilan de consommation et pleins, ajout d'un plein.
class ProVehiculeEcran extends StatefulWidget {
  const ProVehiculeEcran({super.key, required this.vehicule});

  final Map<String, dynamic> vehicule;

  @override
  State<ProVehiculeEcran> createState() => _ProVehiculeEcranState();
}

class _ProVehiculeEcranState extends State<ProVehiculeEcran> {
  late Map<String, dynamic> _vehicule = widget.vehicule;
  late Future<List<Map<String, dynamic>>> _donnees;

  @override
  void initState() {
    super.initState();
    _charger();
  }

  void _charger() {
    final api = context.read<ApiClient>();
    final id = '${_vehicule['id']}';
    _donnees = Future.wait([
      api.get('pro/vehicules/$id/').then((r) => Map<String, dynamic>.from(r as Map)),
      api.get('pro/pleins/', params: {'vehicule': id, 'limite': '100'}).then((r) => Map<String, dynamic>.from(r as Map)),
    ]).then((r) {
      _vehicule = r[0];
      return r;
    });
    _donnees.catchError((Object _) => <Map<String, dynamic>>[]);
  }

  Future<void> _ajouter(Map<String, dynamic> referentiel) async {
    final ok = await Navigator.push<bool>(
        context,
        MaterialPageRoute(
            builder: (_) => ProPleinFormEcran(vehicule: _vehicule, referentiel: referentiel)));
    if (ok == true && mounted) setState(_charger);
  }

  @override
  Widget build(BuildContext context) {
    final lectureSeule = context.watch<Session>().utilisateur?['lecture_seule'] == true;
    return FutureBuilder<List<Map<String, dynamic>>>(
      future: _donnees,
      builder: (context, snap) {
        final pret = snap.connectionState == ConnectionState.done && !snap.hasError && (snap.data?.length ?? 0) == 2;
        final referentiel = pret ? snap.data![1] : const <String, dynamic>{};
        return Scaffold(
          appBar: AppBar(title: Text(titreVehiculePro(_vehicule))),
          floatingActionButton: pret && !lectureSeule
              ? FloatingActionButton.extended(
                  onPressed: () => _ajouter(referentiel),
                  icon: const Icon(Icons.add),
                  label: Text(t('Plein')),
                )
              : null,
          body: RefreshIndicator(
            onRefresh: () async {
              setState(_charger);
              try {
                await _donnees;
              } catch (_) {}
            },
            child: !pret
                ? ListView(children: [
                    Padding(
                      padding: const EdgeInsets.all(24),
                      child: snap.hasError
                          ? Text('${snap.error}', textAlign: TextAlign.center)
                          : const Center(child: CircularProgressIndicator()),
                    )
                  ])
                : _contenu(context, snap.data![0], snap.data![1]),
          ),
        );
      },
    );
  }

  Widget _contenu(BuildContext context, Map<String, dynamic> v, Map<String, dynamic> pleins) {
    final bilan = Map<String, dynamic>.from(v['bilan'] as Map? ?? const {});
    final liste = [for (final p in (pleins['pleins'] as List? ?? [])) Map<String, dynamic>.from(p as Map)];
    final theme = Theme.of(context);
    return ListView(
      physics: const AlwaysScrollableScrollPhysics(),
      padding: const EdgeInsets.only(bottom: 88),
      children: [
        Padding(
          padding: const EdgeInsets.all(16),
          child: Wrap(
            spacing: 16,
            runSpacing: 8,
            crossAxisAlignment: WrapCrossAlignment.center,
            children: [
              plaqueVehiculePro(v, hauteur: 32),
              Text(km(v['kilometres']), style: theme.textTheme.titleMedium),
            ],
          ),
        ),
        Padding(
          padding: const EdgeInsets.symmetric(horizontal: 16),
          child: Row(
            children: [
              Expanded(
                child: _Chiffre(
                  libelle: t('Consommation'),
                  valeur: bilan['consommation'] == null ? '—' : '${nombre(bilan['consommation'])} L/100 km',
                ),
              ),
              Expanded(
                child: _Chiffre(
                  libelle: t('Coût au km'),
                  valeur: bilan['cout_km'] == null ? '—' : '${nombre(bilan['cout_km'], decimales: 3)} €',
                ),
              ),
              Expanded(child: _Chiffre(libelle: t('Pleins'), valeur: '${bilan['pleins'] ?? 0}')),
            ],
          ),
        ),
        const SizedBox(height: 8),
        const Divider(height: 1),
        if (liste.isEmpty)
          Padding(padding: const EdgeInsets.all(24), child: Text(t('Aucun plein'), textAlign: TextAlign.center)),
        for (final p in liste) ...[TuilePleinPro(plein: p), const Divider(height: 1)],
      ],
    );
  }
}

class _Chiffre extends StatelessWidget {
  const _Chiffre({required this.libelle, required this.valeur});

  final String libelle;
  final String valeur;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(libelle, style: theme.textTheme.bodySmall),
        const SizedBox(height: 2),
        Text(valeur, style: theme.textTheme.titleMedium),
      ],
    );
  }
}

/// Saisie d'un plein pour un véhicule de la société (POST `pro/pleins/`).
class ProPleinFormEcran extends StatefulWidget {
  const ProPleinFormEcran({super.key, required this.vehicule, required this.referentiel});

  final Map<String, dynamic> vehicule;

  /// Réponse de `pro/pleins/` : types de carburant, niveaux, pays par défaut, derniers pleins du véhicule.
  final Map<String, dynamic> referentiel;

  @override
  State<ProPleinFormEcran> createState() => _ProPleinFormEcranState();
}

class _ProPleinFormEcranState extends State<ProPleinFormEcran> {
  final _cle = GlobalKey<FormState>();
  final _kilometrage = TextEditingController();
  final _litres = TextEditingController();
  final _prix = TextEditingController();
  final _station = TextEditingController();
  DateTime _date = DateTime.now();
  String? _type;
  String? _niveau;
  String? _pays;
  bool _complet = true;
  bool _envoi = false;
  Map<String, String> _erreurs = {};

  List<Map<String, dynamic>> _choix(String cle) =>
      [for (final c in (widget.referentiel[cle] as List? ?? [])) Map<String, dynamic>.from(c as Map)];

  @override
  void initState() {
    super.initState();
    _pays = widget.referentiel['pays_defaut'] as String?;
    // Carburant du dernier plein du véhicule, s'il y en a un
    final pleins = widget.referentiel['pleins'] as List? ?? [];
    if (pleins.isNotEmpty) _type = (pleins.first as Map)['type_carburant'] as String?;
  }

  @override
  void dispose() {
    for (final c in [_kilometrage, _litres, _prix, _station]) {
      c.dispose();
    }
    super.dispose();
  }

  String? _obligatoire(String? v) => (v == null || v.trim().isEmpty) ? t('Ce champ est obligatoire.') : null;

  Future<void> _enregistrer() async {
    if (!_cle.currentState!.validate()) return;
    if (_type == null) {
      setState(() => _erreurs = {'type_carburant': t('Ce champ est obligatoire.')});
      return;
    }
    setState(() {
      _envoi = true;
      _erreurs = {};
    });
    try {
      await context.read<ApiClient>().post('pro/pleins/', {
        'vehicule': '${widget.vehicule['id']}',
        'date': dateIso(_date),
        'kilometrage_fuel': _kilometrage.text.trim(),
        'litres': _litres.text.trim().replaceAll(',', '.'),
        'prix_refuelling': _prix.text.trim().replaceAll(',', '.'),
        'type_carburant': _type,
        'plein_complet': _complet,
        'niveau_restant': _niveau ?? '',
        'nom_station': _station.text.trim(),
        if (_pays != null) 'pays': _pays,
      });
      if (mounted) Navigator.pop(context, true);
    } on ApiException catch (e) {
      if (!mounted) return;
      setState(() => _erreurs = e.champs);
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    } finally {
      if (mounted) setState(() => _envoi = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    const nombres = TextInputType.numberWithOptions(decimal: true);
    final actuel = widget.vehicule['kilometres'];
    return Scaffold(
      appBar: AppBar(title: Text(t('Plein'))),
      body: Form(
        key: _cle,
        child: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            Wrap(
              spacing: 12,
              runSpacing: 6,
              crossAxisAlignment: WrapCrossAlignment.center,
              children: [plaqueVehiculePro(widget.vehicule), Text(titreVehiculePro(widget.vehicule))],
            ),
            const SizedBox(height: 16),
            ListTile(
              contentPadding: EdgeInsets.zero,
              leading: const Icon(Icons.event),
              title: Text(t('Date')),
              subtitle: Text(dateFr(dateIso(_date))),
              onTap: () async {
                final d = await showDatePicker(
                  context: context,
                  initialDate: _date,
                  firstDate: DateTime(2000),
                  lastDate: DateTime.now(),
                );
                if (d != null) setState(() => _date = d);
              },
            ),
            TextFormField(
              controller: _kilometrage,
              keyboardType: TextInputType.number,
              decoration: InputDecoration(
                labelText: t('Kilométrage'),
                helperText: actuel == null ? null : t('Actuel : {km}', {'km': km(actuel)}),
                errorText: _erreurs['kilometrage_fuel'],
              ),
              validator: _obligatoire,
            ),
            const SizedBox(height: 12),
            DropdownButtonFormField<String>(
              initialValue: _type,
              isExpanded: true,
              decoration: InputDecoration(labelText: t('Carburant'), errorText: _erreurs['type_carburant']),
              items: [
                for (final c in _choix('types_carburant'))
                  DropdownMenuItem(value: c['code'] as String, child: Text('${c['libelle']}')),
              ],
              onChanged: (v) => setState(() => _type = v),
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _litres,
              keyboardType: nombres,
              decoration: InputDecoration(labelText: t('Litres'), errorText: _erreurs['litres']),
              validator: _obligatoire,
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _prix,
              keyboardType: nombres,
              decoration: InputDecoration(
                  labelText: t('Montant'), suffixText: '€', errorText: _erreurs['prix_refuelling']),
              validator: _obligatoire,
            ),
            SwitchListTile(
              contentPadding: EdgeInsets.zero,
              title: Text(t('Plein complet')),
              value: _complet,
              onChanged: (v) => setState(() => _complet = v),
            ),
            DropdownButtonFormField<String>(
              initialValue: _niveau,
              isExpanded: true,
              decoration: InputDecoration(
                  labelText: t('Carburant restant avant le plein'), errorText: _erreurs['niveau_restant']),
              items: [
                DropdownMenuItem(value: null, child: Text(t('Non renseigné'))),
                for (final c in _choix('niveaux'))
                  DropdownMenuItem(value: c['code'] as String, child: Text('${c['libelle']}')),
              ],
              onChanged: (v) => setState(() => _niveau = v),
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _station,
              decoration: InputDecoration(labelText: t('Station'), errorText: _erreurs['nom_station']),
            ),
            const SizedBox(height: 12),
            ChampPays(
              valeur: _pays,
              libelle: t('Pays'),
              erreur: _erreurs['pays'],
              onChanged: (v) => setState(() => _pays = v),
            ),
            if (_erreurs['vehicule'] != null) ...[
              const SizedBox(height: 12),
              Text(_erreurs['vehicule']!, style: TextStyle(color: Theme.of(context).colorScheme.error)),
            ],
            const SizedBox(height: 24),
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
