## Hướng giải

1. `LEFT JOIN` giữ lại hồ sơ bị từ chối để tính approval rate.
2. Hai tỷ lệ, hai mẫu số: mọi hồ sơ, rồi các khoản vay đã chín.
3. Dùng `FILTER` cho điều kiện và `NULLIF` cho nhóm rỗng.

## Query tham khảo

```sql
SELECT CASE WHEN a.score >= 700 THEN 'A 700+' WHEN a.score >= 650 THEN 'B 650-699' WHEN a.score >= 600 THEN 'C 600-649' WHEN a.score >= 550 THEN 'D 550-599' ELSE 'E below 550' END AS score_band,
       COUNT(*) AS applications, ROUND(COUNT(*) FILTER (WHERE a.decision = 'approved') * 100.0 / COUNT(*), 2) AS approval_rate_pct,
       COUNT(p.app_id) FILTER (WHERE p.months_on_book >= 12) AS mature_loans, ROUND(COUNT(*) FILTER (WHERE p.max_dpd >= 90 AND p.months_on_book >= 12) * 100.0 / NULLIF(COUNT(p.app_id) FILTER (WHERE p.months_on_book >= 12), 0), 2) AS bad_rate_pct
FROM applications a LEFT JOIN loan_performance p ON p.app_id = a.app_id GROUP BY 1 ORDER BY 1;
```

## Lỗi thường gặp

- đánh giá cả khoản vay dưới 12 tháng tuổi
- chia nợ xấu cho mọi hồ sơ, kể cả hồ sơ bị từ chối
- xếp điểm 550, 600, 650, 700 vào nhóm thấp hơn

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
