-- Expected verdict: WA
-- Bug: WHERE only on the second SELECT -> app unlocks outside January leak in
-- Bug (vi): WHERE chỉ ở SELECT thứ hai → lượt mở khóa bằng app ngoài tháng 1 lọt vào
SELECT rider_id, unlock_date FROM app_unlocks
UNION
SELECT rider_id, unlock_date FROM card_unlocks
WHERE unlock_date BETWEEN DATE '2026-01-01' AND DATE '2026-01-31';
