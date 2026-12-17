@echo off
rem scripts/release_premium.cmd - Premium end dates (2026-12-15): API (reminder / close job) + check + web.
cd /d "%~dp0.."
set "NOPAUSE=1"
call scripts\server.cmd
echo RUNNING> scripts\release_premium.log
call scripts\deploy_server.cmd > scripts\deploy_server.log 2>&1 || (echo SERVER FAILED>> scripts\release_premium.log & goto :end)
ssh -o BatchMode=yes %SERVER% "bash %REMOTE_DIR%/scripts/server/premium_status.sh" > scripts\premium_check.log 2>&1
call scripts\deploy_web.cmd > scripts\deploy_web.log 2>&1 || (echo WEB FAILED>> scripts\release_premium.log & goto :end)
echo DONE>> scripts\release_premium.log
:end
exit
