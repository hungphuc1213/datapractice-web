## Hướng giải

1. `PERCENT_RANK() = (hạng − 1) / (số dòng − 1)`; `CUME_DIST() = số dòng có giá trị ≤ dòng hiện tại / số dòng`. Cả hai xử lý đồng hạng như nhau.
2. Hai hàm trả về double precision: ép sang numeric trước khi ROUND có số chữ số.
3. Tính trong CTE, rồi suy ra cờ.

## Query tham khảo

```sql
WITH r AS (
    SELECT kit_id, cuisine, orders,
           PERCENT_RANK() OVER (PARTITION BY cuisine ORDER BY orders) AS pr,
           CUME_DIST()    OVER (PARTITION BY cuisine ORDER BY orders) AS cd
    FROM kits
)
SELECT kit_id, cuisine, orders,
       ROUND(pr::numeric, 3) AS pct_rank,
       ROUND(cd::numeric, 3) AS cume_dist,
       CASE WHEN cd > 0.75 THEN 'yes' ELSE 'no' END AS top_quartile
FROM r
ORDER BY cuisine, orders, kit_id;
```

## Lỗi thường gặp

- RANK / COUNT không phải PERCENT_RANK (không bao giờ bằng 0)
- ROW_NUMBER / COUNT tách các bộ bằng nhau thành giá trị khác nhau
- xếp hạng trên toàn thực đơn thay vì trong từng ẩm thực

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
