#!/usr/bin/env bash
# scripts/server/tune_speed.sh - speed settings in .env.production (2026-12-16): 3 grading jobs at a time
# (each runs its tests in parallel), 2 API processes. The server has 12 CPUs and 16 GB.
set -euo pipefail
cd /opt/lydata
set_kv() {
  if grep -q "^$1=" .env.production; then sed -i "s/^$1=.*/$1=$2/" .env.production; else echo "$1=$2" >> .env.production; fi
}
set_kv WORKER_CONCURRENCY 3
set_kv API_WORKERS 2
grep -E '^(WORKER_CONCURRENCY|API_WORKERS)=' .env.production
