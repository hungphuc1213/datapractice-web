@echo off
rem Put the site online: web on Vercel (https://<project>.vercel.app), API + grading still on THIS computer.
rem 1) opens a free Cloudflare quick tunnel to the API (new https://...trycloudflare.com address each start)
rem 2) deploys apps/web to Vercel with API_PROXY_TARGET = that address (rewrites are baked in at build time)
rem Run scripts\update_local.cmd first so api + worker are up. Full guide: docs\deploy-public.md
cd /d "%~dp0.."
echo === 1/3 Start the tunnel to the API ===
rem Always a fresh tunnel container, so its log holds exactly one address (the current one).
docker compose --profile public up -d --force-recreate tunnel || goto :fail
set "TUNNEL_URL="
for /f "usebackq delims=" %%u in (`powershell -NoProfile -ExecutionPolicy Bypass -File scripts\tunnel_url.ps1`) do set "TUNNEL_URL=%%u"
if not defined TUNNEL_URL (
  echo Could not read the tunnel address. Run: docker compose logs tunnel
  goto :fail
)
echo API is public at %TUNNEL_URL%
echo === 2/3 Check the API answers through the tunnel ===
powershell -NoProfile -Command "try { (Invoke-WebRequest -UseBasicParsing '%TUNNEL_URL%/api/auth/providers' -TimeoutSec 30).Content } catch { Write-Host 'WARNING: API not reachable yet:' $_.Exception.Message }"
echo === 3/3 Deploy the web to Vercel (first time: sign in and link the project in the browser) ===
pushd apps\web
if not exist .vercel\project.json (
  echo First time: sign in to Vercel, then create the project. Pick a short name, e.g. lydata -^> https://lydata.vercel.app
  call npx.cmd --yes vercel@latest link
  if errorlevel 1 (
    popd
    goto :fail
  )
)
popd
rem Deploy from a copy OUTSIDE the git repo: inside it the Vercel CLI attaches the last commit's author, and a
rem commit author who is not a member of the Vercel team blocks the deployment (TEAM_ACCESS_REQUIRED).
set "DEPLOY_DIR=%TEMP%\lydata-web-deploy"
robocopy apps\web "%DEPLOY_DIR%" /MIR /XD node_modules .next /XF .env.local *.tsbuildinfo /NFL /NDL /NJH /NJS /NP >nul
if errorlevel 8 goto :fail
pushd "%DEPLOY_DIR%"
rem The address is passed only at build time; remove any old project variable that could override it.
call npx.cmd --yes vercel@latest env rm API_PROXY_TARGET production --yes >nul 2>&1
call npx.cmd --yes vercel@latest deploy --prod --yes --build-env API_PROXY_TARGET=%TUNNEL_URL%
if errorlevel 1 (
  popd
  goto :fail
)
popd
echo === Check the public site reaches the API ===
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\check_public.ps1
echo.
echo DONE. Open your https://^<project^>.vercel.app address.
echo The tunnel address changes when the "tunnel" container restarts: run this script again after a reboot.
pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
pause
exit /b 1
