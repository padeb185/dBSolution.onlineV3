#!/bin/bash
# Installe la sauvegarde PostgreSQL par tenant (restic) sur srv1.  À lancer en sudo depuis le dossier copié :
#   sudo bash installer-sur-serveur.sh
set -euo pipefail
cd "$(dirname "$0")"
command -v restic >/dev/null || apt-get install -y restic
restic version

install -m 750 -o root -g root carscosts-backup-tenants.sh /usr/local/sbin/carscosts-backup-tenants.sh
install -m 750 -o root -g root restaurer-tenant.sh       /usr/local/sbin/restaurer-tenant.sh
[ -e /etc/carscosts-backup.conf ] || install -m 600 -o root -g root carscosts-backup.conf /etc/carscosts-backup.conf
sed -i '/^KEEP=/d' /etc/carscosts-backup.conf      # l'ancienne rétention (3 ans) ne doit plus primer
install -m 644 carscosts-backup-tenants.service /etc/systemd/system/
install -m 644 carscosts-backup-tenants.timer   /etc/systemd/system/

. /etc/carscosts-backup.conf
if [ ! -s "$RESTIC_PASSWORD_FILE" ]; then
  echo "Mot de passe du dépôt absent : créez $RESTIC_PASSWORD_FILE (chmod 600) puis relancez." >&2; exit 1
fi
export RESTIC_REPOSITORY RESTIC_PASSWORD_FILE
restic cat config >/dev/null 2>&1 || restic init

systemctl daemon-reload
systemctl enable --now carscosts-backup-tenants.timer
systemctl list-timers carscosts-backup-tenants.timer --no-pager
echo "Installé. Premier passage manuel : sudo systemctl start carscosts-backup-tenants.service"
