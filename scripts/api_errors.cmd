@echo off
rem scripts/api_errors.cmd - recent API / worker errors from the server (scripts\api_errors.log). No password.
cd /d "%~dp0.."
call scripts\server.cmd
echo RUNNING> scripts\api_errors.log
scp -q -o BatchMode=yes scripts\server\api_errors.sh %SERVER%:/tmp/api_errors.sh
ssh -o BatchMode=yes %SERVER% "bash /tmp/api_errors.sh" > scripts\api_errors.log 2>&1
echo DONE>> scripts\api_errors.log
exit
