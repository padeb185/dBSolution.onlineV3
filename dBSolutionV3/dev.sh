#!/bin/zsh
# Serveur Django local pour développer l'application des particuliers sans déployer.
#   ./dev.sh            migrations du tenant des particuliers puis serveur sur le port 8000
#   ./dev.sh vite       serveur seulement (sans migrations)
# Le serveur se recharge tout seul à chaque modification d'un fichier .py ;
# le catalogue des marques (particulier/donnees/marques_modeles.json) est relu sans redémarrage.
cd "${0:A:h}" || exit 1
# Environnement Python du projet (Django) activé automatiquement s'il existe
if [[ -z "$VIRTUAL_ENV" && -f .venv312/bin/activate ]]; then
  source .venv312/bin/activate
fi
export DEBUG=True                       # achats de test acceptés, erreurs détaillées, HTTP local
# iPhone réel sur le même Wi-Fi : l'adresse IP du Mac est acceptée par Django (ALLOWED_HOSTS_DEV)
IP_LOCALE=$(ipconfig getifaddr en0 2>/dev/null || ipconfig getifaddr en1 2>/dev/null)
if [[ -n "$IP_LOCALE" ]]; then
  export ALLOWED_HOSTS_DEV="${ALLOWED_HOSTS_DEV:+$ALLOWED_HOSTS_DEV,}$IP_LOCALE"
fi
if [[ "$1" != "vite" ]]; then
  python manage.py migrate_schemas --schema=particuliers || exit 1
fi
echo "API locale : http://127.0.0.1:8000/api/v1  (émulateur Android : http://10.0.2.2:8000/api/v1${IP_LOCALE:+ · iPhone réel : http://$IP_LOCALE:8000/api/v1})"
exec python manage.py runserver 0.0.0.0:8000
