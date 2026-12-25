-- Expected verdict: WA
-- Bug: divides by the category's own revenue
-- Bug (vi): chia cho doanh thu của chính category đó
WITH q AS (SELECT MIN(quarter) AS q0, MAX(quarter) AS q1 FROM category_revenue),
     c AS (SELECT r.category, COALESCE(SUM(r.revenue) FILTER (WHERE r.quarter = q.q0), 0) AS revenue_before, COALESCE(SUM(r.revenue) FILTER (WHERE r.quarter = q.q1), 0) AS revenue_after
           FROM category_revenue r CROSS JOIN q GROUP BY r.category)
SELECT category, revenue_before, revenue_after, revenue_after - revenue_before AS change,
       ROUND((revenue_after - revenue_before) * 100.0 / NULLIF(revenue_before, 0), 2) AS contribution_pp FROM c ORDER BY change, category;
