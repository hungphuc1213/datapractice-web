@echo off
rem scripts/push_secrets.cmd - copy the Google/GitHub sign-in, SMTP and AI keys from the local .env to the server's
rem .env.production (scripts/server/merge_secrets.sh), plus ADMIN_NOTIFY_EMAILS (Premium order emails). Database password, JWT secret and API domain are not touched.
cd /d "%~dp0.."
if not exist scripts\server.cmd (
  echo Missing scripts\server.cmd: copy scripts\server.cmd.example to scripts\server.cmd and fill in SERVER.
  goto :fail
)
call scripts\server.cmd
if not exist build mkdir build
findstr /r /b "GOOGLE_CLIENT_ GITHUB_CLIENT_ SMTP_ ANTHROPIC_API_KEY= INSIGHT_MODEL= GEMINI_API_KEY= TUTOR_PROVIDER= TUTOR_MODEL= PAYMENT_BANKS= GOOGLE_SHEET_ ADMIN_NOTIFY_EMAILS= CONTENT_SOURCE= SANITY_READ_TOKEN= SANITY_WEBHOOK_SECRET=" .env > build\secrets.env
scp build\secrets.env %SERVER%:/tmp/lydata-secrets.env
set "ERR=%errorlevel%"
del build\secrets.env >nul 2>&1
if not "%ERR%"=="0" goto :fail
ssh %SERVER% "bash %REMOTE_DIR%/scripts/server/merge_secrets.sh /tmp/lydata-secrets.env" || goto :fail
echo.
echo DONE.
if not defined NOPAUSE pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
if not defined NOPAUSE pause
exit /b 1
