#!/usr/bin/env bash
# scripts/server/perf_stats.sh - grading timings (queue wait, grading time) per problem type and mode.
set -euo pipefail
cd /opt/lydata
COMPOSE=(docker compose -f docker-compose.prod.yml --env-file .env.production)
echo "cpus=$(nproc) mem=$(free -m | awk '/Mem/{print $2}')MB load=$(cut -d' ' -f1-3 /proc/loadavg)"
grep -E '^(WORKER_CONCURRENCY|API_WORKERS|SANDBOX_RUNTIME)=' .env.production || echo "(defaults: WORKER_CONCURRENCY=2 API_WORKERS=2)"
"${COMPOSE[@]}" exec -T postgres psql -U practice -d practice -c "
  SELECT p.type, s.mode, count(*) AS n,
         round(percentile_cont(0.5) WITHIN GROUP (ORDER BY extract(epoch FROM s.started_at - s.created_at))::numeric, 2) AS wait_p50,
         round(percentile_cont(0.9) WITHIN GROUP (ORDER BY extract(epoch FROM s.started_at - s.created_at))::numeric, 2) AS wait_p90,
         round(percentile_cont(0.5) WITHIN GROUP (ORDER BY extract(epoch FROM s.finished_at - s.started_at))::numeric, 2) AS grade_p50,
         round(percentile_cont(0.9) WITHIN GROUP (ORDER BY extract(epoch FROM s.finished_at - s.started_at))::numeric, 2) AS grade_p90
  FROM submissions s JOIN problems p ON p.id = s.problem_id
  WHERE s.created_at > now() - interval '14 days' AND s.finished_at IS NOT NULL
  GROUP BY 1, 2 ORDER BY 1, 2;"
"${COMPOSE[@]}" exec -T postgres psql -U practice -d practice -c "
  SELECT p.type, round(avg(n), 1) AS tests_per_problem, max(n) AS max_tests
  FROM (SELECT problem_id, count(DISTINCT test_id) AS n FROM problem_tests GROUP BY 1) t JOIN problems p ON p.id = t.problem_id GROUP BY 1;"
"${COMPOSE[@]}" exec -T postgres psql -U practice -d practice -c "
  SELECT extract(epoch FROM s.started_at - s.created_at)::numeric(6,2) AS wait, extract(epoch FROM s.finished_at - s.started_at)::numeric(6,2) AS grade, p.type, s.mode
  FROM submissions s JOIN problems p ON p.id = s.problem_id WHERE s.finished_at IS NOT NULL ORDER BY s.created_at DESC LIMIT 12;"
"${COMPOSE[@]}" logs --since 24h worker 2>&1 | grep -ciE "error|exception" || true
echo "--- worker"
"${COMPOSE[@]}" logs --since 15m worker 2>&1 | grep -E "worker ready|Traceback|ERROR" | tail -5 || true
"${COMPOSE[@]}" ps --format '{{.Service}} {{.Status}}' 2>/dev/null | grep -E "api|worker" || true
