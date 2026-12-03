@echo off
rem Publish edited content only: lessons (lesson.md / lesson.vi.md), quizzes, topic.yaml and problems.
rem No Docker build, no migration, no npm: takes a minute or two. Only new / edited problems are validated.
rem Changed code (apps/, packages/grader, sandboxes/, alembic) or added a course? Run update_local.cmd instead.
cd /d "%~dp0.."
echo === 1/2 Start the services (no rebuild) ===
docker compose up -d api worker || goto :fail
echo === 2/2 Validate new / edited problems and sync everything to the DB ===
docker compose run --rm tools python scripts/sync_problems.py problems/ --db || goto :fail
echo.
echo CONTENT UPDATED. Refresh the web page (Ctrl+F5). You can close this window.
echo CONTENT UPDATED > "%~dp0update_content.log"
pause
exit /b 0
:fail
echo.
echo FAILED - see the messages above.
echo FAILED > "%~dp0update_content.log"
pause
exit /b 1
