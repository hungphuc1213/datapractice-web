-- Expected verdict: WA
-- Bug: labels with the quarter number only, so Q1 of two years merges
-- Bug (vi): nhãn chỉ có số quý nên Q1 của hai năm bị gộp
SELECT 'Q' || EXTRACT(QUARTER FROM ordered_at) AS quarter_label, MIN(DATE_TRUNC('quarter', ordered_at)::date) AS first_day,
       COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders WHERE status = 'completed' GROUP BY 1 ORDER BY 2;
