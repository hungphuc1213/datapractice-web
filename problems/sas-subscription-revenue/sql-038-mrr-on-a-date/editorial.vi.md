## Hướng giải

1. Viết điều kiện cho một ngày trước: đã bắt đầu và chưa kết thúc.
2. Dùng `CASE` để đưa cả hai kỳ thanh toán về một tháng.

## Query tham khảo

```sql
SELECT plan, COUNT(*) AS accounts,
       ROUND(SUM(seats * price_per_seat * 1.0 / CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END), 0) AS mrr,
       ROUND(SUM(seats * price_per_seat * 1.0 / CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END) / COUNT(*), 0) AS arpa
FROM subscriptions
WHERE start_date <= DATE '2026-06-30' AND (end_date IS NULL OR end_date > DATE '2026-06-30')
GROUP BY plan ORDER BY plan;
```

## Lỗi thường gặp

- cộng tiền của cả năm vào một tháng
- bỏ mất khách đã báo ngừng nhưng vẫn còn trả tiền vào 30/6

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
