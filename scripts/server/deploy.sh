#!/usr/bin/env bash
# scripts/server/deploy.sh — build and (re)start LYDATA on the Linux server. Run from anywhere:
#   bash /opt/lydata/scripts/server/deploy.sh          # normal deploy (sync only changed problems)
#   bash /opt/lydata/scripts/server/deploy.sh full     # re-validate every problem with the grader
#   bash /opt/lydata/scripts/server/deploy.sh force    # rebuild every problem version (datasets, expected)
# Usually started by scripts\deploy_server.cmd on Windows (upload + this script). Idempotent.
# LYDATA_MODE=tunnel on the first run (DEPLOY_MODE=tunnel in scripts\server.cmd): server without a public IP
# (home / office LAN). The API is published through a Cloudflare quick tunnel instead of Caddy on ports 80/443.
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
  if [[ "${LYDATA_MODE:-}" == "tunnel" ]]; then
    # No public IP: Caddy is not started; ":80" only keeps the compose file valid.
    sed -i -e "s|^API_DOMAIN=.*|API_DOMAIN=:80|" "$ENV_FILE"
    printf '\n# Published through a Cloudflare quick tunnel (scripts/server/tunnel_url.sh prints the address)\nLYDATA_TUNNEL=1\n' >> "$ENV_FILE"
  fi
  chmod 600 "$ENV_FILE"
  echo "Created $ENV_FILE."
fi
# Values with spaces or < > & … (e.g. SMTP_FROM=Name <mail>) must be quoted before bash can source the file.
# shellcheck source=scripts/server/env_quote.sh
source "$ROOT/scripts/server/env_quote.sh"
env_quote_file "$ENV_FILE"
# shellcheck disable=SC1090
set -a; source "$ENV_FILE"; set +a
mkdir -p build/practice-public build/practice-grading

# Lesson / quiz / topic texts edited in Sanity overwrite the Git copies just written by sync_problems.py
# (architecture §12). No-op when CONTENT_SOURCE != sanity; a failure only warns (the Git texts stay).
sync_sanity() {
  "${COMPOSE[@]}" exec -T api python -m app.cli sync-sanity \
    || echo "WARN: Sanity sync failed or skipped some documents. Check: ${COMPOSE[*]} exec api python -m app.cli sync-sanity"
}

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
# "force": rebuild every problem version even when unchanged, e.g. after a grader fix that changes the files
# written per version (expected.csv). Usage on Windows: scripts\deploy_server.cmd force
[[ "${1:-}" == "force" ]] && VALIDATE=(--force)
"${COMPOSE[@]}" --profile tools run --rm tools python scripts/sync_problems.py problems/ --db "${VALIDATE[@]}"
"${COMPOSE[@]}" --profile tools stop grader-postgres >/dev/null 2>&1 || true

if [[ "${LYDATA_TUNNEL:-}" == "1" ]]; then
  say "6/6 Start api, worker, backup, tunnel"
  "${COMPOSE[@]}" stop caddy >/dev/null 2>&1 || true
  "${COMPOSE[@]}" --profile tunnel up -d --remove-orphans api worker backup tunnel
  docker image prune -f >/dev/null
  sync_sanity
  url="$(bash scripts/server/tunnel_url.sh || true)"
  [[ -n "$url" ]] || { echo "Tunnel address not found. Check: ${COMPOSE[*]} --profile tunnel logs tunnel"; exit 1; }
  say "Health check $url/api/auth/providers"
  if curl -fsS --retry 20 --retry-delay 3 --retry-all-errors --max-time 10 "$url/api/auth/providers"; then
    echo
    echo "DEPLOY OK. API_URL (tunnel, changes after a reboot): $url"
    echo "Next on Windows: scripts\deploy_web.cmd (reads this address by itself when DEPLOY_MODE=tunnel)."
  else
    echo "API not reachable through the tunnel yet. Check: ${COMPOSE[*]} logs api; ${COMPOSE[*]} --profile tunnel logs tunnel"
    exit 1
  fi
  exit 0
fi

say "6/6 Start api, worker, caddy, backup"
"${COMPOSE[@]}" up -d --remove-orphans api worker caddy backup
docker image prune -f >/dev/null
sync_sanity

say "Health check https://$API_DOMAIN/api/auth/providers"
if curl -fsS --retry 20 --retry-delay 3 --retry-all-errors --max-time 10 "https://$API_DOMAIN/api/auth/providers"; then
  echo
  echo "DEPLOY OK. API_URL for scripts\\server.cmd on Windows: https://$API_DOMAIN"
else
  echo "API not reachable over HTTPS yet. Check: ports 80/443 open, then: ${COMPOSE[*]} logs caddy api"
  exit 1
fi
