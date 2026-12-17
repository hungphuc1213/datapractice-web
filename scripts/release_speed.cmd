@echo off
rem scripts/release_speed.cmd - speed (2026-12-16): server settings, API + worker, web. No password (SSH key).
cd /d "%~dp0.."
set "NOPAUSE=1"
call scripts\server.cmd
echo RUNNING> scripts\release_speed.log
scp -q -o BatchMode=yes scripts\server\tune_speed.sh %SERVER%:/tmp/tune_speed.sh
ssh -o BatchMode=yes %SERVER% "bash /tmp/tune_speed.sh" >> scripts\release_speed.log 2>&1
call scripts\deploy_server.cmd > scripts\deploy_server.log 2>&1 || (echo SERVER FAILED>> scripts\release_speed.log & goto :end)
call scripts\deploy_web.cmd > scripts\deploy_web.log 2>&1 || (echo WEB FAILED>> scripts\release_speed.log & goto :end)
echo DONE>> scripts\release_speed.log
:end
exit
