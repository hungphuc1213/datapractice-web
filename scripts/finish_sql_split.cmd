@echo off
rem scripts/finish_sql_split.cmd - after release_sql_split.cmd: fix the two seeded Discuss posts on the server
rem (scripts\server\sql_split_posts.sql) and redeploy the web (pricing texts, catalog filters, Power BI hidden).
setlocal
cd /d "%~dp0.."
set "NOPAUSE=1"
echo RUNNING > scripts\finish_sql_split.log
call :main > scripts\finish_sql_split_full.log 2>&1
if errorlevel 1 (echo FAILED >> scripts\finish_sql_split.log & exit /b 1)
echo DONE >> scripts\finish_sql_split.log
exit /b 0
:main
call scripts\server.cmd
echo === 1/2 Discuss posts ===
scp scripts\server\sql_split_posts.sql %SERVER%:/tmp/sql_split_posts.sql || exit /b 1
ssh %SERVER% "cd %REMOTE_DIR% && docker compose -f docker-compose.prod.yml --env-file .env.production exec -T postgres psql -U practice -d practice -v ON_ERROR_STOP=1 < /tmp/sql_split_posts.sql && rm -f /tmp/sql_split_posts.sql" || exit /b 1
echo === 2/2 Deploy the web ===
call scripts\deploy_web.cmd || exit /b 1
exit /b 0
