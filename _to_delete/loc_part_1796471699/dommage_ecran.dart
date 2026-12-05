

/// Dommage constaté au retour : catégorie, description, montant des réparations (pièces, main-d'œuvre), devis, photo.
class DommageEcran extends StatefulWidget {
  const DommageEcran({super.key, required this.locationId, this.dommage});

  final String locationId;
  final Map<String, dynamic>? dommage;

  @override
  State<DommageEcran> createState() => _DommageEcranState();
}

class _DommageEcranState extends State<DommageEcran> {
  final _description = TextEditingController();
  final _pieces = TextEditingController();
  final _mainOeuvre = TextEditingController();
  final _devis = TextEditingController();
  String _categorie = 'carrosserie';
  String _date = dateIso(DateTime.now());
  String? _photo;
  bool _envoi = false;
  Map<String, String> _erreurs = {};

  String? get _id => widget.dommage?['id']?.toString();

  @override
  void initState() {
    super.initState();
    final d = widget.dommage;
    if (d != null) {
      _description.text = (d['description'] ?? '').toString();
      _pieces.text = texteMontant(d['montant_pieces']);
      _mainOeuvre.text = texteMontant(d['montant_main_oeuvre']);
      _devis.text = (d['reference_devis'] ?? '').toString();
      _categorie = (d['categorie'] ?? 'carrosserie').toString();
      _date = (d['date_constat'] ?? _date).toString();
    }
  }

  @override
  void dispose() {
    for (final c in [_description, _pieces, _mainOeuvre, _devis]) {
      c.dispose();
    }
    super.dispose();
  }

  String _montant(TextEditingController c) => c.text.trim().isEmpty ? '0' : c.text.trim().replaceAll(',', '.');

  double get _total => (double.tryParse(_montant(_pieces)) ?? 0) + (double.tryParse(_montant(_mainOeuvre)) ?? 0);

  Future<void> _choisirPhoto(ImageSource source) async {
    final image = await ImagePicker().pickImage(source: source, maxWidth: 2000, imageQuality: 85);
    if (image != null && mounted) setState(() => _photo = image.path);
  }

  Future<void> _enregistrer() async {
    setState(() {
      _envoi = true;
      _erreurs = {};
    });
    final donnees = <String, dynamic>{
      'location': widget.locationId,
      'date_constat': _date,
      'categorie': _categorie,
      'description': _description.text.trim(),
      'montant_pieces': _montant(_pieces),
      'montant_main_oeuvre': _montant(_mainOeuvre),
      'reference_devis': _devis.text.trim(),
    };
    try {
      final api = context.read<ApiClient>();
      final chemin = _id == null ? 'locations-dommages/' : 'locations-dommages/$_id/';
      if (_photo != null) {
        await api.envoyerAvecFichiers(_id == null ? 'POST' : 'PATCH', chemin, donnees, [FichierEnvoi('photo', _photo!)]);
      } else if (_id == null) {
        await api.post(chemin, donnees);
      } else {
        await api.patch(chemin, donnees);
      }
      if (mounted) Navigator.pop(context, true);
    } on ApiException catch (e) {
      if (mounted) {
        setState(() => _erreurs = e.champs);
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
      }
    } finally {
      if (mounted) setState(() => _envoi = false);
    }
  }

