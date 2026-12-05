import pathlib
p = pathlib.Path("locations_ecran.dart")
t = p.read_text()


def sub(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:70])
    t = t.replace(a, b)


sub("""import 'package:intl/intl.dart';
import 'package:material_ui/material_ui.dart';""", """import 'package:image_picker/image_picker.dart';
import 'package:intl/intl.dart';
import 'package:material_ui/material_ui.dart';""")
sub("""import 'formules_ecran.dart';
""", """import 'formules_ecran.dart';
import 'locations_stats_ecran.dart';
""")
sub("""Map<String, String> get modesPaiementLocation => {""", """Map<String, String> get modesRestitution => {
      'virement': t('Virement'),
      'especes': t('Espèces'),
    };

Map<String, String> get statutsCaution => {
      'aucune': t('Pas de caution'),
      'attendue': t('Caution attendue'),
      'recue': t('Caution reçue'),
      'rendue': t('Caution rendue'),
      'retenue': t('Caution retenue en partie'),
      'encaissee': t('Caution encaissée'),
    };

Color couleurStatutCaution(String? s) => switch (s) {
      'attendue' => Colors.red,
      'recue' => Colors.orange,
      'rendue' => Colors.green,
      'retenue' || 'encaissee' => Colors.deepOrange,
      _ => Colors.grey,
    };

Map<String, String> get categoriesDommage => {
      'carrosserie': t('Carrosserie'),
      'mecanique': t('Mécanique / moteur / boîte'),
      'pneus_jantes': t('Pneus et jantes'),
      'interieur': t('Intérieur'),
      'vitrage': t('Vitrage / éclairage'),
      'immobilisation': t('Immobilisation du véhicule'),
      'autre': t('Autre'),
    };

Map<String, String> get modesPaiementLocation => {""")
sub("""      appBar: AppBar(title: Text('${t('Locations')} – ${widget.vehicule['marque']} ${widget.vehicule['modele']}')),""", """      appBar: AppBar(
        title: Text('${t('Locations')} – ${widget.vehicule['marque']} ${widget.vehicule['modele']}'),
        actions: [
          IconButton(
            tooltip: t('Statistiques des locations'),
            icon: const Icon(Icons.bar_chart),
            onPressed: () => Navigator.push(
                context, MaterialPageRoute(builder: (_) => LocationsStatsEcran(vehicule: widget.vehicule))),
          ),
        ],
      ),""")
sub("""                    subtitle: Text([
                      '${dateHeure(l['date_debut'])} → ${dateHeure(l['date_fin'])}',
                      statutsLocation[l['statut']] ?? l['statut'].toString(),
                    ].join('\\n')),""", """                    subtitle: Text([
                      '${dateHeure(l['date_debut'])} → ${dateHeure(l['date_fin'])}',
                      [
                        statutsLocation[l['statut']] ?? l['statut'].toString(),
                        if (!{'aucune', null}.contains(((l['etat'] as Map?)?['calcul'] as Map?)?['caution_statut']))
                          statutsCaution[((l['etat'] as Map?)?['calcul'] as Map?)?['caution_statut']] ?? '',
                      ].join(' · '),
                    ].join('\\n')),""")
sub("""    'km_retour', 'etat_retour', 'dommages_retour', 'frais_supplementaires', 'retenue_caution',
    'conditions_generales', 'remarques',
  ];""", """    'km_retour', 'etat_retour', 'dommages_retour', 'frais_supplementaires', 'retenue_caution', 'retenue_motif',
    'conditions_generales', 'remarques',
  ];""")
sub("""  final Map<String, dynamic> _v = {};
  Map<String, dynamic>? _location;""", """  final Map<String, dynamic> _v = {};
  /// Suivi de la caution (enregistré à part : modifiable aussi après le retour du véhicule)
  final Map<String, dynamic> _cau = {};
  Map<String, dynamic>? _location;""")
