-- Expected verdict: WA
-- Bug: No COALESCE when computing variance -> NULL
-- Bug (vi): Không có COALESCE khi tính chênh lệch → NULL
SELECT COALESCE(b.district_name, a.district_name) AS district_name, COALESCE(b.budget, 0) AS budget,
       COALESCE(a.spend, 0) AS spend, a.spend - b.budget AS variance
FROM maintenance_budget b
FULL JOIN maintenance_spend a ON b.district_name = a.district_name;
