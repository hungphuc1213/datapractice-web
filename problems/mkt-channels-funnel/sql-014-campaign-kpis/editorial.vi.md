## Hướng giải

1. Nhóm theo chiến dịch và cộng tất cả trước.
2. Chia các tổng cho nhau, không lấy trung bình tỷ lệ từng ngày.
3. `NULLIF(SUM(orders), 0)` bảo vệ phép chia.

## Query tham khảo

```sql
SELECT campaign, SUM(spend) AS spend, ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr_pct,
       ROUND(SUM(orders) * 100.0 / SUM(clicks), 2) AS cvr_pct, ROUND(SUM(spend) * 1.0 / NULLIF(SUM(orders), 0), 0) AS cpa,
       ROUND(SUM(revenue) * 1.0 / SUM(spend), 2) AS roas
FROM ad_days GROUP BY campaign ORDER BY campaign;
```

## Lỗi thường gặp

- lấy trung bình tỷ lệ từng ngày: ngày rất nhỏ nặng ngang ngày lớn
- ghi CPA bằng 0 cho chiến dịch không có đơn, khiến nó trông tốt nhất

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
