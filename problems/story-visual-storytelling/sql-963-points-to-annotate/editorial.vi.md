## Hướng giải

1. Ba truy vấn nhỏ ORDER BY … LIMIT 1 nối bằng UNION ALL cho ba điểm (bọc mỗi truy vấn trong ngoặc).
2. Thêm ngày làm khóa sắp xếp thứ hai để phá thế hòa.
3. CROSS JOIN với CTE một dòng chứa trung bình để so mọi điểm với nó.

## Query tham khảo

```sql
WITH a AS (SELECT AVG(signups) AS avg_signups FROM daily_signups),
pts AS (
    (SELECT 'peak' AS marker, signup_date, signups FROM daily_signups ORDER BY signups DESC, signup_date LIMIT 1)
    UNION ALL
    (SELECT 'trough', signup_date, signups FROM daily_signups ORDER BY signups, signup_date LIMIT 1)
    UNION ALL
    (SELECT 'latest', signup_date, signups FROM daily_signups ORDER BY signup_date DESC LIMIT 1)
)
SELECT p.marker, p.signup_date, p.signups, ROUND((p.signups - a.avg_signups) * 100.0 / a.avg_signups, 2) AS vs_avg_pct
FROM pts p
CROSS JOIN a
ORDER BY p.signup_date;
```

## Lỗi thường gặp

- phá thế hòa bằng ngày muộn nhất thay vì sớm nhất
- chia cho chính số đăng ký của điểm thay vì trung bình

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
