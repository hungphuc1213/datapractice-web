@echo off
rem scripts/release_about.cmd - owner request 2026-12-15: SSH key login, then the web (founder photo, rankings).
cd /d "%~dp0.."
set "NOPAUSE=1"
call scripts\setup_ssh_key.cmd || goto :fail
call scripts\deploy_web.cmd || goto :fail
echo.
echo RELEASE ABOUT DONE
pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
pause
exit /b 1
