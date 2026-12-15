#!/bin/bash
# Sort un tenant de la copie locale du dépôt et, au choix, le restaure dans le PostgreSQL local du Mac.
#   extraire-tenant.sh --liste                         liste des tenants et de leurs sauvegardes
#   extraire-tenant.sh <schéma> [snapshot|latest]      écrit ~/backups/extraits/tenant_<schéma>_<date>.dump
#   extraire-tenant.sh <schéma> [snapshot] --restaurer restaure aussi dans la base locale (schéma remplacé)
set -euo pipefail
export PATH="/opt/homebrew/opt/postgresql@19/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
export RESTIC_REPOSITORY="$HOME/backups/carscosts-db-restic"
export RESTIC_PASSWORD_COMMAND="security find-generic-password -s carscosts-restic -w"
PG_DB_LOCAL="${PG_DB_LOCAL:-dbsolution_db}"; PG_PORT_LOCAL="${PG_PORT_LOCAL:-5432}"

if [ "${1:-}" = "--liste" ]; then
  restic snapshots --tag carscosts-db --group-by tags --compact; exit
fi
S="${1:?schéma du tenant, ou --liste}"; SNAP="${2:-latest}"; MODE="${3:-}"
[ "$SNAP" = "--restaurer" ] && { SNAP=latest; MODE=--restaurer; }
[[ "$S" =~ ^[a-z0-9_]+$ ]] || { echo "nom de schéma invalide"; exit 1; }
NOM=$([ "$S" = public ] && echo public.dump || echo "tenant_$S.dump")

mkdir -p "$HOME/backups/extraits"
F="$HOME/backups/extraits/${NOM%.dump}_$(date +%Y%m%d_%H%M).dump"
restic dump --tag "tenant:$S" "$SNAP" "/var/backups/carscosts/dumps/$NOM" > "$F"
echo "Extrait : $F ($(du -h "$F" | cut -f1))"

if [ "$MODE" = "--restaurer" ]; then
  read -r -p "Remplacer le schéma $S de la base locale $PG_DB_LOCAL ? (oui/non) " R
  [ "$R" = oui ] || { echo "Abandon, rien n'a été modifié."; exit 0; }
  psql -p "$PG_PORT_LOCAL" -d "$PG_DB_LOCAL" -v ON_ERROR_STOP=1 -c "DROP SCHEMA IF EXISTS \"$S\" CASCADE;"
  pg_restore -p "$PG_PORT_LOCAL" -d "$PG_DB_LOCAL" --no-owner --no-privileges "$F"
  echo "Schéma $S restauré dans $PG_DB_LOCAL (local)."
fi
