import 'package:material_ui/material_ui.dart';

/// Icônes en couleurs (mêmes images que dBSolution : theme/static/icons, réduites dans assets/icones/).
/// Nom = fichier sans extension (ex. 'km', 'pompe_a_essence'). Fichier absent : icône [repli] teintée.
class IconeCouleur extends StatelessWidget {
  const IconeCouleur(this.nom, {super.key, this.taille = 32, this.repli = Icons.circle_outlined});

  final String nom;
  final double taille;
  final IconData repli;

  @override
  Widget build(BuildContext context) => Image.asset(
        'assets/icones/$nom.png',
        width: taille,
        height: taille,
        fit: BoxFit.contain,
        filterQuality: FilterQuality.medium,
        errorBuilder: (_, __, ___) => Icon(repli, size: taille * 0.8, color: Theme.of(context).colorScheme.primary),
      );
}

/// Icône Material dans une pastille de couleur (fonctions sans image dans dBSolution : carte, simulateur…).
class IconeTeintee extends StatelessWidget {
  const IconeTeintee(this.icone, this.couleur, {super.key, this.taille = 32});

  final IconData icone;
  final Color couleur;
  final double taille;

  @override
  Widget build(BuildContext context) => Container(
        width: taille,
        height: taille,
        decoration: BoxDecoration(color: couleur.withValues(alpha: 0.15), borderRadius: BorderRadius.circular(taille * 0.28)),
        child: Icon(icone, color: couleur, size: taille * 0.62),
      );
}
