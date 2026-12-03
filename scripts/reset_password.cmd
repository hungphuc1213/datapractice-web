@echo off
rem Set a new password for one account (admin tool, no email needed).
rem The account is signed out on every device. Needs the Docker stack running (update_local.cmd).
cd /d "%~dp0.."
echo === Reset the password of an account ===
set "EMAIL="
set /p EMAIL=Email of the account: 
if "%EMAIL%"=="" (echo Cancelled. & pause & exit /b 1)
echo.
echo Starting the database (if it is stopped)...
docker compose up -d --wait postgres api
if errorlevel 1 (echo FAILED - is Docker Desktop running? & pause & exit /b 1)
echo.
echo Type the new password twice (at least 8 characters). Nothing is shown while you type.
docker compose exec api python -m app.cli set-password --email "%EMAIL%"
if errorlevel 1 (
  echo.
  echo FAILED - check the email, that both passwords match, and that Docker is running.
  pause
  exit /b 1
)
echo.
echo ALL DONE - sign in at http://localhost:3100/login with the new password.
pause
