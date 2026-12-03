## Hướng làm

1. Chỉ giữ giao dịch hợp lệ: `payment_status = 'paid'`, học viên xác định, và `amount > 0` (mã khuyến mãi miễn phí và chargeback không phải là giao dịch mua).
2. Nhóm theo học viên và lấy ngày sớm nhất: `MIN(purchased_at)`.
3. Định dạng tháng cohort thành văn bản bằng `TO_CHAR(MIN(purchased_at), 'YYYY-MM')`.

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
)

SELECT
    learner_id,
    MIN(purchased_at)                     AS first_paid_date,
    TO_CHAR(MIN(purchased_at), 'YYYY-MM') AS cohort_month
FROM valid_purchases
GROUP BY learner_id;
```

## Lỗi thường gặp

- Dùng amount >= 0 → mã khuyến mãi miễn phí bị tính là lần mua đầu tiên
- Không loại learner_id NULL → thêm một dòng cho các lượt đổi mã quà tặng
- Quên payment_status = 'paid' → một thanh toán hoàn tiền / thất bại trước đó thành lần mua đầu tiên

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
