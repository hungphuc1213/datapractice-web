## Hướng giải

1. Tính conversion với * 1.0 để phép chia không phải chia số nguyên.
2. PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY conv) với GROUP BY region cho trung vị khu vực; join lại với các cửa hàng.
3. Chỉ giữ cửa hàng dưới trung vị trước khi cộng, nếu không các cửa hàng trên trung vị sẽ triệt tiêu cơ hội.

## Query tham khảo

```sql
WITH s AS (
    SELECT store_id, region, visitors, avg_basket, buyers * 1.0 / visitors AS conv
    FROM store_metrics
),
m AS (
    SELECT region, PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY conv) AS center_conv
    FROM s
    GROUP BY region
)
SELECT s.region,
       COUNT(*) AS stores_below,
       ROUND(SUM(s.visitors * (m.center_conv - s.conv) * s.avg_basket)) AS extra_revenue
FROM s
JOIN m ON m.region = s.region
WHERE s.conv < m.center_conv
GROUP BY s.region
ORDER BY extra_revenue DESC, s.region;
```

## Lỗi thường gặp

- dùng conversion trung bình làm mốc thay vì trung vị
- giữ cả cửa hàng trên trung vị (khoảng cách âm làm giảm tổng)

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
