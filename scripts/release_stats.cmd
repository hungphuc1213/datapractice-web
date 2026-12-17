@echo off
rem scripts/release_stats.cmd - dashboard counts from 15/12/2026: API + check (scripts\analytics_check.log) + web.
cd /d "%~dp0.."
set "NOPAUSE=1"
call scripts\server.cmd
echo RUNNING> scripts\release_stats.log
call scripts\deploy_server.cmd > scripts\deploy_server.log 2>&1 || (echo SERVER FAILED>> scripts\release_stats.log & goto :end)
ssh -o BatchMode=yes %SERVER% "cd %REMOTE_DIR% && docker compose -f docker-compose.prod.yml --env-file .env.production exec -T api python -m app.cli analytics-check --period all" > scripts\analytics_check.log 2>&1
call scripts\deploy_web.cmd > scripts\deploy_web.log 2>&1 || (echo WEB FAILED>> scripts\release_stats.log & goto :end)
echo DONE>> scripts\release_stats.log
:end
exit
