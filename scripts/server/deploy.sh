#!/usr/bin/env bash
# scripts/server/deploy.sh — build and (re)start LYDATA on the Linux server. Run from anywhere:
#   bash /opt/lydata/scripts/server/deploy.sh          # normal deploy (sync only changed problems)
#   bash /opt/lydata/scripts/server/deploy.sh full     # re-validate every problem with the grader
# Usually started by scripts\deploy_server.cmd on Windows (upload + this script). Idempotent.
set -euo pipefail
cd "$(dirname "$0")/../.."
ROOT="$(pwd)"
ENV_FILE="$ROOT/.env.production"
COMPOSE=(docker compose -f docker-compose.prod.yml --env-file "$ENV_FILE")

say() { printf '\n=== %s ===\n' "$*"; }

# --- First run: create .env.production with fresh secrets ------------------------------------------------
if [[ ! -f "$ENV_FILE" ]]; then
  say "First run: creating .env.production"
  ip="$(curl -fsS --max-time 10 https://api.ipify.org || hostname -I | awk '{print $1}')"
  cp deploy/env.production.example "$ENV_FILE"
  sed -i \
    -e "s|^POSTGRES_PASSWORD=.*|POSTGRES_PASSWORD=$(openssl rand -hex 24)|" \
    -e "s|^JWT_SECRET=.*|JWT_SECRET=$(openssl rand -hex 32)|" \
    -e "s|^API_DOMAIN=.*|API_DOMAIN=api.${ip//./-}.sslip.io|" \
    "$ENV_FILE"
  chmod 600 "$ENV_FILE"
  echo "Created $ENV_FILE (API_DOMAIN=api.${ip//./-}.sslip.io)."
fi
# shellcheck disable=SC1090
set -a; source "$ENV_FILE"; set +a
mkdir -p build/practice-public build/practice-grading

say "1/6 Grading sandboxes (cached when unchanged)"
docker build -q -f sandboxes/sql/Dockerfile -t practice-sandbox-sql:latest .
docker build -q -f sandboxes/python/Dockerfile -t practice-sandbox-python:latest .
docker build -q -f sandboxes/excel/Dockerfile -t practice-sandbox-excel:latest .
docker build -q -f sandboxes/git/Dockerfile -t practice-sandbox-git:latest .

say "2/6 App image (api + worker + tools)"
"${COMPOSE[@]}" build api

say "3/6 Database + Redis"
"${COMPOSE[@]}" up -d --wait postgres redis

say "4/6 Database migrations"
"${COMPOSE[@]}" --profile tools run --rm -w /repo/apps/api tools alembic upgrade head

say "5/6 Sync problems (datasets, expected answers, DB rows)"
VALIDATE=()
[[ "${1:-}" == "full" ]] && VALIDATE=(--validate-all)
"${COMPOSE[@]}" --profile tools run --rm tools python scripts/sync_problems.py problems/ --db "${VALIDATE[@]}"
"${COMPOSE[@]}" --profile tools stop grader-postgres >/dev/null 2>&1 || true

say "6/6 Start api, worker, caddy, backup"
"${COMPOSE[@]}" up -d --remove-orphans api worker caddy backup
docker image prune -f >/dev/null

say "Health check https://$API_DOMAIN/api/auth/providers"
if curl -fsS --retry 20 --retry-delay 3 --retry-all-errors --max-time 10 "https://$API_DOMAIN/api/auth/providers"; then
  echo
  echo "DEPLOY OK. API_URL for scripts\\server.cmd on Windows: https://$API_DOMAIN"
else
  echo "API not reachable over HTTPS yet. Check: ports 80/443 open, then: ${COMPOSE[*]} logs caddy api"
  exit 1
fi
