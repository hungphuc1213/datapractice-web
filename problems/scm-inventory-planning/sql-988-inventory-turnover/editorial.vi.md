## Hướng giải

1. Gộp bán hàng và tồn kho riêng, rồi join một dòng mỗi ngành hàng.
2. Tồn kho tính theo giá vốn nên tử số cũng phải theo giá vốn.
3. Số ngày tồn là cách nhìn ngược của vòng quay: 90 / turnover.

## Query tham khảo

```sql
WITH c AS (SELECT category, SUM(units::bigint * unit_cost) AS cogs FROM sales WHERE sale_date BETWEEN DATE '2026-01-01' AND DATE '2026-03-31' GROUP BY category),
i AS (SELECT category, AVG(stock_value) AS avg_stock FROM stock_snapshots  GROUP BY category)
SELECT i.category, COALESCE(c.cogs, 0) AS cogs, ROUND(i.avg_stock, 0) AS avg_stock_value, ROUND(COALESCE(c.cogs, 0) / i.avg_stock, 2) AS turnover,
       ROUND(90 * i.avg_stock / c.cogs, 1) AS days_on_hand
FROM i LEFT JOIN c ON c.category = i.category ORDER BY turnover, i.category;
```

## Lỗi thường gặp

- lấy doanh thu chia tồn theo giá vốn: hai mặt bằng giá khác nhau
- chỉ dùng tồn cuối kỳ
- tính cả lượt bán ngoài quý 1

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
