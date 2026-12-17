@echo off
rem Power BI Fundamentals on localhost (2026-12-16): rebuild + migrate + sync like update_local.cmd, output kept in pbi_local.log.
rem Needs Docker Desktop running. Close this window when it says DONE.
cd /d "%~dp0.."
echo RUNNING > "%~dp0pbi_local.log"
echo Building and syncing (5-15 minutes). Progress is written to scripts\pbi_local.log ...
call "%~dp0update_local.cmd" > "%~dp0pbi_local_full.log" 2>&1 < nul
type "%~dp0update_local.log" > "%~dp0pbi_local.log"
echo DONE
echo DONE >> "%~dp0pbi_local.log"
