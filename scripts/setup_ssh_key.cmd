@echo off
rem scripts/setup_ssh_key.cmd - sign in to the server with an SSH key, so deploy scripts stop asking for the password.
rem Run once (asks for the server password one last time). Safe to run again: the key is added only if missing.
setlocal
cd /d "%~dp0.."
call scripts\server.cmd
set "KEY=%USERPROFILE%\.ssh\id_ed25519"
if not exist "%USERPROFILE%\.ssh" mkdir "%USERPROFILE%\.ssh"
if not exist "%KEY%" (
  echo === Create an SSH key on this computer ===
  ssh-keygen -t ed25519 -N "" -C "lydata-deploy" -f "%KEY%" || goto :fail
)
echo === Test key login ===
ssh -o BatchMode=yes -o ConnectTimeout=10 %SERVER% "echo KEY LOGIN OK" && goto :ok
echo === Install the key on %SERVER% (type the server password one last time) ===
type "%KEY%.pub" | ssh %SERVER% "umask 077; mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys && chmod 700 ~/.ssh && chmod 600 ~/.ssh/authorized_keys" || goto :fail
ssh -o BatchMode=yes -o ConnectTimeout=10 %SERVER% "echo KEY LOGIN OK" || goto :fail
:ok
echo.
echo SSH KEY READY - deploy scripts no longer ask for the server password.
if not defined NOPAUSE pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
if not defined NOPAUSE pause
exit /b 1
