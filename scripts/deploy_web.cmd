@echo off
rem scripts/deploy_web.cmd - deploy apps/web to Vercel, with /api proxied to the API on the Linux server.
rem Replaces go_public.cmd once the server runs (no tunnel, the API address never changes).
rem Needs API_URL in scripts\server.cmd. Guide: docs\deploy-server.md
cd /d "%~dp0.."
if not exist scripts\server.cmd (
  echo Missing scripts\server.cmd: copy scripts\server.cmd.example to scripts\server.cmd and fill in API_URL.
  goto :fail
)
call scripts\server.cmd
rem Home server (DEPLOY_MODE=tunnel): the tunnel address changes after each reboot, so read the current one.
if /i "%DEPLOY_MODE%"=="tunnel" (
  set "API_URL="
  for /f "usebackq delims=" %%u in (`ssh %SERVER% "bash %REMOTE_DIR%/scripts/server/tunnel_url.sh"`) do set "API_URL=%%u"
)
if not defined API_URL goto :noapi
echo === 1/3 Check the server API answers: %API_URL% ===
powershell -NoProfile -Command "try { (Invoke-WebRequest -UseBasicParsing '%API_URL%/api/auth/providers' -TimeoutSec 30).Content } catch { Write-Host 'API not reachable:' $_.Exception.Message; exit 1 }" || goto :fail
echo === 2/3 Deploy the web to Vercel ===
pushd apps\web
if not exist .vercel\project.json (
  call npx.cmd --yes vercel@latest link
  if errorlevel 1 (
    popd
    goto :fail
  )
)
popd
rem Deploy from a copy OUTSIDE the git repo (avoids TEAM_ACCESS_REQUIRED from the last commit's author).
set "DEPLOY_DIR=%TEMP%\lydata-web-deploy"
robocopy apps\web "%DEPLOY_DIR%" /MIR /XD node_modules .next /XF .env.local *.tsbuildinfo /NFL /NDL /NJH /NJS /NP >nul
if errorlevel 8 goto :fail
pushd "%DEPLOY_DIR%"
call npx.cmd --yes vercel@latest env rm API_PROXY_TARGET production --yes >nul 2>&1
call npx.cmd --yes vercel@latest deploy --prod --yes --build-env API_PROXY_TARGET=%API_URL%
if errorlevel 1 (
  popd
  goto :fail
)
popd
echo === 3/3 Check the public site reaches the API ===
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\check_public.ps1
echo.
echo DONE. The local tunnel is no longer needed: scripts\go_private.cmd stops it.
if not defined NOPAUSE pause
exit /b 0
:noapi
echo API_URL is empty in scripts\server.cmd (it is printed at the end of deploy_server.cmd).
:fail
echo.
echo FAILED - see the messages above.
if not defined NOPAUSE pause
exit /b 1
