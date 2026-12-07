@echo off
rem scripts/pull_backup.cmd - copy a fresh database backup from the server into Google Drive (off-site copy).
rem Runs pg_dump on the server, streams it over ssh into <Drive>\LYDATA-backups\lydata-YYYYMMDD-HHMM.dump,
rem checks the file is not empty and keeps the 30 newest copies. Scheduled nightly (docs\server-recovery.md).
rem Drive folder: BACKUP_ROOT in scripts\server.cmd, else "G:\My Drive" (or the first folder found on G:).
rem The dump holds learners' personal data: keep it in your own Drive only, never in Git or a shared folder.
setlocal
cd /d "%~dp0.."
if not exist scripts\server.cmd (
  echo Missing scripts\server.cmd.
  goto :fail
)
call scripts\server.cmd
if not defined BACKUP_ROOT (
  for /f "usebackq delims=" %%d in (`powershell -NoProfile -Command "$c=@('G:\My Drive\Web')+@(Get-ChildItem G:\ -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -notmatch 'Shared|Other|chia s|kh' } | ForEach-Object FullName); $c | Where-Object { Test-Path $_ } | Select-Object -First 1"`) do set "BACKUP_ROOT=%%d"
)
if not defined BACKUP_ROOT (
  echo Google Drive folder not found on G:. Set BACKUP_ROOT in scripts\server.cmd.
  goto :fail
)
set "DEST=%BACKUP_ROOT%\LYDATA-backups"
if not exist "%DEST%" mkdir "%DEST%"
for /f "usebackq delims=" %%t in (`powershell -NoProfile -Command "Get-Date -Format yyyyMMdd-HHmm"`) do set "STAMP=%%t"
set "OUT=%DEST%\lydata-%STAMP%.dump"
echo === Backup %SERVER% -^> %OUT% ===
rem cmd redirection keeps the binary dump intact (PowerShell's ">" would not).
ssh %SERVER% "cd %REMOTE_DIR% && docker compose -f docker-compose.prod.yml --env-file .env.production exec -T postgres pg_dump -U practice -d practice -Fc" > "%OUT%"
if errorlevel 1 goto :bad
powershell -NoProfile -Command "if ((Get-Item -LiteralPath $env:OUT).Length -lt 1024) { exit 1 }"
if errorlevel 1 goto :bad
rem Keep the 30 newest backups.
powershell -NoProfile -Command "Get-ChildItem -LiteralPath $env:DEST -Filter 'lydata-*.dump' | Sort-Object Name -Descending | Select-Object -Skip 30 | Remove-Item -Force"
for %%f in ("%OUT%") do echo OK: %%~zf bytes
echo %DATE% %TIME% OK %OUT% >> "%DEST%\backup-log.txt"
if not defined NOPAUSE pause
exit /b 0
:bad
del "%OUT%" >nul 2>&1
echo %DATE% %TIME% FAILED >> "%DEST%\backup-log.txt"
:fail
echo.
echo BACKUP FAILED - is the server on and reachable (ssh %SERVER%)?
if not defined NOPAUSE pause
exit /b 1
