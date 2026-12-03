## Hướng giải

1. GROUP BY channel.
2. Mọi tỷ lệ đều tính từ SUM: tỷ lệ của tổng, không phải trung bình các tỷ lệ.
3. NULLIF(SUM(conversions), 0) biến mẫu số 0 thành NULL.

## Query tham khảo

```sql
SELECT
    channel,
    SUM(spend) AS spend,
    ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr,
    ROUND(SUM(spend)::numeric / NULLIF(SUM(conversions), 0), 0) AS cpa,
    ROUND(SUM(revenue)::numeric / SUM(spend), 2) AS roas
FROM ad_daily
GROUP BY channel
ORDER BY roas DESC, channel;
```

## Lỗi thường gặp

- lấy trung bình CTR từng ngày thay vì chia trên tổng
- CPA chia chi phí cho số click (đó là CPC)

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
