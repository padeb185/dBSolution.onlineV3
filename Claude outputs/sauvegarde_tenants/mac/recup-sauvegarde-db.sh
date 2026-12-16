#!/bin/bash
# Récupère sur le Mac le dépôt restic des sauvegardes PostgreSQL de srv1 (un snapshot par tenant).
#   Copie miroir : ~/backups/carscosts-db-restic   + copie sur le NAS (partage monté automatiquement)
#   Journal      : ~/backups/logs/recup-sauvegarde-db.log
# Lancé chaque jour par launchd (com.carscosts.recup-db), ou à la main.
set -euo pipefail
umask 077

SSH_HOTE="padeb@187.77.163.177"
SSH_PORT=2222
DEPOT_DISTANT="/var/backups/restic/"
DEPOT_LOCAL="$HOME/backups/carscosts-db-restic"
NAS_URL="smb://10.150.200.4/home"                    # NAS Synology, partage « home »
NAS="/Volumes/home/backups/carscosts-db-restic"
TROUSSEAU="carscosts-restic"                         # mot de passe du dépôt dans le Trousseau macOS
LOG="$HOME/backups/logs/recup-sauvegarde-db.log"
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"

mkdir -p "$DEPOT_LOCAL" "$(dirname "$LOG")"
log()   { echo "== $(date '+%F %T') $*" | tee -a "$LOG"; }
echec() { log "ÉCHEC : $*"; osascript -e "display notification \"$*\" with title \"Sauvegarde base CarsCosts\"" 2>/dev/null || true; exit 1; }

command -v restic >/dev/null || echec "restic introuvable (brew install restic)"
log "début"

# 1) Copie miroir du dépôt (restic a déjà appliqué la rétention sur le serveur)
rsync -a --delete --partial -e "ssh -p $SSH_PORT -o BatchMode=yes -o ConnectTimeout=20" \
  "$SSH_HOTE:$DEPOT_DISTANT" "$DEPOT_LOCAL/" >>"$LOG" 2>&1 || echec "rsync depuis srv1"
log "copie OK ($(du -sh "$DEPOT_LOCAL" | cut -f1))"

# 2) Contrôle que la copie est lisible, et état de la dernière sauvegarde de chaque tenant
export RESTIC_REPOSITORY="$DEPOT_LOCAL"
export RESTIC_PASSWORD_COMMAND="security find-generic-password -s $TROUSSEAU -w"
restic snapshots --tag carscosts-db --latest 1 --group-by tags --compact >>"$LOG" 2>&1 \
  || echec "dépôt local illisible (mot de passe dans le Trousseau ?)"
DERNIER=$(restic snapshots --tag carscosts-db --json | python3 -c 'import json,sys; s=json.load(sys.stdin); print(max(x["time"] for x in s)[:10] if s else "")')
AUJ=$(date +%F); HIER=$(date -v-1d +%F)
[ "$DERNIER" = "$AUJ" ] || [ "$DERNIER" = "$HIER" ] || echec "dernière sauvegarde du serveur trop ancienne : ${DERNIER:-aucune}"
log "dernière sauvegarde serveur : $DERNIER"

# 3) Le dimanche : vérification complète de la structure du dépôt local
[ "$(date +%u)" = 7 ] && { restic check >>"$LOG" 2>&1 && log "vérification OK" || echec "restic check"; }

# 4) Copie sur le NAS : monte le partage « home » s'il ne l'est pas (identifiants du Trousseau, enregistrés par le Finder)
MONTE_ICI=0
if [ ! -d "/Volumes/home" ]; then
  osascript -e "mount volume \"$NAS_URL\"" >>"$LOG" 2>&1 && MONTE_ICI=1 || true
  for _ in 1 2 3 4 5 6 7 8 9 10; do [ -d "/Volumes/home" ] && break; sleep 2; done
fi
if [ -d "/Volumes/home" ]; then
  mkdir -p "$NAS"
  rsync -a --delete "$DEPOT_LOCAL/" "$NAS/" >>"$LOG" 2>&1 && log "NAS OK ($(du -sh "$NAS" | cut -f1))" || echec "copie NAS"
  [ "$MONTE_ICI" = 1 ] && diskutil unmount "/Volumes/home" >>"$LOG" 2>&1 || true
else
  echec "NAS injoignable ($NAS_URL) : copie NAS non faite"
fi
log "terminé"
