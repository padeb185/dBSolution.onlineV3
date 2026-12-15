import 'package:intl/intl.dart';
import 'package:material_ui/material_ui.dart';
import 'package:provider/provider.dart';

import '../api/api_client.dart';
import '../l10n/langue.dart';

/// Appareils connectés au compte : dernière activité, déconnexion à distance.
class AppareilsEcran extends StatefulWidget {
  const AppareilsEcran({super.key});

  @override
  State<AppareilsEcran> createState() => _AppareilsEcranState();
}

class _AppareilsEcranState extends State<AppareilsEcran> {
  late Future<List<dynamic>> _liste;

  @override
  void initState() {
    super.initState();
    _charger();
  }

  void _charger() => _liste = context.read<ApiClient>().get('sessions/').then((r) => r as List<dynamic>);

  String _date(dynamic valeur) {
    final d = DateTime.tryParse('$valeur')?.toLocal();
    return d == null ? '' : DateFormat.yMMMd(localeIntl).add_Hm().format(d);
  }

  IconData _icone(String plateforme) => switch (plateforme) {
        'ios' || 'android' => Icons.smartphone,
        'macos' || 'windows' || 'linux' => Icons.laptop,
        _ => Icons.devices_other,
      };

  Future<void> _action(Future<dynamic> Function() appel, String message) async {
    try {
      await appel();
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(message)));
      setState(_charger);
    } on ApiException catch (e) {
      if (mounted) ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.message)));
    }
  }

  @override
  Widget build(BuildContext context) {
    final api = context.read<ApiClient>();
    return Scaffold(
      appBar: AppBar(title: Text(t('Appareils connectés'))),
      body: FutureBuilder<List<dynamic>>(
        future: _liste,
        builder: (context, etat) {
          if (etat.hasError) return Center(child: Text('${etat.error}'));
          if (!etat.hasData) return const Center(child: CircularProgressIndicator());
          final sessions = etat.data!.map((e) => Map<String, dynamic>.from(e as Map)).toList();
          final autres = sessions.where((s) => s['actuelle'] != true).length;
          return RefreshIndicator(
            onRefresh: () async => setState(_charger),
            child: ListView(
              children: [
                Padding(
                  padding: const EdgeInsets.all(16),
                  child: Text(t('Un appareil que vous ne reconnaissez pas ? Déconnectez-le, puis changez votre mot de passe.'),
                      style: Theme.of(context).textTheme.bodySmall),
                ),
                for (final s in sessions)
                  ListTile(
                    leading: Icon(_icone('${s['plateforme']}')),
                    title: Text('${s['nom'] ?? ''}'.isEmpty ? '${s['plateforme']}' : '${s['nom']}'),
                    subtitle: Text([
                      if (s['actuelle'] == true) t('Cet appareil'),
                      t('Connecté le {date}', {'date': _date(s['cree_le'])}),
                      t('Dernière activité : {date}', {'date': _date(s['derniere_activite'])}),
                    ].join('\n')),
                    isThreeLine: true,
                    trailing: s['actuelle'] == true
                        ? null
                        : IconButton(
                            tooltip: t('Déconnecter'),
                            icon: const Icon(Icons.logout),
                            onPressed: () =>
                                _action(() => api.delete('sessions/${s['id']}/'), t('Appareil déconnecté.')),
                          ),
                  ),
                if (autres > 0)
                  Padding(
                    padding: const EdgeInsets.all(16),
                    child: OutlinedButton.icon(
                      icon: const Icon(Icons.phonelink_erase),
                      label: Text(t('Déconnecter tous les autres appareils')),
                      onPressed: () => _action(
                          () => api.post('sessions/deconnecter-autres/'), t('Les autres appareils sont déconnectés.')),
                    ),
                  ),
              ],
            ),
          );
        },
      ),
    );
  }
}
