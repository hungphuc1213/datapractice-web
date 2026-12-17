-- scripts/server/sql_split_posts.sql: the two seeded Discuss posts that named "SQL for Data Analysis" (split 2026-12-17).
BEGIN;
UPDATE discuss_posts
SET body = replace(body, '2. SQL for Data Analysis: truy vấn, JOIN, GROUP BY, window function.',
                         '2. SQL Fundamentals → Intermediate SQL: truy vấn, JOIN, GROUP BY, CTE, window function.')
WHERE title = 'Hỏi đáp lộ trình: nên học khoá nào trước?' AND body LIKE '%SQL for Data Analysis%';
UPDATE discuss_posts
SET body = replace(body, 'trong khoá SQL for Data Analysis (topic 1–3 miễn phí)', 'trong khoá SQL Fundamentals (miễn phí trọn khóa)')
WHERE title = 'Thử thách tuần #1: 3 bài SQL Easy' AND body LIKE '%SQL for Data Analysis%';
SELECT id, title, (body LIKE '%SQL for Data Analysis%') AS still_old FROM discuss_posts WHERE body LIKE '%SQL%' AND category IN ('idea', 'announcement') ORDER BY id;
COMMIT;
