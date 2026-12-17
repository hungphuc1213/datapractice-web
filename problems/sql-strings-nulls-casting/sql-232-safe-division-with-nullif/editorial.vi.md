## Hướng giải

1. `NULLIF(x, 0)` đổi 0 thành NULL, và chia cho NULL ra NULL: không còn lỗi chia cho 0.
2. Dùng `100.0` hoặc `::numeric` để PostgreSQL không cắt phần thập phân của phép chia số nguyên.
3. Làm tròn ở bước cuối.

## Query tham khảo

```sql
SELECT
    campaign,
    ROUND(signups * 100.0 / NULLIF(clicks, 0), 2)  AS signup_rate,
    ROUND(spend::numeric / NULLIF(signups, 0), 0)  AS cost_per_signup
FROM campaigns
ORDER BY campaign;
```

## Lỗi thường gặp

- trả về 0 thay vì NULL khi mẫu số bằng 0
- signups * 100 / clicks là phép chia số nguyên
- lấy clicks chia signups

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
