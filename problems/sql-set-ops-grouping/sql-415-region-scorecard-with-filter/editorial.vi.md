## Hướng giải

1. `agg(...) FILTER (WHERE điều_kiện)` chỉ tổng hợp các dòng thỏa điều kiện, trong cùng một GROUP BY.
2. Giữ mọi dòng (không dùng WHERE): tỉ lệ trả hàng cần các giao dịch bị trả.
3. FILTER không khớp dòng nào thì SUM trả NULL: dùng COALESCE về 0.

## Query tham khảo

```sql
SELECT
    region,
    SUM(amount) FILTER (WHERE NOT returned)                                     AS net_revenue,
    COALESCE(SUM(amount) FILTER (WHERE NOT returned AND channel = 'online'), 0) AS online_revenue,
    ROUND(COALESCE(SUM(amount) FILTER (WHERE NOT returned AND channel = 'online'), 0) * 100.0
          / SUM(amount) FILTER (WHERE NOT returned), 1)                         AS online_share,
    ROUND(COUNT(*) FILTER (WHERE returned) * 100.0 / COUNT(*), 1)               AS return_rate
FROM sales
GROUP BY region
ORDER BY region;
```

## Lỗi thường gặp

- doanh thu online tính cả giao dịch online bị trả
- return_rate tính theo tiền thay vì theo số giao dịch
- lọc giao dịch bị trả ở WHERE nên tỉ lệ trả luôn bằng 0

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
