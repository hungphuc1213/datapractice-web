@echo off
rem scripts/go_server.cmd - move the public site to "Vercel web + Linux server" in one run (docs\deploy-server.md).
rem Steps: server.cmd -> check SSH -> deploy_server -> push_secrets -> (optional) export_db -> deploy_web -> go_private.
rem The server must be prepared first: docs\server-setup.md sections 0-7 (SSH key login, Docker, ports 80/443).
cd /d "%~dp0.."
set "NOPAUSE=1"
if not exist scripts\server.cmd (
  set /p "IP=Server IP (public): "
  call :writeconf
)
call scripts\server.cmd
echo === Check SSH to %SERVER% (key login, Docker) ===
ssh -o BatchMode=yes -o ConnectTimeout=15 %SERVER% "docker version --format 'Docker {{.Server.Version}} OK' && mkdir -p %REMOTE_DIR%"
if errorlevel 1 (
  echo Cannot log in with an SSH key, or Docker is missing / not allowed for this user.
  echo Do docs\server-setup.md sections 2, 6 and 7, then run this script again.
  goto :fail
)
call scripts\deploy_server.cmd %1 || goto :fail
call scripts\push_secrets.cmd || goto :fail
echo.
set "MOVE="
set /p "MOVE=Copy the local database (accounts, progress, submissions) to the server? [Y/N]: "
if /i "%MOVE%"=="Y" (
  call scripts\export_db.cmd || goto :fail
)
call scripts\deploy_web.cmd || goto :fail
rem The local tunnel is no longer needed.
docker compose --profile public stop tunnel >nul 2>&1
echo.
echo ALL DONE. https://community-lydata.vercel.app now uses the server; this computer can be turned off.
pause
exit /b 0

:writeconf
rem API_DOMAIN on the server is api.<ip-with-dashes>.sslip.io (scripts/server/deploy.sh).
> scripts\server.cmd (
  echo @echo off
  echo rem scripts/server.cmd - written by go_server.cmd
  echo set "SERVER=deploy@%IP%"
  echo set "REMOTE_DIR=/opt/lydata"
  echo set "API_URL=https://api.%IP:.=-%.sslip.io"
)
exit /b 0

:fail
echo.
echo FAILED - see the messages above. Send the log so it can be fixed.
pause
exit /b 1
