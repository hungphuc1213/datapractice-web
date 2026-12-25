## Hướng giải

1. Lọc trạng thái trước.
2. Một `CASE` cho ra doanh thu của từng dòng.
3. `FILTER (WHERE model = '3P')` ở cả hai vế của take rate.

## Query tham khảo

```sql
SELECT category, SUM(amount) AS gmv, ROUND(SUM(CASE WHEN model = '1P' THEN amount ELSE amount * commission_pct / 100.0 END), 0) AS platform_revenue,
       ROUND(SUM(CASE WHEN model = '1P' THEN amount ELSE amount * commission_pct / 100.0 END) FILTER (WHERE model = '3P') * 100.0 / NULLIF(SUM(amount) FILTER (WHERE model = '3P'), 0), 2) AS take_rate_pct
FROM orders WHERE status = 'delivered' GROUP BY category ORDER BY category;
```

## Lỗi thường gặp

- chia hoa hồng cho toàn bộ GMV, gồm cả 1P
- ghi toàn bộ giá trị 3P là doanh thu

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
