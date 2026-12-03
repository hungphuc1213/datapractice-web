@echo off
rem Delete ALL submissions and solved progress (every learner). Rankings start from zero.
rem Accounts, Discuss posts, bookmarks and notes are kept.
cd /d "%~dp0.."
echo This deletes ALL submissions, test results and solved progress for EVERY learner.
echo It cannot be undone.
set /p ANSWER=Type YES to continue: 
if /i not "%ANSWER%"=="YES" (echo Cancelled. & pause & exit /b 1)
docker compose exec -T postgres psql -U practice -d practice -v ON_ERROR_STOP=1 -c "BEGIN; DELETE FROM submission_test_results; DELETE FROM user_problem_progress; DELETE FROM submissions; COMMIT;" > "%~dp0reset_progress.log" 2>&1
if errorlevel 1 (type "%~dp0reset_progress.log" & echo FAILED & pause & exit /b 1)
type "%~dp0reset_progress.log"
echo ALL DONE - submissions and progress were reset.
pause
