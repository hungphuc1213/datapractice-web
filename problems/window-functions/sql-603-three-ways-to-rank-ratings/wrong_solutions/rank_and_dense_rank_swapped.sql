-- Expected verdict: WA
-- Bug: RANK and DENSE_RANK assigned to the wrong columns
-- Bug (vi): Gán RANK và DENSE_RANK vào sai cột
SELECT t.track_id, t.track_title, r.avg_score,
       ROW_NUMBER() OVER (ORDER BY r.avg_score DESC, t.track_id) AS row_num,
       DENSE_RANK() OVER (ORDER BY r.avg_score DESC)             AS score_rank,
       RANK()       OVER (ORDER BY r.avg_score DESC)             AS score_dense_rank
FROM ratings r
INNER JOIN tracks t ON t.track_id = r.track_id
WHERE r.avg_score IS NOT NULL
  AND r.votes >= 50;
