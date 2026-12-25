## Hướng giải

1. Đặt `ABS` bên trong `SUM`.
2. Số ròng cho biết ảnh hưởng lên sổ sách, số tuyệt đối cho biết quy trình đáng tin đến đâu.

## Query tham khảo

```sql
SELECT zone, COUNT(*) AS locations, ROUND(COUNT(*) FILTER (WHERE counted_units = system_units) * 100.0 / COUNT(*), 2) AS accuracy_pct,
       SUM((counted_units - system_units) * unit_cost) AS net_variance, SUM(ABS(counted_units - system_units) * unit_cost) AS gross_variance
FROM stock_count GROUP BY zone ORDER BY gross_variance DESC, zone;
```

## Lỗi thường gặp

- lấy trị tuyệt đối sau khi cộng nên sai lệch đã triệt tiêu trước
- chỉ cộng phần bị thiếu

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
