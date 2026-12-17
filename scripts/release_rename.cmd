@echo off
rem scripts/release_rename.cmd - rename Python Beginner -> Python Fundamentals, Python Intermediate -> Intermediate Python
rem   1) course names + UI texts (build\sanity-rename.ndjson) to Sanity
rem   2) web (Vercel)   3) API on the server (certificate names)
cd /d "%~dp0.."
set NOPAUSE=1
echo === 1/3 Course names and UI texts to Sanity ===
pushd apps\studio
call npx sanity dataset import ..\..\build\sanity-rename.ndjson production --replace
if errorlevel 1 (
  popd
  goto :fail
)
popd
echo === 2/3 Deploy the web ===
call scripts\deploy_web.cmd
if errorlevel 1 goto :fail
echo === 3/3 Deploy the API to the server ===
call scripts\deploy_server.cmd
if errorlevel 1 goto :fail
echo.
echo RENAME DONE. Refresh the web page (Ctrl+F5).
echo RENAME DONE > "%~dp0release_rename.log"
pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
echo FAILED > "%~dp0release_rename.log"
pause
exit /b 1
