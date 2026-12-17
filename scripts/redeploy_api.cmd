@echo off
rem scripts/redeploy_api.cmd - deploy the API + worker only, log in scripts\redeploy_api.log. No password (SSH key).
cd /d "%~dp0.."
set "NOPAUSE=1"
echo RUNNING> scripts\redeploy_api.log
call scripts\deploy_server.cmd >> scripts\redeploy_api.log 2>&1 && (echo DONE>> scripts\redeploy_api.log) || (echo FAILED>> scripts\redeploy_api.log)
exit
