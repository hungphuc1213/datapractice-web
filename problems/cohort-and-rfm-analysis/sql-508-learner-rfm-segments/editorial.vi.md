## Hướng làm

1. Dùng lại cách chấm điểm RFM của sql-507.
2. Gán mỗi học viên một phân khúc bằng `CASE`. Thứ tự quan trọng: quy tắc khớp đầu tiên được chọn, nên Champions được kiểm tra trước Loyal Learners, và Loyal Learners trước At Risk.
3. Để liệt kê **đủ 7** phân khúc, kể cả phân khúc trống, dựng danh sách phân khúc bằng `VALUES (...)` rồi `LEFT JOIN` học viên vào.
4. Đếm bằng `COUNT(s.learner_id)` (0 với phân khúc trống; `COUNT(*)` sẽ cho 1) và bọc tổng trong `COALESCE(..., 0)`.

## Câu truy vấn mẫu

```sql
WITH valid_purchases AS (
    SELECT
        purchase_id,
        learner_id,
        purchased_at,
        amount
    FROM purchases
    WHERE payment_status = 'paid'
      AND learner_id IS NOT NULL
      AND amount > 0
),

snapshot AS (
    SELECT MAX(purchased_at) + 1 AS snapshot_date   -- day after the latest valid purchase
    FROM valid_purchases
),

rfm_raw AS (
    SELECT
        v.learner_id,
        s.snapshot_date - MAX(v.purchased_at) AS recency_days,
        COUNT(DISTINCT v.purchase_id)         AS frequency,
        SUM(v.amount)                         AS monetary
    FROM valid_purchases v
    CROSS JOIN snapshot s
    GROUP BY v.learner_id, s.snapshot_date
),

rfm_score AS (
    SELECT
        learner_id,
        recency_days,
        frequency,
        monetary,
        NTILE(5) OVER (ORDER BY recency_days DESC, learner_id ASC)           AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC, monetary ASC, learner_id ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC, learner_id ASC)                AS m_score
    FROM rfm_raw
),

learner_segment AS (
    SELECT
        learner_id,
        monetary,
        CASE
            WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4 THEN 'Champions'
            WHEN f_score >= 4                                   THEN 'Loyal Learners'
            WHEN r_score >= 4 AND f_score BETWEEN 2 AND 3       THEN 'Potential Loyalist'
            WHEN r_score >= 4 AND f_score = 1                   THEN 'New Learners'
            WHEN r_score <= 2 AND f_score >= 3                  THEN 'At Risk'
            WHEN r_score <= 2 AND f_score <= 2                  THEN 'Lost'
            ELSE 'Need Attention'
        END AS segment
    FROM rfm_score
),

segment_list (segment) AS (
    VALUES ('Champions'), ('Loyal Learners'), ('Potential Loyalist'), ('New Learners'),
           ('At Risk'), ('Lost'), ('Need Attention')
)

SELECT
    l.segment,
    COUNT(s.learner_id)          AS learner_count,
    COALESCE(SUM(s.monetary), 0) AS total_monetary
FROM segment_list l
LEFT JOIN learner_segment s
    ON s.segment = l.segment
GROUP BY l.segment
ORDER BY learner_count DESC, l.segment ASC;
```

## Lỗi thường gặp

- Kiểm tra At Risk trước Loyal Learners → học viên có r <= 2 và f >= 4 rơi vào sai phân khúc
- COUNT(*) sau LEFT JOIN → phân khúc trống hiện learner_count = 1
- Nhóm trực tiếp các học viên đã chấm điểm → thiếu các phân khúc có 0 học viên

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
