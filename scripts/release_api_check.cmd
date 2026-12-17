@echo off
rem scripts/release_api_check.cmd - deploy the API, then print the admin dashboard data once (scripts\analytics_check.log).
cd /d "%~dp0.."
set "NOPAUSE=1"
call scripts\server.cmd
call scripts\deploy_server.cmd > scripts\deploy_server.log 2>&1 || (echo DEPLOY FAILED>> scripts\analytics_check.log & goto :end)
ssh -o BatchMode=yes %SERVER% "cd %REMOTE_DIR% && docker compose -f docker-compose.prod.yml --env-file .env.production exec -T api python -m app.cli analytics-check --period 30d && docker compose -f docker-compose.prod.yml --env-file .env.production exec -T api python -m app.cli analytics-check --period all" > scripts\analytics_check.log 2>&1
echo EXIT %errorlevel%>> scripts\analytics_check.log
:end
echo CHECK DONE>> scripts\analytics_check.log
