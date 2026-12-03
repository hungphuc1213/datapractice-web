-- Expected verdict: WA
-- Bug: FULL JOIN but selects b.district_name -> NULL for districts that only exist in maintenance_spend
-- Bug (vi): FULL JOIN nhưng chọn b.district_name → NULL với quận chỉ có trong maintenance_spend
SELECT b.district_name, COALESCE(b.budget, 0) AS budget, COALESCE(a.spend, 0) AS spend,
       COALESCE(a.spend, 0) - COALESCE(b.budget, 0) AS variance
FROM maintenance_budget b
FULL JOIN maintenance_spend a ON b.district_name = a.district_name;
