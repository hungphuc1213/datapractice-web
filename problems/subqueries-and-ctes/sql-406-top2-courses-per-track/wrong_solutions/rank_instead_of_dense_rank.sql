-- Expected verdict: WA
-- Bug: RANK() -> after a tie at rank 1 the next course gets rank 3 and is dropped
-- Bug (vi): RANK() → sau khi bằng nhau ở hạng 1, khóa tiếp theo bị hạng 3 và bị loại
WITH course_revenue AS (
    SELECT c.track, c.course_id, c.title, c.instructor, SUM(e.paid_amount) AS revenue
    FROM enrollments e INNER JOIN courses c ON c.course_id = e.course_id
    WHERE e.status = 'paid'
    GROUP BY c.track, c.course_id, c.title, c.instructor
),
ranked_courses AS (
    SELECT track, course_id, title, instructor, revenue,
           RANK() OVER (PARTITION BY track ORDER BY revenue DESC) AS course_rank,
           SUM(revenue) OVER (PARTITION BY track) AS track_revenue
    FROM course_revenue
)
SELECT track, course_id, title, instructor, revenue, course_rank,
       ROUND(100.0 * revenue / track_revenue, 2) AS share_pct
FROM ranked_courses
WHERE course_rank <= 2;
