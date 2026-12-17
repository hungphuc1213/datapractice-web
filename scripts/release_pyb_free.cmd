@echo off
rem scripts/release_pyb_free.cmd - release 2026-12-17 (b): Python Fundamentals free in full, certificate pop-up only
rem after the last topic of a course, one catalog filter per course. Same steps as deploy_server.cmd + deploy_web.cmd, plus:
rem   - an off-site DB backup first (pull_backup.cmd); the release stops if it fails,
rem   - learner-data counts before and after (progress, submissions, enrollments, certificates),
rem   - Power BI Fundamentals left out (problems\pbi-* not uploaded; the web hides the course in production).
rem Output: scripts\release_pyb_free_full.log, status line in scripts\release_pyb_free.log.
setlocal
cd /d "%~dp0.."
set "NOPAUSE=1"
echo RUNNING > scripts\release_pyb_free.log
call :main > scripts\release_pyb_free_full.log 2>&1
if errorlevel 1 (
  echo FAILED >> scripts\release_pyb_free.log
  exit /b 1
)
echo DONE >> scripts\release_pyb_free.log
exit /b 0

:main
call scripts\server.cmd
set "DC=docker compose -f docker-compose.prod.yml --env-file .env.production"
set "COUNTS=SELECT (SELECT count(*) FROM user_problem_progress) AS progress_rows, (SELECT count(*) FROM submissions) AS submissions, (SELECT count(*) FROM lesson_progress) AS lessons_learned, (SELECT count(*) FROM course_enrollments) AS enrollments, (SELECT count(*) FROM certificates) AS certificates;"

echo === 1/7 Off-site backup (pull_backup.cmd) ===
call scripts\pull_backup.cmd || exit /b 1

echo === 2/7 Learner data BEFORE ===
ssh %SERVER% "cd %REMOTE_DIR% && %DC% exec -T postgres psql -U practice -d practice -c \"%COUNTS%\"" || exit /b 1

echo === 3/7 Pack the code without Power BI ===
if not exist build mkdir build
tar -czf build/lydata-deploy.tgz --exclude=node_modules --exclude=.next --exclude=.venv --exclude=__pycache__ --exclude=.pytest_cache --exclude=*.tsbuildinfo --exclude=.vercel --exclude=.env --exclude=.env.* --exclude=problems/pbi-* apps/api apps/worker packages problems sandboxes scripts deploy docker-compose.prod.yml pyproject.toml .dockerignore || exit /b 1
tar -tzf build/lydata-deploy.tgz | findstr /c:"problems/pbi-" >nul && (echo Power BI files found in the package & exit /b 1)
echo package OK, no problems/pbi-*

echo === 4/7 Upload and deploy the server ===
scp build\lydata-deploy.tgz %SERVER%:/tmp/lydata-deploy.tgz || exit /b 1
ssh %SERVER% "set -e; mkdir -p %REMOTE_DIR% && cd %REMOTE_DIR% && rm -rf apps packages problems sandboxes scripts deploy && tar --warning=no-unknown-keyword -xzf /tmp/lydata-deploy.tgz && rm -f /tmp/lydata-deploy.tgz && find scripts -name '*.sh' -exec sed -i 's/\r$//' {} + && LYDATA_MODE=%DEPLOY_MODE% bash scripts/server/deploy.sh" || exit /b 1
del build\lydata-deploy.tgz >nul 2>&1

echo === 5/7 Learner data AFTER + Python Fundamentals free topics ===
ssh %SERVER% "cd %REMOTE_DIR% && %DC% exec -T postgres psql -U practice -d practice -c \"%COUNTS%\" && %DC% exec -T api python -c \"from app.core.config import get_settings; print('pyb free:', sorted(t for t in get_settings().free_topics if t.startswith('pyb-')))\"" || exit /b 1

echo === 6/7 Sanity pricing strings (Python Fundamentals free) ===
pushd apps\studio
call npx.cmd sanity exec scripts/pyb-free.mjs --with-user-token
set "SANITY_ERR=%errorlevel%"
popd
if not "%SANITY_ERR%"=="0" exit /b 1

echo === 7/7 Deploy the web (Vercel) ===
call scripts\deploy_web.cmd || exit /b 1
exit /b 0
