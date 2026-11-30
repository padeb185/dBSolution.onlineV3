"""
Cotes constructeur des moteurs : alésage (mm), course (mm), taux de compression (x:1).

Clé : (motoriste, code_moteur) tels qu'écrits dans data/moteurs.py (casse ignorée).
Valeur : (alesage_mm, course_mm, taux_compression) — None si inconnu.

Lu par :  python manage.py recuperer_metrologie_moteurs --all
(et par create_moteur si les clés alesage_mm / course_mm / taux_compression sont ajoutées à moteurs.py).
Ne mettre ici que des valeurs vérifiées (fiche constructeur, manuel d'atelier).
"""
COTES = {
    # ("Volkswagen", "EA888"): (82.5, 92.8, 9.6),
}
