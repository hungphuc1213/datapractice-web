## Hướng giải

1. Cửa sổ trượt cần `RANGE BETWEEN INTERVAL '10 minutes' PRECEDING AND CURRENT ROW`.
2. Partition theo thẻ, sắp theo thời gian.
3. Lọc số đếm ở query ngoài rồi mới gom theo thẻ.

## Query tham khảo

```sql
WITH w AS (SELECT *, COUNT(*) OVER (PARTITION BY card_id ORDER BY paid_at RANGE BETWEEN INTERVAL '10 minutes' PRECEDING AND CURRENT ROW) AS n FROM card_payments )
SELECT card_id, COUNT(*) AS flagged_payments, MIN(paid_at) AS first_flagged_at, SUM(amount) AS flagged_amount
FROM w WHERE n >= 4 GROUP BY card_id ORDER BY flagged_payments DESC, card_id;
```

## Lỗi thường gặp

- bỏ qua các lần thử bị từ chối
- dùng khung 10 phút cố định nên đợt tấn công vắt qua hai khung bị lọt

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
