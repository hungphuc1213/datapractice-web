## Hướng giải

1. Trung bình của cột 0/1 chính là tỷ lệ.
2. `FILTER` tách hai nhóm.
3. Nhóm holdout cho biết chuyện gì xảy ra nếu không có chiến dịch.

## Query tham khảo

```sql
WITH g AS (
    SELECT campaign, COUNT(*) FILTER (WHERE grp = 'exposed') AS reached, SUM(bought) FILTER (WHERE grp = 'exposed') AS buyers,
           AVG(bought) FILTER (WHERE grp = 'exposed') AS r1, AVG(bought) FILTER (WHERE grp = 'holdout') AS r0
    FROM campaign_customers GROUP BY campaign
)
SELECT campaign, reached, buyers, ROUND(r1 * 100, 1) AS exposed_rate_pct, ROUND(r0 * 100, 1) AS holdout_rate_pct, ROUND(reached * (r1 - r0), 1) AS incremental_buyers
FROM g ORDER BY campaign;
```

## Lỗi thường gặp

- ghi công mọi người mua cho chiến dịch, kể cả người đằng nào cũng mua
- trừ số người mua cho nhau dù hai nhóm khác quy mô

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