  Future<void> _supprimer() async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        content: Text(t('Supprimer ce dommage ?')),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: Text(t('Annuler'))),
          FilledButton(onPressed: () => Navigator.pop(ctx, true), child: Text(t('Supprimer'))),
        ],
      ),
    );
    if (ok != true || !mounted) return;
    try {
      await context.read<ApiClient>().delete('locations-dommages/$_id/');
      if (mounted) Navigator.pop(context, true);
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  Widget _champMontant(TextEditingController c, String nom, String libelle) => Padding(
        padding: const EdgeInsets.only(bottom: 12),
        child: TextField(
          controller: c,
          keyboardType: const TextInputType.numberWithOptions(decimal: true),
          inputFormatters: formateursMontant(nom, '€'),
          onChanged: (_) => setState(() {}),
          decoration: InputDecoration(
              labelText: libelle, suffixText: '€', errorText: _erreurs[nom], border: const OutlineInputBorder()),
        ),
      );

  @override
  Widget build(BuildContext context) {
    final photoServeur = widget.dommage?['photo']?.toString();
    return Scaffold(
      appBar: AppBar(
        title: Text(_id == null ? t('Nouveau dommage') : t('Dommage')),
        actions: [
          if (_id != null)
            IconButton(onPressed: _supprimer, icon: const Icon(Icons.delete_outline), tooltip: t('Supprimer')),
        ],
      ),
      body: ListView(padding: const EdgeInsets.all(16), children: [
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: InkWell(
            onTap: () async {
              final d = await showDatePicker(
                  context: context,
                  initialDate: DateTime.tryParse(_date) ?? DateTime.now(),
                  firstDate: DateTime(2000),
                  lastDate: DateTime(2100));
              if (d != null && mounted) setState(() => _date = dateIso(d));
            },
            child: InputDecorator(
              decoration: InputDecoration(
                  labelText: t('Constaté le'),
                  border: const OutlineInputBorder(),
                  suffixIcon: const Icon(Icons.calendar_today)),
              child: Text(dateFr(_date)),
            ),
          ),
        ),
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: DropdownButtonFormField<String>(
            initialValue: categoriesDommage.containsKey(_categorie) ? _categorie : 'autre',
            isExpanded: true,
            decoration: InputDecoration(labelText: t('Catégorie'), border: const OutlineInputBorder()),
            items: [for (final e in categoriesDommage.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
            onChanged: (x) => setState(() => _categorie = x ?? 'autre'),
          ),
        ),
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: TextField(
            controller: _description,
            decoration: InputDecoration(
                labelText: t('Description'),
                hintText: t('Ex. : rayure portière avant droite, jante avant gauche frottée'),
                errorText: _erreurs['description'],
                border: const OutlineInputBorder()),
          ),
        ),
        _champMontant(_pieces, 'montant_pieces', t('Pièces')),
        _champMontant(_mainOeuvre, 'montant_main_oeuvre', t('Main-d\'œuvre')),
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: Text('${t('Montant des réparations')} : ${euros(_total)}',
              style: Theme.of(context).textTheme.titleMedium?.copyWith(fontWeight: FontWeight.bold)),
        ),
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: TextField(
            controller: _devis,
            decoration: InputDecoration(
                labelText: t('Devis / facture de réparation'),
                helperText: t('Référence du devis ou de la facture du garage (à montrer au locataire).'),
                helperMaxLines: 2,
                border: const OutlineInputBorder()),
          ),
        ),
        if (_photo == null && photoServeur != null)
          Padding(
            padding: const EdgeInsets.only(bottom: 8),
            child: ImageProtegee(url: photoServeur, hauteur: 160),
          ),
        if (_photo != null)
          Padding(
            padding: const EdgeInsets.only(bottom: 8),
            child: Text(t('Nouvelle photo sélectionnée.'), style: const TextStyle(color: Colors.green)),
          ),
        Wrap(spacing: 8, children: [
          OutlinedButton.icon(
              onPressed: () => _choisirPhoto(ImageSource.camera),
              icon: const Icon(Icons.photo_camera),
              label: Text(t('Photo'))),
          OutlinedButton.icon(
              onPressed: () => _choisirPhoto(ImageSource.gallery),
              icon: const Icon(Icons.photo_library),
              label: Text(t('Galerie'))),
        ]),
        const SizedBox(height: 24),
        FilledButton.icon(
          onPressed: _envoi ? null : _enregistrer,
          icon: const Icon(Icons.save),
          label: Text(t('Enregistrer')),
        ),
      ]),
    );
  }
}
