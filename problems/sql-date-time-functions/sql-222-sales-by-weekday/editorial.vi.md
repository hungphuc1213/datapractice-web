## Hướng giải

1. `EXTRACT(ISODOW FROM ordered_at)` cho 1 (Thứ Hai) … 7 (Chủ Nhật).
2. `TO_CHAR(ordered_at, 'FMDay')` cho tên thứ; tiền tố `FM` bỏ khoảng trắng đệm.
3. GROUP BY cả hai cột (tên thứ chỉ phụ thuộc vào thứ) rồi sắp xếp theo số thứ.

## Query tham khảo

```sql
SELECT
    EXTRACT(ISODOW FROM ordered_at)::int AS iso_weekday,
    TO_CHAR(ordered_at, 'FMDay')         AS weekday_name,
    COUNT(*)                             AS orders,
    ROUND(AVG(amount), 0)                AS avg_amount
FROM orders
WHERE status = 'completed'
GROUP BY 1, 2
ORDER BY iso_weekday;
```

## Lỗi thường gặp

- EXTRACT(DOW) đánh số Chủ Nhật là 0 thay vì 7
- sắp xếp theo tên thứ theo bảng chữ cái (Friday, Monday, …)
- giữ cả đơn bị hủy

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
