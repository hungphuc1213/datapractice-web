## Hướng làm

1. Làm sạch giao dịch trước; ngày snapshot cũng phải tính từ dữ liệu **đã làm sạch** (một giao dịch thất bại xảy ra sau không được làm dịch chuyển nó).
2. Snapshot = `MAX(purchased_at) + 1`, gắn vào mọi dòng bằng `CROSS JOIN`.
3. Theo từng học viên: recency = snapshot - lần mua gần nhất, frequency = `COUNT(DISTINCT purchase_id)` (hai giao dịch cùng ngày là hai giao dịch), monetary = tổng số tiền.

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
    SELECT MAX(purchased_at) + 1 AS snapshot_date   -- DATE + INTEGER = DATE
    FROM valid_purchases
)

SELECT
    v.learner_id,
    s.snapshot_date - MAX(v.purchased_at) AS recency_days,   -- DATE - DATE = INTEGER days
    COUNT(DISTINCT v.purchase_id)         AS frequency,
    SUM(v.amount)                         AS monetary
FROM valid_purchases v
CROSS JOIN snapshot s
GROUP BY v.learner_id, s.snapshot_date;
```

## Lỗi thường gặp

- Frequency = COUNT(DISTINCT purchased_at) → hai giao dịch cùng ngày chỉ tính một lần
- snapshot_date = MAX(purchased_at) của bảng gốc + 1 → một dòng thất bại / quà tặng xảy ra sau làm lệch recency
- snapshot_date = MAX(purchased_at) (quên + 1 ngày) → recency lệch một ngày

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
