## Hướng làm

1. Làm sạch giao dịch, rồi giữ mỗi cặp (học viên, tháng) một dòng bằng `SELECT DISTINCT` và `DATE_TRUNC('month', ...)`.
2. Cohort là tháng hoạt động đầu tiên của mỗi học viên: `MIN(activity_start)`.
3. Join hoạt động với cohort và tính `month_number = (chênh lệch năm) * 12 + (chênh lệch tháng)`, nên tháng 12 → tháng 1 ra 1, không phải -11.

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

monthly_activity AS (
    SELECT DISTINCT
        learner_id,
        CAST(DATE_TRUNC('month', purchased_at) AS DATE) AS activity_start
    FROM valid_purchases
),

cohort AS (
    SELECT
        learner_id,
        MIN(activity_start) AS cohort_start
    FROM monthly_activity
    GROUP BY learner_id
)

SELECT
    a.learner_id,
    TO_CHAR(c.cohort_start, 'YYYY-MM')   AS cohort_month,
    TO_CHAR(a.activity_start, 'YYYY-MM') AS activity_month,
    CAST(
        (EXTRACT(YEAR FROM a.activity_start) - EXTRACT(YEAR FROM c.cohort_start)) * 12
      + (EXTRACT(MONTH FROM a.activity_start) - EXTRACT(MONTH FROM c.cohort_start))
    AS INTEGER) AS month_number
FROM monthly_activity a
INNER JOIN cohort c
    ON a.learner_id = c.learner_id;
```

## Lỗi thường gặp

- month_number = số ngày từ lần mua đầu / 30 → sai ở ranh giới tháng
- month_number = chỉ lấy tháng trừ tháng → tháng 12/2025 → tháng 1/2026 ra -11
- Không có DISTINCT → mỗi giao dịch một dòng thay vì mỗi tháng hoạt động một dòng

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
