@echo off
rem scripts/export_db.cmd - copy the LOCAL database (accounts, progress, submissions, discussions) to the server.
rem Overwrites everything in the server database. Run once when moving to the server, after deploy_server.cmd.
rem Needs Docker running locally (update_local.cmd) and SERVER in scripts\server.cmd.
cd /d "%~dp0.."
if not exist scripts\server.cmd (
  echo Missing scripts\server.cmd: copy scripts\server.cmd.example to scripts\server.cmd and fill in SERVER.
  goto :fail
)
call scripts\server.cmd
echo This REPLACES the database on %SERVER% with the local one.
set /p "OK=Type YES to continue: "
if /i not "%OK%"=="YES" goto :fail
echo === 1/3 Dump the local database ===
if not exist build mkdir build
docker compose exec -T postgres pg_dump -U practice -d practice -Fc -f /tmp/lydata.dump || goto :fail
docker compose cp postgres:/tmp/lydata.dump build\lydata.dump || goto :fail
echo === 2/3 Upload ===
scp build\lydata.dump %SERVER%:/tmp/lydata.dump || goto :fail
echo === 3/3 Restore on the server ===
ssh %SERVER% "bash %REMOTE_DIR%/scripts/server/restore_db.sh /tmp/lydata.dump && rm -f /tmp/lydata.dump" || goto :fail
del build\lydata.dump >nul 2>&1
echo.
echo DONE.
if not defined NOPAUSE pause
exit /b 0
:fail
echo.
echo FAILED or cancelled.
if not defined NOPAUSE pause
exit /b 1
