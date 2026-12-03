## Hướng giải

1. Xoay hai tháng thành một dòng mỗi thành phố bằng SUM(...) FILTER.
2. SUM dạng window trên mọi thành phố cho tỷ trọng và tăng trưởng của cả chuỗi.
3. Gắn nhãn bằng CASE: điều kiện đầu tiên khớp sẽ thắng, nên đặt 'divergence' trước.

## Query tham khảo

```sql
WITH p AS (
    SELECT city,
           SUM(revenue) FILTER (WHERE month = (SELECT MIN(month) FROM city_monthly)) AS rev0,
           SUM(revenue) FILTER (WHERE month = (SELECT MAX(month) FROM city_monthly)) AS rev1,
           SUM(new_customers) FILTER (WHERE month = (SELECT MIN(month) FROM city_monthly)) AS cus0,
           SUM(new_customers) FILTER (WHERE month = (SELECT MAX(month) FROM city_monthly)) AS cus1
    FROM city_monthly
    GROUP BY city
),
g AS (
    SELECT city,
           rev1 * 100.0 / SUM(rev1) OVER () AS share,
           (rev1 - rev0) * 100.0 / rev0 AS rg,
           (cus1 - cus0) * 100.0 / cus0 AS cg,
           (SUM(rev1) OVER () - SUM(rev0) OVER ()) * 100.0 / SUM(rev0) OVER () AS chain_rg
    FROM p
)
SELECT city, ROUND(share, 2) AS revenue_share, ROUND(rg, 2) AS revenue_growth, ROUND(cg, 2) AS customer_growth,
       CASE WHEN (rg > 0 AND cg < 0) OR (rg < 0 AND cg > 0) THEN 'divergence'
            WHEN share < 10 AND rg > 2 * chain_rg THEN 'hidden gem'
            ELSE 'normal' END AS label
FROM g
ORDER BY label, revenue_share DESC;
```

## Lỗi thường gặp

- gắn 'divergence' cả khi hai mức tăng trưởng cùng âm
- hidden gem so với trung bình tăng trưởng các thành phố thay vì tăng trưởng của cả chuỗi

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
