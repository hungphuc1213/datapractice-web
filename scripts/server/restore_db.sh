#!/usr/bin/env bash
# scripts/server/restore_db.sh — replace the server database with a pg_dump -Fc file, then migrate + re-sync.
#   bash /opt/lydata/scripts/server/restore_db.sh /tmp/lydata.dump        (from scripts\export_db.cmd)
#   bash /opt/lydata/scripts/server/restore_db.sh backup:last/practice-latest.dump   (a nightly backup)
# Stops api + worker while restoring. Everything currently in the server database is overwritten.
set -euo pipefail
cd "$(dirname "$0")/../.."
COMPOSE=(docker compose -f docker-compose.prod.yml --env-file .env.production)
SRC="${1:?usage: restore_db.sh <file.dump | backup:<path inside the backups volume>>}"

"${COMPOSE[@]}" up -d --wait postgres
"${COMPOSE[@]}" stop api worker
if [[ "$SRC" == backup:* ]]; then
  docker run --rm -v lydata-backups:/backups:ro -v /tmp:/out alpine cp "/backups/${SRC#backup:}" /out/lydata-restore.dump
  SRC=/tmp/lydata-restore.dump
fi
"${COMPOSE[@]}" cp "$SRC" postgres:/tmp/restore.dump
"${COMPOSE[@]}" exec -T postgres pg_restore -U practice -d practice --clean --if-exists --no-owner --no-privileges /tmp/restore.dump || true
"${COMPOSE[@]}" exec -T postgres rm -f /tmp/restore.dump
"${COMPOSE[@]}" --profile tools run --rm -w /repo/apps/api tools alembic upgrade head
"${COMPOSE[@]}" --profile tools run --rm tools python scripts/sync_problems.py problems/ --db
"${COMPOSE[@]}" up -d api worker
echo "RESTORE DONE. Users: $("${COMPOSE[@]}" exec -T postgres psql -U practice -d practice -tAc 'SELECT count(*) FROM users')"
