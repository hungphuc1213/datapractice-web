#!/usr/bin/env bash
# scripts/server/swap_admin.sh - make NEW_ADMIN the admin and turn OLD_ADMIN into a plain free student.
# The old account loses the name "Admin" and is asked for its name at the next visit.
# Run by scripts\swap_admin.cmd (ssh ... "bash -s" < this file). Also points ADMIN_NOTIFY_EMAILS at NEW_ADMIN.
set -euo pipefail
NEW_ADMIN="${NEW_ADMIN:?}"; OLD_ADMIN="${OLD_ADMIN:?}"
cd /opt/lydata
COMPOSE=(docker compose -f docker-compose.prod.yml --env-file .env.production)
psql() { "${COMPOSE[@]}" exec -T postgres psql -U practice -d practice -v ON_ERROR_STOP=1 -qAt "$@"; }

found=$(psql -c "SELECT count(*) FROM users WHERE lower(email) = lower('$NEW_ADMIN')")
if [[ "$found" != "1" ]]; then
  echo "NO ACCOUNT $NEW_ADMIN - sign in once on the site with this address (Google login), then run again."
  exit 2
fi
psql <<SQL
BEGIN;
UPDATE users SET role = 'admin', full_name = 'Admin', display_name = 'Admin' WHERE lower(email) = lower('$NEW_ADMIN');
UPDATE users SET role = 'student', plan = 'free', premium_until = NULL, full_name = '', display_name = '', name_confirmed_at = NULL WHERE lower(email) = lower('$OLD_ADMIN');
COMMIT;
SQL
echo "Accounts now:"
psql -c "SELECT email || '  name=' || display_name || '  role=' || role || '  plan=' || plan || '  premium_until=' || coalesce(premium_until::text, '-') FROM users WHERE lower(email) IN (lower('$NEW_ADMIN'), lower('$OLD_ADMIN'))"

if grep -q '^ADMIN_NOTIFY_EMAILS=' .env.production; then
  sed -i "s/^ADMIN_NOTIFY_EMAILS=.*/ADMIN_NOTIFY_EMAILS=$NEW_ADMIN/" .env.production
else
  echo "ADMIN_NOTIFY_EMAILS=$NEW_ADMIN" >> .env.production
fi
"${COMPOSE[@]}" up -d --no-deps api worker >/dev/null
echo "ADMIN_NOTIFY_EMAILS=$NEW_ADMIN (api restarted)"
echo "SWAP ADMIN DONE"
