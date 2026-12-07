@echo off
rem scripts/restore_backup.cmd <file.dump> - load a backup (e.g. from Google Drive\LYDATA-backups) into the
rem server database. Everything currently in the server database is REPLACED. Used after rebuilding a server
rem (docs\server-recovery.md) or to undo a bad mistake.
setlocal
cd /d "%~dp0.."
if "%~1"=="" (
  echo Usage: scripts\restore_backup.cmd "G:\My Drive\LYDATA-backups\lydata-YYYYMMDD-HHMM.dump"
  goto :fail
)
if not exist "%~1" (
  echo File not found: %~1
  goto :fail
)
call scripts\server.cmd || goto :fail
echo This REPLACES the database on %SERVER% with %~1
set /p "OK=Type YES to continue: "
if /i not "%OK%"=="YES" goto :fail
scp "%~1" %SERVER%:/tmp/lydata-restore-upload.dump || goto :fail
ssh %SERVER% "bash %REMOTE_DIR%/scripts/server/restore_db.sh /tmp/lydata-restore-upload.dump && rm -f /tmp/lydata-restore-upload.dump" || goto :fail
echo.
echo DONE.
if not defined NOPAUSE pause
exit /b 0
:fail
echo.
echo FAILED or cancelled.
if not defined NOPAUSE pause
exit /b 1
