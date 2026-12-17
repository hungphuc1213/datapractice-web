## Hướng giải

1. Trong mẫu TO_CHAR, chữ trong dấu ngoặc kép được in nguyên văn: `"Q"` in ra chữ Q, `Q` đứng riêng in ra số quý.
2. `DATE_TRUNC('quarter', ...)` cho ngày đầu quý.
3. GROUP BY cả hai, sắp xếp theo ngày chứ không theo nhãn.

## Query tham khảo

```sql
SELECT
    TO_CHAR(ordered_at, 'YYYY-"Q"Q')         AS quarter_label,
    DATE_TRUNC('quarter', ordered_at)::date  AS first_day,
    COUNT(*)                                 AS orders,
    SUM(amount)                              AS revenue
FROM orders
WHERE status = 'completed'
GROUP BY 1, 2
ORDER BY first_day;
```

## Lỗi thường gặp

- nhãn chỉ có số quý nên Q1 của hai năm bị gộp
- viết `'YYYY-QQ'`: chữ Q thứ hai cũng là mẫu quý (`2025-44`)
- first_day cắt theo tháng nên mỗi quý bị tách thành từng tháng

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
