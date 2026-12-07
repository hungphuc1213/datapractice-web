@echo off
rem scripts/save_server_config.cmd - save a copy of the server's .env.production (database password, JWT secret,
rem OAuth / SMTP / AI keys, tunnel mode) so a rebuilt server can get exactly the same settings back.
rem Saved to <Drive>\LYDATA-config\env.production-YYYYMMDD. Contains SECRETS: your own Drive only, never Git,
rem never shared; turn on 2-step verification for that Google account. Restore: docs\server-recovery.md.
setlocal
cd /d "%~dp0.."
call scripts\server.cmd || goto :fail
if not defined BACKUP_ROOT (
  for /f "usebackq delims=" %%d in (`powershell -NoProfile -Command "$c=@('G:\My Drive\Web')+@(Get-ChildItem G:\ -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -notmatch 'Shared|Other|chia s|kh' } | ForEach-Object FullName); $c | Where-Object { Test-Path $_ } | Select-Object -First 1"`) do set "BACKUP_ROOT=%%d"
)
if not defined BACKUP_ROOT (
  echo Google Drive folder not found on G:. Set BACKUP_ROOT in scripts\server.cmd.
  goto :fail
)
set "DEST=%BACKUP_ROOT%\LYDATA-config"
if not exist "%DEST%" mkdir "%DEST%"
for /f "usebackq delims=" %%t in (`powershell -NoProfile -Command "Get-Date -Format yyyyMMdd"`) do set "STAMP=%%t"
scp %SERVER%:%REMOTE_DIR%/.env.production "%DEST%\env.production-%STAMP%" || goto :fail
copy /y scripts\server.cmd "%DEST%\server.cmd" >nul
echo Saved: %DEST%\env.production-%STAMP% (and server.cmd)
if not defined NOPAUSE pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
if not defined NOPAUSE pause
exit /b 1
