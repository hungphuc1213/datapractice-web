@echo off
rem scripts/release_ux.cmd - UX review 2026-12-15: home page = catalog, web fixes, API links, Discuss posts to the new admin.
rem Asks for the server password 3 times (upload, deploy, move posts).
cd /d "%~dp0.."
set "NOPAUSE=1"
call scripts\server.cmd
echo === 1/3 Web (Vercel) ===
call scripts\deploy_web.cmd || goto :fail
echo === 2/3 Server (API) ===
call scripts\deploy_server.cmd || goto :fail
echo === 3/3 Discuss posts of the old admin account to lizlearning1 ===
ssh %SERVER% "NEW_ADMIN=lizlearning1@gmail.com OLD_ADMIN=lehungphuc1407@gmail.com bash %REMOTE_DIR%/scripts/server/transfer_posts.sh" || goto :fail
echo.
echo RELEASE UX DONE
pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
pause
exit /b 1
