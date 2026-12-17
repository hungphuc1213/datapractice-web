@echo off
rem Power BI course (DAX / Power Query on the web) on localhost: rebuild the python sandbox (grader), api + worker,
rem migrate, sync problems. Output in pbi_local2.log. Needs Docker Desktop running.
cd /d "%~dp0.."
echo RUNNING > "%~dp0pbi_local2.log"
(
echo === 1/5 python sandbox image ===
docker build -q -f sandboxes/python/Dockerfile -t practice-sandbox-python:latest .
echo === 2/5 api + worker ===
docker compose up -d --build api worker
echo === 3/5 migrations ===
docker compose run --rm --build -w /repo/apps/api tools alembic upgrade head
echo === 4/5 sync problems ===
docker compose run --rm tools python scripts/sync_problems.py problems/ --db
echo === 5/5 status ===
docker compose ps
echo === certificates ===
docker compose exec -T postgres psql -U practice -d practice -c "SELECT id, ref, title FROM certificates ORDER BY issued_at DESC LIMIT 5"
) > "%~dp0pbi_local2_full.log" 2>&1
echo DONE >> "%~dp0pbi_local2.log"
