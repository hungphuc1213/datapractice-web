## Hướng giải

1. Tạo tập khách online và tập khách tại cửa hàng.
2. `INTERSECT` giữ giá trị có ở cả hai và bỏ trùng.
3. Một ORDER BY ở cuối sắp xếp kết quả đã ghép.

## Query tham khảo

```sql
SELECT customer_id FROM sales WHERE channel = 'online'
INTERSECT
SELECT customer_id FROM sales WHERE channel = 'store'
ORDER BY customer_id;
```

## Lỗi thường gặp

- UNION trả về khách của một trong hai kênh
- INTERSECT ALL giữ một khách nhiều lần
- trả về mọi khách online

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
