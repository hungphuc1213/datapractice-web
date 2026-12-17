@echo off
rem scripts/set_site_url.cmd - change the public web address (PUBLIC_BASE_URL) after adding a domain on Vercel.
rem   scripts\set_site_url.cmd                                  uses https://community.datawithly.com
rem   scripts\set_site_url.cmd https://other.example.com        any other address
rem Updates /opt/lydata/.env.production on the server (sign-in callbacks, reset-password and certificate links),
rem restarts the api, and updates PUBLIC_BASE_URL in the local .env (used by check_public.ps1).
rem Google / GitHub OAuth redirect URLs still have to be updated in their consoles (docs\custom-domain.md).
setlocal
cd /d "%~dp0.."
if not exist scripts\server.cmd (
  echo Missing scripts\server.cmd: copy scripts\server.cmd.example to scripts\server.cmd and fill in SERVER.
  goto :fail
)
call scripts\server.cmd
set "URL=%~1"
if "%URL%"=="" set "URL=https://community.datawithly.com"
if "%URL:~-1%"=="/" set "URL=%URL:~0,-1%"
echo === 1/3 Server: PUBLIC_BASE_URL=%URL% ===
ssh %SERVER% "set -e; cd %REMOTE_DIR%; if grep -q '^PUBLIC_BASE_URL=' .env.production; then sed -i 's|^PUBLIC_BASE_URL=.*|PUBLIC_BASE_URL=%URL%|' .env.production; else echo 'PUBLIC_BASE_URL=%URL%' >> .env.production; fi; grep '^PUBLIC_BASE_URL=' .env.production; docker compose -f docker-compose.prod.yml --env-file .env.production up -d api" || goto :fail
echo === 2/3 Local .env (for the site check) ===
powershell -NoProfile -ExecutionPolicy Bypass -Command "$f='.env'; if (Test-Path $f) { $l = Get-Content $f; if ($l -match '^PUBLIC_BASE_URL=') { $l = $l -replace '^PUBLIC_BASE_URL=.*', 'PUBLIC_BASE_URL=%URL%' } else { $l += 'PUBLIC_BASE_URL=%URL%' }; [IO.File]::WriteAllLines((Resolve-Path $f).Path, [string[]]$l); Write-Host 'updated .env' } else { Write-Host 'no local .env, skipped' }"
echo === 3/3 Check %URL%/api/auth/providers ===
timeout /t 10 /nobreak >nul
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\check_public.ps1
echo.
echo DONE. Now update the Google and GitHub sign-in callback URLs (docs\custom-domain.md, step 4).
if not defined NOPAUSE pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
if not defined NOPAUSE pause
exit /b 1
