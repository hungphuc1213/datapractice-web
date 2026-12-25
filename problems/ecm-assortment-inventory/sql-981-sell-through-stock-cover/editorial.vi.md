## Hướng giải

1. Gộp `sales` theo SKU rồi `LEFT JOIN` từ `inventory`.
2. Tồn cuối = tồn đầu + nhập − bán.
3. Cover = tồn cuối / (số bán / 4). Bảo vệ phép chia bằng `NULLIF`.

## Query tham khảo

```sql
WITH s AS (SELECT sku, SUM(units) AS sold FROM sales GROUP BY sku),
b AS (SELECT i.sku, COALESCE(s.sold, 0) AS sold, i.opening_stock + i.received AS available FROM inventory i LEFT JOIN s ON s.sku = i.sku)
SELECT sku, sold AS units_sold, ROUND(sold * 100.0 / available, 2) AS sell_through_pct,
       ROUND((available - sold) * 4.0 / NULLIF(sold, 0), 1) AS weeks_of_cover,
       CASE WHEN sold = 0 THEN 'no sales' WHEN (available - sold) * 4.0 / sold < 2 THEN 'reorder'
            WHEN (available - sold) * 4.0 / sold > 12 THEN 'overstock' ELSE 'ok' END AS stock_status
FROM b ORDER BY sku;
```

## Lỗi thường gặp

- làm mất sản phẩm không bán được, đúng nhóm hàng chết cần tìm
- coi tổng 4 tuần như lượng bán của một tuần

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
