## Hướng giải

1. Lấy năm và quý trong một CTE, rồi `GROUP BY ROLLUP (yr, qtr)`: dòng quý, mỗi năm một dòng, một dòng tổng chung.
2. Giữ `GROUPING()` thành cột để ghép nhãn và sắp xếp (các quý, rồi tổng phụ năm, tổng chung cuối cùng).
3. Chia cho tổng chung lấy từ scalar subquery.

## Query tham khảo

```sql
WITH s AS (
    SELECT EXTRACT(YEAR FROM sale_date)::int AS yr, EXTRACT(QUARTER FROM sale_date)::int AS qtr, amount
    FROM sales
    WHERE NOT returned
), r AS (
    SELECT yr, qtr, GROUPING(yr) AS g_yr, GROUPING(qtr) AS g_qtr, SUM(amount) AS revenue
    FROM s
    GROUP BY ROLLUP (yr, qtr)
)
SELECT
    CASE WHEN g_yr = 1  THEN 'Grand total'
         WHEN g_qtr = 1 THEN yr || ' total'
         ELSE yr || '-Q' || qtr END                                  AS period,
    revenue,
    ROUND(revenue * 100.0 / (SELECT SUM(amount) FROM s), 1)          AS share_pct
FROM r
ORDER BY g_yr, yr, g_qtr, qtr;
```

## Lỗi thường gặp

- tỉ trọng tính trên năm thay vì cả giai đoạn
- gom theo quý mà không có năm: Q2 của hai năm bị gộp
- giữ giao dịch bị trả

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
