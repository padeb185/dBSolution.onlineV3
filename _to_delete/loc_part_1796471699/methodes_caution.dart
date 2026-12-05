  // ------------------------------------------------------------------ Caution et dommages
  Map<String, dynamic> get _calcul =>
      ((_location?['etat'] as Map?)?['calcul'] as Map?)?.cast<String, dynamic>() ?? <String, dynamic>{};

  /// Recharge la location (état, dommages) sans toucher aux champs du contrat en cours de saisie
  Future<void> _rafraichir() async {
    if (_id == null) return;
    try {
      final r = Map<String, dynamic>.from(await context.read<ApiClient>().get('locations/$_id/') as Map);
      if (mounted) setState(() => _location = r);
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  Future<void> _enregistrerCaution({bool rendreAujourdhui = false}) async {
    final avant = _cau['caution_rendue_le'];
    if (rendreAujourdhui) setState(() => _cau['caution_rendue_le'] = dateIso(DateTime.now()));
    final retenue = _c['retenue_caution']!.text.trim();
    try {
      final r = Map<String, dynamic>.from(await context.read<ApiClient>().post('locations/$_id/caution/', {
        'caution_recue_le': _cau['caution_recue_le'] ?? '',
        'caution_rendue_le': _cau['caution_rendue_le'] ?? '',
        'caution_mode_restitution': _cau['caution_mode_restitution'] ?? 'virement',
        'retenue_caution': retenue.isEmpty ? '0' : retenue.replaceAll(',', '.'),
        'retenue_motif': _c['retenue_motif']!.text.trim(),
      }) as Map);
      if (!mounted) return;
      setState(() {
        _location = r;
        _erreurs = {};
        _cau['caution_recue_le'] = r['caution_recue_le'];
        _cau['caution_rendue_le'] = r['caution_rendue_le'];
        _c['retenue_caution']!.text = texteMontant(r['retenue_caution']);
        _c['retenue_motif']!.text = (r['retenue_motif'] ?? '').toString();
      });
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(t('Caution enregistrée.'))));
    } on ApiException catch (e) {
      if (!mounted) return;
      setState(() {
        if (rendreAujourdhui) _cau['caution_rendue_le'] = avant;
        _erreurs = e.champs;
      });
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  Widget _dateCaution(String nom, String libelle) {
    final valeur = _cau[nom] as String?;
    return Padding(
      padding: const EdgeInsets.only(bottom: 12),
      child: InkWell(
        onTap: () async {
          final d = await showDatePicker(
              context: context,
              initialDate: DateTime.tryParse(valeur ?? '') ?? DateTime.now(),
              firstDate: DateTime(2000),
              lastDate: DateTime(2100));
          if (d != null && mounted) setState(() => _cau[nom] = dateIso(d));
        },
        child: InputDecorator(
          decoration: InputDecoration(
            labelText: libelle,
            errorText: _erreurs[nom],
            border: const OutlineInputBorder(),
            suffixIcon: valeur == null
                ? const Icon(Icons.calendar_today)
                : IconButton(icon: const Icon(Icons.clear), onPressed: () => setState(() => _cau[nom] = null)),
          ),
          child: Text(valeur == null ? '—' : dateFr(valeur)),
        ),
      ),
    );
  }

  Widget _sectionCaution() {
    final c = _calcul;
    final caution = enDouble(c['caution']) ?? 0;
    if (_id == null || caution <= 0) return const SizedBox.shrink();
    final statut = c['caution_statut']?.toString();
    final proposee = enDouble(c['retenue_proposee']) ?? 0;
    final rendue = _cau['caution_rendue_le'] != null;
    return _section(t('Suivi de la caution'), Icons.savings, [
      Align(
        alignment: Alignment.centerLeft,
        child: Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: Chip(
            avatar: CircleAvatar(backgroundColor: couleurStatutCaution(statut), radius: 6),
            label: Text('${statutsCaution[statut] ?? ''} · ${euros(caution)} (${modesCaution[_v['caution_mode']] ?? ''})'),
          ),
        ),
      ),
      _dateCaution('caution_recue_le', t('Caution reçue le')),
      if (_statut != 'brouillon') ...[
        _champ('retenue_caution', t('Retenue sur la caution'),
            suffixe: '€',
            toujours: true,
            clavier: const TextInputType.numberWithOptions(decimal: true),
            aide: proposee > 0
                ? t('Proposée : {montant} (dommages à charge, km et frais supplémentaires, dans la limite de la caution).',
                    {'montant': euros(proposee)})
                : t('0 : la caution est rendue en totalité.')),
        if (proposee > 0)
          Align(
            alignment: Alignment.centerLeft,
            child: TextButton.icon(
              onPressed: () => setState(() => _c['retenue_caution']!.text = texteMontant(proposee)),
              icon: const Icon(Icons.calculate),
              label: Text(t('Appliquer la retenue proposée')),
            ),
          ),
        _champ('retenue_motif', t('Motif de la retenue'), lignes: 3, toujours: true),
        _dateCaution('caution_rendue_le', t('Caution rendue le')),
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: DropdownButtonFormField<String>(
            key: ValueKey('restitution-${_cau['caution_mode_restitution']}'),
            initialValue: modesRestitution.containsKey(_cau['caution_mode_restitution'])
                ? _cau['caution_mode_restitution'] as String
                : 'virement',
            decoration: InputDecoration(labelText: t('Caution rendue par'), border: const OutlineInputBorder()),
            items: [for (final e in modesRestitution.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
            onChanged: (x) => setState(() => _cau['caution_mode_restitution'] = x),
          ),
        ),
      ],
      Wrap(spacing: 8, runSpacing: 8, children: [
        FilledButton.icon(
          onPressed: () => _enregistrerCaution(),
          icon: const Icon(Icons.save),
          label: Text(t('Enregistrer la caution')),
        ),
        if (_statut != 'brouillon' && !rendue && _cau['caution_recue_le'] != null)
          OutlinedButton.icon(
            onPressed: () => _enregistrerCaution(rendreAujourdhui: true),
            icon: const Icon(Icons.undo),
            label: Text(t('Caution rendue aujourd\'hui')),
          ),
      ]),
    ], ouverte: _statut == 'terminee' && !rendue, sousTitre: statutsCaution[statut]);
  }

  Future<void> _ouvrirDommage(Map<String, dynamic>? dommage) async {
    final ok = await Navigator.push<bool>(
        context,
        MaterialPageRoute(
            fullscreenDialog: true, builder: (_) => DommageEcran(locationId: _id!, dommage: dommage)));
    if (ok == true) await _rafraichir();
  }

  Widget _sectionDommages() {
    if (_id == null || !(_statut == 'en_cours' || _statut == 'terminee')) return const SizedBox.shrink();
    final c = _calcul;
    final dommages = [for (final d in (_location?['dommages'] as List? ?? [])) Map<String, dynamic>.from(d as Map)];
    final total = enDouble(c['total_dommages']) ?? 0;
    Widget ligne(String l, String v, {bool gras = false}) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 2),
          child: Row(children: [
            Expanded(child: Text(l)),
            Text(v, style: gras ? const TextStyle(fontWeight: FontWeight.bold) : null),
          ]),
        );
    return _section(t('Dommages et réparations'), Icons.car_crash, [
      if (dommages.isEmpty)
        Padding(
          padding: const EdgeInsets.only(bottom: 8),
          child: Text(t('Aucun dommage noté. En cas de problème au retour, notez chaque dommage avec le montant des '
              'réparations (devis ou facture du garage) : la retenue sur la caution est calculée automatiquement.')),
        ),
      for (final d in dommages)
        ListTile(
          contentPadding: EdgeInsets.zero,
          leading: const Icon(Icons.build_circle_outlined),
          title: Text('${d['categorie_libelle'] ?? ''} – ${d['description'] ?? ''}'),
          subtitle: Text([
            dateFr(d['date_constat']),
            '${t('Pièces')} ${euros(d['montant_pieces'])} · ${t('Main-d\'œuvre')} ${euros(d['montant_main_oeuvre'])}',
            if ((d['reference_devis'] ?? '').toString().isNotEmpty) '${d['reference_devis']}',
          ].join('\n')),
          isThreeLine: true,
          trailing: Text(euros(d['total']), style: const TextStyle(fontWeight: FontWeight.bold)),
          onTap: () => _ouvrirDommage(d),
        ),
      if (total > 0) ...[
        const Divider(),
        ligne(t('Total des réparations'), euros(total), gras: true),
        if (c['dommages_a_charge'] != c['total_dommages'])
          ligne(t('À charge du locataire (limité à la franchise)'), euros(c['dommages_a_charge'])),
        ligne(t('Retenue proposée sur la caution'), euros(c['retenue_proposee'])),
        const SizedBox(height: 8),
      ],
      Align(
        alignment: Alignment.centerLeft,
        child: OutlinedButton.icon(
          onPressed: () => _ouvrirDommage(null),
          icon: const Icon(Icons.add),
          label: Text(t('Ajouter un dommage')),
        ),
      ),
    ], ouverte: dommages.isNotEmpty && _statut == 'terminee', sousTitre: total > 0 ? euros(total) : null);
  }

