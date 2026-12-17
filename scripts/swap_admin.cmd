@echo off
rem scripts/swap_admin.cmd - make lizlearning1@gmail.com the admin; lehungphuc1407@gmail.com becomes a free student.
rem Asks for the server password twice (upload, then run).
cd /d "%~dp0.."
call scripts\server.cmd
echo === 1/2 Upload (type the server password) ===
scp scripts\server\swap_admin.sh %SERVER%:/tmp/swap_admin.sh || goto :fail
echo === 2/2 Swap admin (type the server password again) ===
ssh %SERVER% "sed -i 's/\r$//' /tmp/swap_admin.sh && NEW_ADMIN=lizlearning1@gmail.com OLD_ADMIN=lehungphuc1407@gmail.com bash /tmp/swap_admin.sh; rc=$?; rm -f /tmp/swap_admin.sh; exit $rc" || goto :fail
echo.
pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
pause
exit /b 1
