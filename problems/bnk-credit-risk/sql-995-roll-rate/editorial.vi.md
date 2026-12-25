## Hướng giải

1. `LEAD(dpd)` đưa tháng sau về cùng dòng.
2. So sánh nhóm nợ, không so số ngày: 10 → 25 ngày vẫn cùng nhóm.
3. Dòng không có tháng kế tiếp chưa có kết quả nên phải loại.

## Query tham khảo

```sql
WITH b AS (SELECT *, CASE WHEN dpd = 0 THEN '0 current' WHEN dpd <= 30 THEN '1 1-30' WHEN dpd <= 60 THEN '2 31-60' WHEN dpd <= 90 THEN '3 61-90' ELSE '4 90+' END AS bucket,
                  LEAD(dpd) OVER (PARTITION BY loan_id ORDER BY month_end) AS next_dpd FROM loan_status)
SELECT bucket, SUM(outstanding) AS balance, COALESCE(SUM(outstanding) FILTER (WHERE CEIL(next_dpd / 30.0) > CEIL(dpd / 30.0)), 0) AS rolled_balance,
       ROUND(COALESCE(SUM(outstanding) FILTER (WHERE CEIL(next_dpd / 30.0) > CEIL(dpd / 30.0)), 0) * 100.0 / SUM(outstanding), 2) AS roll_rate_pct
FROM b WHERE bucket <> '4 90+' AND next_dpd IS NOT NULL GROUP BY bucket ORDER BY bucket;
```

## Lỗi thường gặp

- giữ cả tháng cuối, khi tương lai chưa biết
- đo theo số khoản vay thay vì số tiền
- tính mọi khoản còn trễ, kể cả khi nhóm nợ không đổi

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
