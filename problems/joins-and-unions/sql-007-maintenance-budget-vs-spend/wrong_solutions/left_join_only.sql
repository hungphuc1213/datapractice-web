-- Expected verdict: WA
-- Bug: LEFT JOIN -> districts that only have spend are lost
-- Bug (vi): LEFT JOIN → mất các quận chỉ có chi phí
SELECT b.district_name, b.budget, COALESCE(a.spend, 0) AS spend,
       COALESCE(a.spend, 0) - b.budget AS variance
FROM maintenance_budget b
LEFT JOIN maintenance_spend a ON b.district_name = a.district_name;
