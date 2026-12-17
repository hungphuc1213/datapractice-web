## Hướng giải

1. Chỉ online = khách online EXCEPT khách cửa hàng; chỉ cửa hàng là chiều ngược lại.
2. Xếp chồng hai kết quả bằng UNION ALL (hai phần không thể trùng).
3. EXCEPT so sánh cả dòng: nhãn hằng số phải giống nhau ở hai vế của mỗi EXCEPT. Dấu ngoặc làm rõ thứ tự thực hiện.

## Query tham khảo

```sql
(SELECT customer_id, 'online' AS only_channel FROM sales WHERE channel = 'online'
 EXCEPT
 SELECT customer_id, 'online' FROM sales WHERE channel = 'store')
UNION ALL
(SELECT customer_id, 'store' FROM sales WHERE channel = 'store'
 EXCEPT
 SELECT customer_id, 'store' FROM sales WHERE channel = 'online')
ORDER BY customer_id;
```

## Lỗi thường gặp

- chỉ trả về khách chỉ mua online
- EXCEPT thứ hai so dòng ('store') với dòng ('online') nên không loại được ai
- liệt kê mọi cặp khách-kênh, kể cả khách dùng cả hai kênh

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
