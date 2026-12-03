## Hướng giải

1. Lọc bỏ giao dịch test trước.
2. Gộp các lần thử thành một dòng mỗi yêu cầu bằng BOOL_OR(status = 'success').
3. Rồi tính tỷ lệ theo merchant.

## Query tham khảo

```sql
WITH req AS (
    SELECT merchant, request_id, BOOL_OR(status = 'success') AS ok
    FROM payment_attempts
    WHERE NOT is_test
    GROUP BY merchant, request_id
)
SELECT merchant, COUNT(*) AS requests, COUNT(*) FILTER (WHERE ok) AS successful,
       ROUND(COUNT(*) FILTER (WHERE ok) * 100.0 / COUNT(*), 2) AS success_rate
FROM req
GROUP BY merchant
ORDER BY merchant;
```

## Lỗi thường gặp

- đếm lần thử: mỗi lần thử lại cộng thêm một lần thất bại
- giữ lại giao dịch test

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
