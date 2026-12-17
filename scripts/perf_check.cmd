@echo off
rem scripts/perf_check.cmd - grading timings from the server (scripts\perf_check.log). No password (SSH key).
cd /d "%~dp0.."
call scripts\server.cmd
echo RUNNING> scripts\perf_check.log
scp -q -o BatchMode=yes scripts\server\perf_stats.sh %SERVER%:/tmp/perf_stats.sh
ssh -o BatchMode=yes %SERVER% "bash /tmp/perf_stats.sh" > scripts\perf_check.log 2>&1
echo DONE>> scripts\perf_check.log
exit
