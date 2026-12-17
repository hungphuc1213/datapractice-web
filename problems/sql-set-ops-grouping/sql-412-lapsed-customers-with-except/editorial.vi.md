## Hướng giải

1. `A EXCEPT B` giữ các dòng của A không có trong B, không trùng lặp. Thứ tự quan trọng: A EXCEPT B ≠ B EXCEPT A.
2. Áp cùng điều kiện (không bị trả) cho cả hai vế.

## Query tham khảo

```sql
SELECT customer_id FROM sales WHERE NOT returned AND sale_date <  DATE '2026-01-01'
EXCEPT
SELECT customer_id FROM sales WHERE NOT returned AND sale_date >= DATE '2026-01-01'
ORDER BY customer_id;
```

## Lỗi thường gặp

- trừ ngược chiều (ra khách mới của 2026)
- tính cả giao dịch bị trả là có mua
- EXCEPT ALL trừ từng giao dịch và giữ dòng trùng

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
