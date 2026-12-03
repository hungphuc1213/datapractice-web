## Hướng giải

1. Tính doanh thu từng khách trước (LEFT JOIN để khách chưa mua có 0, FILTER chỉ giữ đơn paid).
2. Rồi theo kênh: số khách, LTV và CAC, ghép với bảng chi phí.
3. So sánh LTV / CAC chưa làm tròn với 3 trong CASE.

## Query tham khảo

```sql
WITH rev AS (
    SELECT c.channel, c.customer_id, COALESCE(SUM(o.amount) FILTER (WHERE o.status = 'paid'), 0) AS revenue
    FROM customers c
    LEFT JOIN orders o ON o.customer_id = c.customer_id
    GROUP BY c.channel, c.customer_id
),
per_channel AS (
    SELECT r.channel, COUNT(*) AS customers, SUM(r.revenue)::numeric / COUNT(*) AS ltv, s.spend::numeric / COUNT(*) AS cac
    FROM rev r
    JOIN acquisition_spend s ON s.channel = r.channel
    GROUP BY r.channel, s.spend
)
SELECT channel, customers, ROUND(cac, 0) AS cac, ROUND(ltv, 0) AS ltv, ROUND(ltv / cac, 2) AS ltv_cac,
       CASE WHEN ltv / cac >= 3 THEN 'invest' ELSE 'review' END AS decision
FROM per_channel
ORDER BY ltv_cac DESC, channel;
```

## Lỗi thường gặp

- LTV chỉ tính trung bình trên khách có mua (bỏ khách không có đơn paid)
- tính cả đơn bị hoàn tiền vào doanh thu

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
