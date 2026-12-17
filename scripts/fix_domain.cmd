@echo off
rem scripts/fix_domain.cmd - use https://community.datawithly.com everywhere (owner request 2026-12-15):
rem server PUBLIC_BASE_URL (sign-in callbacks, email links) + web deploy (old vercel.app address redirects here).
rem Asks for the server password once.
cd /d "%~dp0.."
set "NOPAUSE=1"
call scripts\set_site_url.cmd https://community.datawithly.com || goto :fail
call scripts\deploy_web.cmd || goto :fail
echo.
echo FIX DOMAIN DONE
pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
pause
exit /b 1
