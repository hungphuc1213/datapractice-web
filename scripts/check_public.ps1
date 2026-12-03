# scripts/check_public.ps1
# After go_public: call /api/auth/providers through the public Vercel site and print the result.
$base = $null
try { $base = (Get-Content .env | Where-Object { $_ -match '^PUBLIC_BASE_URL=' } | Select-Object -Last 1).Split('=', 2)[1].Trim() } catch {}
if (-not $base) { Write-Host 'PUBLIC_BASE_URL is not set in .env'; exit 0 }
for ($i = 0; $i -lt 6; $i++) {
    try {
        $r = Invoke-WebRequest -UseBasicParsing "$base/api/auth/providers" -TimeoutSec 20
        Write-Host "OK $base/api/auth/providers -> $($r.Content)"; exit 0
    } catch { Start-Sleep -Seconds 5 }
}
Write-Host "WARNING: $base cannot reach the API yet. Is Docker running? Run scripts\go_public.cmd again."
