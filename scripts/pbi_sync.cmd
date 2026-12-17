@echo off
rem Power BI course on localhost, second step: start api + worker, migrate, sync the changed problems (no Docker rebuild).
cd /d "%~dp0.."
echo RUNNING > "%~dp0pbi_sync.log"
(
echo === start api + worker ===
docker compose up -d api worker
echo === migrations ===
docker compose run --rm -w /repo/apps/api tools alembic upgrade head
echo === sync ===
docker compose run --rm tools python scripts/sync_problems.py problems/ --db
echo === save state ===
docker compose run --rm tools python scripts/dev_state.py --save
echo === check ===
docker compose ps
) > "%~dp0pbi_sync_full.log" 2>&1
echo DONE >> "%~dp0pbi_sync.log"
