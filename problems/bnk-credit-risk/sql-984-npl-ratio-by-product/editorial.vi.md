## Hướng giải

1. Tính `days_past_due` lớn nhất theo khách bằng window function.
2. Phân loại mọi khoản vay theo giá trị xấu nhất đó.
3. Cộng số tiền theo sản phẩm rồi mới chia.

## Query tham khảo

```sql
WITH c AS (SELECT *, MAX(days_past_due) OVER (PARTITION BY customer_id) AS worst FROM loans)
SELECT product, SUM(outstanding) AS outstanding, COALESCE(SUM(outstanding) FILTER (WHERE worst > 90), 0) AS npl_outstanding,
       ROUND(COALESCE(SUM(outstanding) FILTER (WHERE worst > 90), 0) * 100.0 / SUM(outstanding), 2) AS npl_ratio_pct
FROM c GROUP BY product ORDER BY npl_ratio_pct DESC, product;
```

## Lỗi thường gặp

- bỏ qua quy tắc theo khách hàng
- coi đúng 90 ngày đã là nợ xấu
- tính tỷ lệ theo số khoản vay

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
