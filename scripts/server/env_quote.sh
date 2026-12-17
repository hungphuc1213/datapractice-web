#!/usr/bin/env bash
# scripts/server/env_quote.sh — helpers sourced by deploy.sh and merge_secrets.sh.
# .env.production is read by bash (`source`) AND by docker compose (--env-file). A value such as
#   SMTP_FROM=LYDATA <no-reply@example.com>
# breaks `source` (< and > are redirections). Values with spaces or shell characters are therefore written
# in single quotes, which both bash and docker compose read literally.

# env_quote_value VALUE -> prints VALUE, single-quoted when it needs it (already-quoted values are kept).
env_quote_value() {
  local v="$1"
  if [[ -z "$v" || "$v" == \'*\' || "$v" == \"*\" ]]; then printf '%s' "$v"; return; fi
  if [[ "$v" =~ [[:space:]\<\>\|\&\;\(\)\$\`\\\"\*\?\#\~\!\{\}] ]]; then
    if [[ "$v" == *\'* ]]; then
      echo "WARNING: value contains a single quote, left unquoted: fix it by hand in .env.production" >&2
      printf '%s' "$v"
    else
      printf "'%s'" "$v"
    fi
  else
    printf '%s' "$v"
  fi
}

# env_quote_file FILE -> rewrites unquoted KEY=value lines in place (comments and blank lines untouched).
env_quote_file() {
  local file="$1" tmp line key val changed=0
  tmp="$(mktemp)"
  while IFS= read -r line || [[ -n "$line" ]]; do
    line="${line%$'\r'}"
    if [[ "$line" =~ ^([A-Za-z_][A-Za-z0-9_]*)=(.*)$ ]]; then
      key="${BASH_REMATCH[1]}"; val="${BASH_REMATCH[2]}"
      local q; q="$(env_quote_value "$val")"
      if [[ "$q" != "$val" ]]; then changed=$((changed + 1)); echo "  quoted $key" >&2; fi
      printf '%s=%s\n' "$key" "$q" >> "$tmp"
    else
      printf '%s\n' "$line" >> "$tmp"
    fi
  done < "$file"
  if (( changed > 0 )); then cat "$tmp" > "$file"; fi
  rm -f "$tmp"
  chmod 600 "$file"
}
