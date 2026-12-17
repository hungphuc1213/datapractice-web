@echo off
rem scripts/sanity_sql_split.cmd - Sanity after the SQL split (2026-12-17): course-sql -> SQL Fundamentals, new course-sqli,
rem the 9 new SQL topics and their quizzes (build\sanity-sql-split.ndjson), then redeploy the Studio (courses.ts).
rem Uses the Sanity CLI login of this computer (npx sanity login if asked).
setlocal
cd /d "%~dp0..\apps\studio"
echo RUNNING > ..\..\scripts\sanity_sql_split.log
call :main > ..\..\scripts\sanity_sql_split_full.log 2>&1
if errorlevel 1 (echo FAILED >> ..\..\scripts\sanity_sql_split.log & exit /b 1)
echo DONE >> ..\..\scripts\sanity_sql_split.log
exit /b 0
:main
echo === 1/2 Course, topic, quiz documents + pricing strings ===
call npx.cmd sanity exec scripts/sql-split.mjs --with-user-token || exit /b 1
echo === 2/2 Deploy the Studio ===
call npx.cmd sanity deploy -y || exit /b 1
exit /b 0
