@echo off
rem scripts/release_content.cmd - push the 2026-12-14 release review to production:
rem   1) lessons, quizzes and UI texts (build\sanity-release.ndjson) to Sanity
rem   2) code + problems to the server, rebuilding every problem version (deploy_server.cmd force)
rem Step 1 must run first: the server deploy ends by pulling the Sanity texts into the database.
cd /d "%~dp0.."
if not exist build\sanity-release.ndjson (
  echo Missing build\sanity-release.ndjson
  goto :fail
)
echo === 1/2 Import lessons, quizzes and UI texts into Sanity (production) ===
pushd apps\studio
call npx sanity dataset import ..\..\build\sanity-release.ndjson production --replace
if errorlevel 1 (
  popd
  echo Sanity import failed. If it asks you to log in: run "npx sanity login" in apps\studio, then run this file again.
  goto :fail
)
popd
echo === 2/2 Deploy to the server and rebuild every problem (10-30 minutes) ===
set NOPAUSE=1
call scripts\deploy_server.cmd force
if errorlevel 1 goto :fail
echo.
echo RELEASE CONTENT DONE. Refresh the web page (Ctrl+F5).
echo RELEASE CONTENT DONE > "%~dp0release_content.log"
pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
echo FAILED > "%~dp0release_content.log"
pause
exit /b 1
