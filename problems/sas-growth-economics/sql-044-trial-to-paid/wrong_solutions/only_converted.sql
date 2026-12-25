-- Expected verdict: WA
-- Bug: divides by all trials of the shop instead of the source
-- Bug (vi): chia cho mọi lượt dùng thử thay vì của từng nguồn
SELECT source, COUNT(*) AS finished_trials, COUNT(converted_on) AS converted, ROUND(COUNT(converted_on) * 100.0 / SUM(COUNT(*)) OVER (), 1) AS conversion_pct,
       ROUND(AVG(converted_on - started_on), 1) AS avg_days_to_convert
FROM trials WHERE started_on + 14 <= DATE '2026-06-30' GROUP BY source ORDER BY conversion_pct DESC, source;
