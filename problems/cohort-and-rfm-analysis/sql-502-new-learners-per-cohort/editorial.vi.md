## Hướng làm

1. Làm sạch như trước (paid, học viên xác định, amount > 0).
2. Tìm ngày trả tiền đầu tiên của mỗi học viên, mỗi học viên một dòng.
3. Nhóm các ngày đầu tiên đó theo tháng và đếm học viên: mỗi học viên được đếm một lần, vào tháng họ trở thành học viên trả tiền.
4. Đếm số giao dịch, hay số học viên hoạt động trong từng tháng, là trả lời một câu hỏi khác.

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

first_purchase AS (
    SELECT
        learner_id,
        MIN(purchased_at) AS first_paid_date
    FROM valid_purchases
    GROUP BY learner_id
)

SELECT
    TO_CHAR(first_paid_date, 'YYYY-MM') AS cohort_month,
    COUNT(*)                            AS new_learners
FROM first_purchase
GROUP BY TO_CHAR(first_paid_date, 'YYYY-MM')
ORDER BY cohort_month;
```

## Lỗi thường gặp

- Đếm số học viên khác nhau có trả tiền trong mỗi tháng (học viên hoạt động, không phải học viên mới)
- Đếm số giao dịch trong tháng đầu thay vì số học viên
- Chỉ lọc payment_status và học viên NULL → mã khuyến mãi / chargeback quyết định cohort

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
