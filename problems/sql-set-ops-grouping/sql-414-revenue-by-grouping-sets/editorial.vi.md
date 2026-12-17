## Hướng giải

1. Mỗi grouping set là một GROUP BY độc lập; kết quả được xếp chồng như UNION ALL.
2. `GROUPING(cột) = 0` nghĩa là dòng được gom theo cột đó.
3. `COALESCE(channel, region, 'All')` chọn cột đang có giá trị.

## Query tham khảo

```sql
SELECT
    CASE WHEN GROUPING(channel) = 0 THEN 'channel'
         WHEN GROUPING(region) = 0  THEN 'region'
         ELSE 'total' END                     AS breakdown,
    COALESCE(channel, region, 'All')          AS value,
    SUM(amount)                               AS revenue,
    COUNT(*)                                  AS sales
FROM sales
WHERE NOT returned
GROUP BY GROUPING SETS ((channel), (region), ())
ORDER BY 1, 2;
```

## Lỗi thường gặp

- ROLLUP (channel, region) tạo dòng kênh × vùng thay vì cách chia theo vùng
- quên grouping set rỗng ()
- giữ cả giao dịch bị trả

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
