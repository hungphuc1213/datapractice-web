-- Expected verdict: WA
-- Bug: Filters the top courses first, then sums -> share_pct is computed over the top courses only
-- Bug (vi): Lọc các khóa top trước rồi mới cộng → share_pct chỉ tính trên các khóa top
WITH course_revenue AS (
    SELECT c.track, c.course_id, c.title, c.instructor, SUM(e.paid_amount) AS revenue
    FROM enrollments e INNER JOIN courses c ON c.course_id = e.course_id
    WHERE e.status = 'paid'
    GROUP BY c.track, c.course_id, c.title, c.instructor
),
ranked_courses AS (
    SELECT track, course_id, title, instructor, revenue,
           DENSE_RANK() OVER (PARTITION BY track ORDER BY revenue DESC) AS course_rank
    FROM course_revenue
),
top_courses AS (
    SELECT * FROM ranked_courses WHERE course_rank <= 2
)
SELECT track, course_id, title, instructor, revenue, course_rank,
       ROUND(100.0 * revenue / SUM(revenue) OVER (PARTITION BY track), 2) AS share_pct
FROM top_courses;
