@echo off
rem Take the API offline again (stops the Cloudflare tunnel). The Vercel site stays up but cannot reach the API.
cd /d "%~dp0.."
docker compose --profile public stop tunnel
pause
