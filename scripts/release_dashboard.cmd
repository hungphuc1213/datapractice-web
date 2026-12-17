@echo off
rem scripts/release_dashboard.cmd - admin learner dashboard (owner request 2026-12-15): API + web, no password (SSH key).
cd /d "%~dp0.."
set "NOPAUSE=1"
echo === 1/2 Server (API) ===
call scripts\deploy_server.cmd || goto :fail
echo === 2/2 Web (Vercel) ===
call scripts\deploy_web.cmd || goto :fail
echo.
echo RELEASE DASHBOARD DONE
echo RELEASE DASHBOARD DONE> scripts\release_dashboard.log
pause
exit /b 0
:fail
echo FAILED> scripts\release_dashboard.log
echo.
echo FAILED - see the messages above.
pause
exit /b 1