sub("""      for (final b in _bools) {
        _v[b] = source[b] ?? (b != 'assurance_location_autorisee');
      }
      _location = nouveau ? null : source;""", """      for (final b in _bools) {
        _v[b] = source[b] ?? (b != 'assurance_location_autorisee');
      }
      _cau['caution_recue_le'] = source['caution_recue_le'];
      _cau['caution_rendue_le'] = source['caution_rendue_le'];
      _cau['caution_mode_restitution'] = source['caution_mode_restitution'] ?? source['caution_mode'] ?? 'virement';
      if (_cau['caution_mode_restitution'] == 'aucune') _cau['caution_mode_restitution'] = 'virement';
      _location = nouveau ? null : source;""")
sub("""      'frais_supplementaires': n('frais_supplementaires') ?? '0',
      'retenue_caution': n('retenue_caution') ?? '0',
      ..._v,""", """      'frais_supplementaires': n('frais_supplementaires') ?? '0',
      ..._v,""")
sub("""  Widget _champ(String nom, String libelle,
          {TextInputType? clavier, String? suffixe, int lignes = 1, String? aide, bool actif = true}) =>
      Padding(
        padding: const EdgeInsets.only(bottom: 12),
        child: TextField(
          controller: _c[nom],
          enabled: actif && !_verrouille,""", """  Widget _champ(String nom, String libelle,
          {TextInputType? clavier, String? suffixe, int lignes = 1, String? aide, bool actif = true,
          bool toujours = false}) =>
      Padding(
        padding: const EdgeInsets.only(bottom: 12),
        child: TextField(
          controller: _c[nom],
          enabled: actif && (toujours || !_verrouille),""")
sub("""                  _nombre('frais_supplementaires', t('Frais supplémentaires (carburant, nettoyage, retard…)'), suffixe: '€'),
                  _nombre('retenue_caution', t('Retenue sur la caution'), suffixe: '€'),
                ], ouverte: _statut == 'en_cours'),""", """                  _nombre('frais_supplementaires', t('Frais supplémentaires (carburant, nettoyage, retard…)'), suffixe: '€'),
                ], ouverte: _statut == 'en_cours'),
              _sectionDommages(),
              _sectionCaution(),""")
sub("""          if (caution > 0) ...[
            ligne(t('Caution'), euros(caution)),
            ligne(t('Caution à rendre'), euros(c['caution_a_rendre']), gras: true),
          ],""", """          if ((enDouble(c['total_dommages']) ?? 0) > 0) ...[
            const Divider(),
            ligne(t('Réparations des dommages'), euros(c['total_dommages'])),
            if (c['dommages_a_charge'] != c['total_dommages'])
              ligne(t('À charge du locataire (limité à la franchise)'), euros(c['dommages_a_charge'])),
            ligne(t('Dû au retour (dommages, km, frais)'), euros(c['du_au_retour']), gras: true),
          ],
          if (caution > 0) ...[
            const Divider(),
            ligne(t('Caution'), '${euros(caution)} · ${statutsCaution[c['caution_statut']] ?? ''}'),
            if ((enDouble(_location?['retenue_caution']) ?? 0) > 0)
              ligne(t('Retenue sur la caution'), euros(_location?['retenue_caution'])),
            ligne(t('Caution à rendre'), euros(c['caution_a_rendre']), gras: true),
          ],
          if ((enDouble(c['reste_a_reclamer']) ?? 0) > 0 && (enDouble(c['total_dommages']) ?? 0) > 0)
            ligne(t('Reste à réclamer au locataire'), euros(c['reste_a_reclamer']), gras: true),""")
methodes = pathlib.Path("/tmp/methodes_caution.dart").read_text()
sub("""  List<Widget> _actions() {""", methodes + """
  List<Widget> _actions() {""")
t += pathlib.Path("/tmp/dommage_ecran.dart").read_text()
p.write_text(t)
print("ok")
