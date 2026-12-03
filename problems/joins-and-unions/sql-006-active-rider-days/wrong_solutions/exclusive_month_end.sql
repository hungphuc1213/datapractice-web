-- Expected verdict: WA
-- Bug: unlock_date < '2026-01-31' -> the last day of the month is lost
-- Bug (vi): Unlock_date < '2026-01-31' → mất ngày cuối cùng của tháng
SELECT rider_id, unlock_date FROM app_unlocks
WHERE unlock_date >= DATE '2026-01-01' AND unlock_date < DATE '2026-01-31'
UNION
SELECT rider_id, unlock_date FROM card_unlocks
WHERE unlock_date >= DATE '2026-01-01' AND unlock_date < DATE '2026-01-31';
