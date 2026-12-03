## Hướng giải

1. Tổng hợp một lần theo kênh; FILTER loại đơn hoàn khỏi doanh thu nhưng vẫn đếm trong số đơn.
2. SUM(...) OVER () trên các dòng đã tổng hợp cho ra tỷ trọng của từng kênh.

## Query tham khảo

```sql
WITH c AS (
    SELECT channel,
           COUNT(*) AS orders,
           SUM(amount) FILTER (WHERE NOT is_refunded) AS net_revenue,
           COUNT(*) FILTER (WHERE is_refunded) * 100.0 / COUNT(*) AS refund_rate
    FROM orders
    GROUP BY channel
)
SELECT channel, orders, net_revenue,
       ROUND(net_revenue * 100.0 / SUM(net_revenue) OVER (), 2) AS net_share,
       ROUND(refund_rate, 2) AS refund_rate
FROM c
ORDER BY net_revenue DESC, channel;
```

## Lỗi thường gặp

- giữ cả đơn hoàn tiền trong net_revenue
- tính refund_rate theo tiền thay vì số đơn

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
