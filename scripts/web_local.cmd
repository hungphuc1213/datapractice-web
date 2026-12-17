@echo off
rem Web app on http://localhost:3100 (Next dev server, API proxied to the local Docker api). Keep this window open.
cd /d "%~dp0..\apps\web"
call npm.cmd run dev
