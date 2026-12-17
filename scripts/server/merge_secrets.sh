#!/usr/bin/env bash
# scripts/server/merge_secrets.sh — copy KEY=value lines from an uploaded file into .env.production, then delete it.
# Only the keys below are accepted (OAuth, SMTP, AI, payments, order emails); POSTGRES_PASSWORD / JWT_SECRET / API_DOMAIN are never touched.
set -euo pipefail
cd "$(dirname "$0")/../.."
# shellcheck source=scripts/server/env_quote.sh
source scripts/server/env_quote.sh
SRC="${1:?usage: merge_secrets.sh <file>}"
ENV_FILE=.env.production
[[ -f "$ENV_FILE" ]] || { echo "No $ENV_FILE yet: run scripts/server/deploy.sh first."; rm -f "$SRC"; exit 1; }
ALLOWED='^(GOOGLE_CLIENT_ID|GOOGLE_CLIENT_SECRET|GITHUB_CLIENT_ID|GITHUB_CLIENT_SECRET|SMTP_HOST|SMTP_PORT|SMTP_USERNAME|SMTP_PASSWORD|SMTP_SECURITY|SMTP_FROM|ANTHROPIC_API_KEY|INSIGHT_MODEL|GEMINI_API_KEY|TUTOR_PROVIDER|TUTOR_MODEL|PAYMENT_BANKS|GOOGLE_SHEET_WEBHOOK_URL|GOOGLE_SHEET_SECRET|ADMIN_NOTIFY_EMAILS|CONTENT_SOURCE|SANITY_READ_TOKEN|SANITY_WEBHOOK_SECRET)$'
n=0
while IFS= read -r line || [[ -n "$line" ]]; do
  line="${line%$'\r'}"
  [[ "$line" =~ ^([A-Z_]+)=(.*)$ ]] || continue
  key="${BASH_REMATCH[1]}"; val="${BASH_REMATCH[2]}"
  [[ "$key" =~ $ALLOWED ]] || continue
  [[ -n "$val" ]] || continue
  tmp="$(mktemp)"
  grep -v "^${key}=" "$ENV_FILE" > "$tmp" || true
  printf '%s=%s\n' "$key" "$(env_quote_value "$val")" >> "$tmp"
  cat "$tmp" > "$ENV_FILE"; rm -f "$tmp"
  n=$((n + 1)); echo "  set $key"
done < "$SRC"
rm -f "$SRC"
chmod 600 "$ENV_FILE"
echo "$n value(s) copied. Restarting api ..."
docker compose -f docker-compose.prod.yml --env-file "$ENV_FILE" up -d api
