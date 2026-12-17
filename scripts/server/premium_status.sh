#!/usr/bin/env bash
# scripts/server/premium_status.sh - Premium plans by end date state, then one run of the reminder / close job.
set -euo pipefail
cd /opt/lydata
COMPOSE=(docker compose -f docker-compose.prod.yml --env-file .env.production)
echo "role | end date | accounts (plan = premium)"
"${COMPOSE[@]}" exec -T postgres psql -U practice -d practice -At -c "
  SELECT role, CASE WHEN premium_until IS NULL THEN 'no end date' WHEN premium_until > now() THEN 'running' ELSE 'ended' END, count(*)
  FROM users WHERE plan = 'premium' GROUP BY 1, 2 ORDER BY 1, 2"
echo "--- premium-check"
"${COMPOSE[@]}" exec -T api python -m app.cli premium-check
