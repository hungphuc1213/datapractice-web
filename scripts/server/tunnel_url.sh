#!/usr/bin/env bash
# scripts/server/tunnel_url.sh — print the current https://<random>.trycloudflare.com address of the API tunnel
# (servers with LYDATA_TUNNEL=1). Waits up to 60 s for the tunnel to come up. Used by deploy.sh and, over ssh,
# by scripts\deploy_web.cmd on Windows. Prints nothing and exits 1 when no address is found.
set -euo pipefail
cd "$(dirname "$0")/../.."
for _ in $(seq 1 30); do
  url="$(docker compose -f docker-compose.prod.yml --env-file .env.production --profile tunnel logs tunnel 2>&1 \
    | grep -o 'https://[a-z0-9-]*\.trycloudflare\.com' | tail -n 1 || true)"
  if [[ -n "$url" ]]; then echo "$url"; exit 0; fi
  sleep 2
done
exit 1
