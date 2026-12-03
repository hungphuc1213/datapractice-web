@echo off
rem Rebuild the grading sandboxes + API + worker, migrate the DB, check the Excel answers and sync problems (Docker mode).
rem The sandbox images embed packages/grader: they MUST be rebuilt whenever the grader changes,
rem otherwise Run/Submit end in "System error" (old grader inside the sandbox).
rem Fast by default: Docker reuses its cache, and only what changed since the last successful run is re-checked
rem (scripts/dev_state.py). "update_local.cmd full" re-checks every problem and every Excel topic.
rem Only edited lessons / quizzes / problems, no code? Use update_content.cmd (no Docker build at all).
cd /d "%~dp0.."
set "FULL="
if /i "%~1"=="full" set "FULL=1"
echo === 0/6 Rebuild the grading sandboxes (SQL + Python + Excel + Git; cached when unchanged) ===
docker build -q -f sandboxes/sql/Dockerfile -t practice-sandbox-sql:latest . || goto :fail
docker build -q -f sandboxes/python/Dockerfile -t practice-sandbox-python:latest . || goto :fail
docker build -q -f sandboxes/excel/Dockerfile -t practice-sandbox-excel:latest . || goto :fail
docker build -q -f sandboxes/git/Dockerfile -t practice-sandbox-git:latest . || goto :fail
echo === 1/6 Rebuild and restart api + worker ===
docker compose up -d --build api worker || goto :fail
echo === 2/6 Database migrations ===
docker compose run --rm --build -w /repo/apps/api tools alembic upgrade head || goto :fail
echo === 3/6 What changed since the last run ===
docker compose run --rm tools python scripts/dev_state.py || goto :fail
call build\dev_state.cmd
if defined FULL (
  set "GRADER_CHANGED=1"
  set "EXCEL_CHANGED=1"
  echo full run: every problem and every Excel topic will be checked
)
echo === 4/6 Excel answers: Univer vs pandas reference ===
if "%GRADER_CHANGED%%EXCEL_CHANGED%"=="00" (
  echo skipped: no Excel problem and no grader / sandbox file changed
  goto :sync
)
rem Check EVERY topic before stopping, so one run lists all the problems to fix.
set "EXCEL_CHECK_FAILED="
for %%G in (scripts\authoring\gen_excel_*.py) do (
  docker compose run --rm tools python scripts/authoring/%%~nxG --check || set "EXCEL_CHECK_FAILED=1"
)
if defined EXCEL_CHECK_FAILED (
  echo.
  echo Some Excel answers do not match - scroll up for MISMATCH / TRAP NOT CAUGHT lines.
  goto :fail
)
:sync
echo === 5/6 Sync problems to the DB ===
set "VALIDATE="
if "%GRADER_CHANGED%"=="1" set "VALIDATE=--validate-all"
docker compose run --rm tools python scripts/sync_problems.py problems/ --db %VALIDATE% || goto :fail
echo === 6/6 Web dependencies (Univer for the Excel sheet) ===
if not "%WEB_DEPS_CHANGED%"=="1" (
  echo skipped: package.json / package-lock.json unchanged
  goto :done
)
pushd "%~dp0..\apps\web"
call npm.cmd install --no-audit --no-fund
if errorlevel 1 echo WARNING: npm install failed - open apps\web and run "npm.cmd install" yourself
popd
:done
docker compose run --rm tools python scripts/dev_state.py --save >nul 2>&1
echo.
echo ALL DONE. You can close this window.
echo ALL DONE > "%~dp0update_local.log"
pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
echo FAILED > "%~dp0update_local.log"
pause
exit /b 1
