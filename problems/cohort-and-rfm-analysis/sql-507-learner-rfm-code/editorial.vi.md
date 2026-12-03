## Hướng làm

1. Làm sạch giao dịch, tính snapshot và giá trị R, F, M thô theo từng học viên (như sql-504).
2. Chấm điểm bằng `NTILE(5)` với cách phân định ổn định: recency DESC + learner_id; frequency ASC, rồi monetary ASC, rồi learner_id; monetary ASC + learner_id.
3. Ghép các điểm thành văn bản `rfm_code` và sắp theo mã giảm dần, rồi theo học viên.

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
)

SELECT
    learner_id,
    r_score,
    f_score,
    m_score,
    CAST(r_score AS TEXT) || CAST(f_score AS TEXT) || CAST(m_score AS TEXT) AS rfm_code
FROM rfm_score
ORDER BY rfm_code DESC, learner_id ASC;
```

## Lỗi thường gặp

- F_score phân định chỉ bằng learner_id (bỏ qua monetary ASC) → điểm khác nhau dù cùng frequency
- Làm sạch thiếu amount > 0 → mã khuyến mãi / chargeback làm thay đổi F, M và ngày snapshot
- R_score sắp theo recency_days ASC → học viên gần đây nhất được 1 thay vì 5

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
