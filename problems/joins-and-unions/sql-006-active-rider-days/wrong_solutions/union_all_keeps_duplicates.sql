-- Expected verdict: WA
-- Bug: UNION ALL -> duplicate rows remain
-- Bug (vi): UNION ALL → các dòng trùng vẫn còn
SELECT rider_id, unlock_date FROM app_unlocks
WHERE unlock_date BETWEEN DATE '2026-01-01' AND DATE '2026-01-31'
UNION ALL
SELECT rider_id, unlock_date FROM card_unlocks
WHERE unlock_date BETWEEN DATE '2026-01-01' AND DATE '2026-01-31';
