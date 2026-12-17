## Hướng giải

1. Làm sạch trước: `LOWER(TRIM(email))`.
2. `SPLIT_PART(text, '@', 2)` trả về phần thứ hai sau khi tách theo `@`.
3. Bỏ email NULL và rỗng bằng `NULLIF(TRIM(email), '') IS NOT NULL`, rồi đếm theo domain.

## Query tham khảo

```sql
SELECT
    SPLIT_PART(LOWER(TRIM(email)), '@', 2) AS domain,
    COUNT(*)                               AS leads
FROM leads
WHERE NULLIF(TRIM(email), '') IS NOT NULL
GROUP BY 1
ORDER BY leads DESC, domain;
```

## Lỗi thường gặp

- không đổi chữ thường: Gmail.com và gmail.com bị tách riêng
- giữ email trống thành một domain rỗng
- không TRIM: khoảng trắng cuối vẫn nằm trong domain

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
