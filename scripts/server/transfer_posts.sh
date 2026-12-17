#!/usr/bin/env bash
# scripts/server/transfer_posts.sh - after the admin swap (2026-12-15): the center's Discuss posts and comments
# written with the old admin account move to the new admin, so announcements show the Admin badge again.
set -euo pipefail
NEW_ADMIN="${NEW_ADMIN:?}"; OLD_ADMIN="${OLD_ADMIN:?}"
cd /opt/lydata
COMPOSE=(docker compose -f docker-compose.prod.yml --env-file .env.production)
"${COMPOSE[@]}" exec -T postgres psql -U practice -d practice -v ON_ERROR_STOP=1 -qAt <<SQL
BEGIN;
WITH n AS (SELECT id FROM users WHERE lower(email) = lower('$NEW_ADMIN') AND role = 'admin'),
     o AS (SELECT id FROM users WHERE lower(email) = lower('$OLD_ADMIN'))
UPDATE discuss_posts SET user_id = (SELECT id FROM n) WHERE user_id = (SELECT id FROM o) AND EXISTS (SELECT 1 FROM n);
WITH n AS (SELECT id FROM users WHERE lower(email) = lower('$NEW_ADMIN') AND role = 'admin'),
     o AS (SELECT id FROM users WHERE lower(email) = lower('$OLD_ADMIN'))
UPDATE discuss_comments SET user_id = (SELECT id FROM n) WHERE user_id = (SELECT id FROM o) AND EXISTS (SELECT 1 FROM n);
COMMIT;
SELECT 'posts by admin now: ' || count(*) FROM discuss_posts p JOIN users u ON u.id = p.user_id WHERE u.role = 'admin';
SQL
echo "TRANSFER POSTS DONE"
