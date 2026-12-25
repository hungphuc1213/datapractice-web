## Hướng giải

1. Chỉ xét `attempt = 1`.
2. SQL không có hàm PRODUCT: dùng `EXP(SUM(LN(x)))`.
3. Xếp hạng công đoạn trong từng dòng xe để tìm chỗ yếu nhất.

## Query tham khảo

```sql
WITH s AS (
    SELECT model, step, COUNT(*) FILTER (WHERE attempt = 1 AND result = 'pass') * 1.0 / COUNT(*) FILTER (WHERE attempt = 1) AS fpy
    FROM inspections GROUP BY model, step
), w AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY model ORDER BY fpy, step) AS rn FROM s)
SELECT model, ROUND(EXP(SUM(LN(fpy))) * 100, 1) AS rty_pct, MAX(step) FILTER (WHERE rn = 1) AS weakest_step, ROUND(MIN(fpy) * 100, 1) AS weakest_fpy_pct
FROM w GROUP BY model ORDER BY model;
```

## Lỗi thường gặp

- lấy số lần đạt chia cho mọi lần kiểm tra, gồm cả lần sửa
- lấy trung bình ba yield thay vì nhân

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
