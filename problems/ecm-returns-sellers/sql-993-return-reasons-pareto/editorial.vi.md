## Hướng giải

1. Gộp nhóm trước, rồi dùng window function trên bảng nhỏ.
2. `SUM(x) OVER ()` là tổng, `SUM(x) OVER (ORDER BY …)` là tổng cộng dồn.
3. Thứ tự trong window phải giống `ORDER BY` cuối cùng.

## Query tham khảo

```sql
WITH r AS (SELECT COALESCE(reason, 'Unknown') AS reason, COUNT(*) AS returns, SUM(refund_amount) AS refunded FROM returns  GROUP BY 1)
SELECT reason, returns, refunded, ROUND(refunded * 100.0 / SUM(refunded) OVER (), 2) AS share_pct,
       ROUND(SUM(refunded) OVER (ORDER BY refunded DESC, reason ROWS UNBOUNDED PRECEDING) * 100.0 / SUM(refunded) OVER (), 2) AS cumulative_pct
FROM r ORDER BY refunded DESC, reason;
```

## Lỗi thường gặp

- bỏ lượt trả không có lý do nên mọi tỷ trọng đều cao hơn thật
- cộng dồn theo thứ tự bảng chữ cái

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
