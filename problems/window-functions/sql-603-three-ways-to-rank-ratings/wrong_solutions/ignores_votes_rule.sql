-- Expected verdict: WA
-- Bug: Forgets the votes >= 50 rule -> extra tracks take positions
-- Bug (vi): Quên quy tắc votes >= 50 → các bài thừa chiếm vị trí
SELECT t.track_id, t.track_title, r.avg_score,
       ROW_NUMBER() OVER (ORDER BY r.avg_score DESC, t.track_id) AS row_num,
       RANK()       OVER (ORDER BY r.avg_score DESC)             AS score_rank,
       DENSE_RANK() OVER (ORDER BY r.avg_score DESC)             AS score_dense_rank
FROM ratings r
INNER JOIN tracks t ON t.track_id = r.track_id
WHERE r.avg_score IS NOT NULL;
