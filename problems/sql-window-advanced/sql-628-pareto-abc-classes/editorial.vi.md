## Hướng giải

1. Có ORDER BY mà không ghi frame, SUM dạng window dùng `RANGE UNBOUNDED PRECEDING`: các dòng cùng giá trị ORDER BY là peer và cùng nhận tổng tính đến dòng cuối của nhóm đó.
2. Ghi `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` (và thứ tự duy nhất) để cộng dồn từng dòng.
3. Chia cho `SUM(revenue) OVER ()`, tổng toàn bộ.

## Query tham khảo

```sql
WITH c AS (
    SELECT product_id, revenue,
           SUM(revenue) OVER (ORDER BY revenue DESC, product_id
                              ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) * 100.0
           / SUM(revenue) OVER () AS share
    FROM products
)
SELECT product_id, revenue, ROUND(share, 2) AS cum_share,
       CASE WHEN share <= 80 THEN 'A' WHEN share <= 95 THEN 'B' ELSE 'C' END AS abc_class
FROM c
ORDER BY revenue DESC, product_id;
```

## Lỗi thường gặp

- chỉ ORDER BY revenue dùng frame RANGE mặc định: sản phẩm bằng doanh thu có cùng tổng lũy kế
- dùng tỉ trọng riêng của từng sản phẩm thay vì tỉ trọng lũy kế
- cộng dồn từ sản phẩm nhỏ nhất

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
