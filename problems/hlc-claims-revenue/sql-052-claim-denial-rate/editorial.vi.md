## Hướng giải

1. Dùng `FILTER` với cùng phạm vi cho tử số và mẫu số.
2. Tính theo số hồ sơ và theo giá trị có thể cho hai câu chuyện khác nhau.

## Query tham khảo

```sql
SELECT insurer, COUNT(*) FILTER (WHERE status <> 'pending') AS decided, COUNT(*) FILTER (WHERE status = 'denied') AS denied,
       ROUND(COUNT(*) FILTER (WHERE status = 'denied') * 100.0 / COUNT(*) FILTER (WHERE status <> 'pending'), 1) AS denial_pct,
       ROUND(COALESCE(SUM(amount) FILTER (WHERE status = 'denied'), 0) * 100.0 / SUM(amount) FILTER (WHERE status <> 'pending'), 1) AS denied_value_pct,
       COALESCE(SUM(amount) FILTER (WHERE status = 'pending'), 0) AS pending_amount
FROM claims GROUP BY insurer ORDER BY insurer;
```

## Lỗi thường gặp

- chia cho mọi hồ sơ: cứ gửi nhiều hồ sơ mới là tỷ lệ giảm
- coi mọi hồ sơ chưa trả là bị từ chối

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
