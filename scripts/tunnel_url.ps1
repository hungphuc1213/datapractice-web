# scripts/tunnel_url.ps1
# Print the https://<random>.trycloudflare.com address of the running "tunnel" container (empty when not ready yet).
# Waits up to 60 s. Used by scripts/go_public.cmd.
for ($i = 0; $i -lt 30; $i++) {
    $logs = docker compose logs tunnel 2>&1 | Out-String
    $found = [regex]::Matches($logs, 'https://[a-z0-9-]+\.trycloudflare\.com')
    if ($found.Count -gt 0) { Write-Output $found[$found.Count - 1].Value; exit 0 }
    Start-Sleep -Seconds 2
}
exit 1
