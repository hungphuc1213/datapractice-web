-- Expected verdict: WA
-- Bug: includes trials that still have days left
-- Bug (vi): tính cả lượt dùng thử còn hạn
SELECT source, COUNT(*) AS finished_trials, COUNT(converted_on) AS converted, ROUND(COUNT(converted_on) * 100.0 / COUNT(*), 1) AS conversion_pct,
       ROUND(AVG(converted_on - started_on), 1) AS avg_days_to_convert
FROM trials GROUP BY source ORDER BY conversion_pct DESC, source;
