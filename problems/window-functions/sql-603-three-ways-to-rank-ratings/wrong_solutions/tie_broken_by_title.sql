-- Expected verdict: WA
-- Bug: ROW_NUMBER tie-breaker on track_title instead of track_id
-- Bug (vi): ROW_NUMBER phân định theo track_title thay vì track_id
SELECT t.track_id, t.track_title, r.avg_score,
       ROW_NUMBER() OVER (ORDER BY r.avg_score DESC, t.track_title) AS row_num,
       RANK()       OVER (ORDER BY r.avg_score DESC)                AS score_rank,
       DENSE_RANK() OVER (ORDER BY r.avg_score DESC)                AS score_dense_rank
FROM ratings r
INNER JOIN tracks t ON t.track_id = r.track_id
WHERE r.avg_score IS NOT NULL
  AND r.votes >= 50;
