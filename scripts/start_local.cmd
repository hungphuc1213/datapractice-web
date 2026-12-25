@echo off
rem Start LYDATA on this computer: http://localhost:3100. Needs Docker Desktop running. Login: out\local-login.txt
cd /d "%~dp0.."
docker info >nul 2>&1
if errorlevel 1 (
  echo Docker Desktop is not running. Open Docker Desktop, wait until it is ready, then run this file again.
  pause
  exit /b 1
)
docker compose up -d postgres redis grader-postgres api worker
if errorlevel 1 (
  echo Could not start the services. Read the message above.
  pause
  exit /b 1
)
rem The account written in out\local-login.txt is applied to the local database.
".venv\Scripts\python.exe" scripts\sync_local_login.py
netstat -ano | findstr /r /c:":3100 .*LISTENING" >nul
if errorlevel 1 (
  start "LYDATA web - keep this window open" cmd /k call "%~dp0web_local.cmd"
  echo Waiting for the web app...
  ping -n 12 127.0.0.1 >nul
)
start "" http://localhost:3100/login
