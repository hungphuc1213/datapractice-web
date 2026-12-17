@echo off
rem scripts/deploy_server.cmd - upload the code to the Linux server and run scripts/server/deploy.sh there.
rem Use after changing the API, worker, grader, sandboxes or problems/lessons. UI changes: scripts\deploy_web.cmd.
rem   scripts\deploy_server.cmd        normal deploy
rem   scripts\deploy_server.cmd full   also re-validate every problem with the grader
rem   scripts\deploy_server.cmd force  rebuild every problem version (after a grader fix)
rem Guide: docs\deploy-server.md
cd /d "%~dp0.."
if not exist scripts\server.cmd (
  echo Missing scripts\server.cmd: copy scripts\server.cmd.example to scripts\server.cmd and fill in SERVER.
  goto :fail
)
call scripts\server.cmd
echo === 1/3 Pack the code (no apps\web, node_modules, build, .env) ===
if not exist build mkdir build
tar -czf build/lydata-deploy.tgz --exclude=node_modules --exclude=.next --exclude=.venv --exclude=__pycache__ --exclude=.pytest_cache --exclude=*.tsbuildinfo --exclude=.vercel --exclude=.env --exclude=.env.* apps/api apps/worker packages problems sandboxes scripts deploy docker-compose.prod.yml pyproject.toml .dockerignore || goto :fail
echo === 2/3 Upload to %SERVER% ===
scp build\lydata-deploy.tgz %SERVER%:/tmp/lydata-deploy.tgz || goto :fail
echo === 3/3 Unpack and deploy on the server (first run: 10-20 minutes) ===
rem Code folders are replaced as a whole so deleted files disappear; build/ (datasets) and .env.production stay.
ssh %SERVER% "set -e; mkdir -p %REMOTE_DIR% && cd %REMOTE_DIR% && rm -rf apps packages problems sandboxes scripts deploy && tar --warning=no-unknown-keyword -xzf /tmp/lydata-deploy.tgz && rm -f /tmp/lydata-deploy.tgz && find scripts -name '*.sh' -exec sed -i 's/\r$//' {} + && LYDATA_MODE=%DEPLOY_MODE% bash scripts/server/deploy.sh %~1" || goto :fail
del build\lydata-deploy.tgz >nul 2>&1
echo.
if /i "%DEPLOY_MODE%"=="tunnel" (
  echo DONE. Next: scripts\deploy_web.cmd ^(it reads the tunnel address from the server^).
) else (
  echo DONE. First time: put the API_URL printed above into scripts\server.cmd, then run scripts\deploy_web.cmd.
)
if not defined NOPAUSE pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
if not defined NOPAUSE pause
exit /b 1
