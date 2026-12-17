#!/usr/bin/env bash
# scripts/server/api_errors.sh - last API / worker errors (tracebacks and 5xx lines).
set -uo pipefail
cd /opt/lydata
COMPOSE=(docker compose -f docker-compose.prod.yml --env-file .env.production)
echo "--- api 5xx"
"${COMPOSE[@]}" logs --since 30m api 2>&1 | grep -E '" 50[0-9]' | tail -15
echo "--- api tracebacks"
"${COMPOSE[@]}" logs --since 30m api 2>&1 | grep -B2 -A30 "Traceback" | tail -80
echo "--- worker errors"
"${COMPOSE[@]}" logs --since 30m worker 2>&1 | grep -E "ERROR|Traceback|Exception" -A5 | tail -30
