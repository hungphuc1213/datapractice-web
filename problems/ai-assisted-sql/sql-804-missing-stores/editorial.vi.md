## Hướng giải

1. So số dòng kết quả với số cửa hàng: chỉ một phép kiểm tra này là lộ lỗi.
2. Cửa hàng không có đơn thì `o.status` là NULL, và WHERE loại luôn dòng đó.
3. Chuyển điều kiện vào mệnh đề ON.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
Báo cáo số đơn hoàn tất và doanh thu theo cửa hàng. Nhớ dùng LEFT JOIN để không mất cửa hàng nào.
Cửa hàng không có đơn hoàn tất vẫn phải xuất hiện, với số 0. Đặt điều kiện status trong ON, không đặt trong WHERE.
```

## Query tham khảo

```sql
SELECT s.store_name, s.region, COUNT(o.order_id) AS completed_orders, COALESCE(SUM(o.amount), 0) AS revenue
FROM stores s
LEFT JOIN orders o ON o.store_id = s.store_id AND o.status = 'completed'
GROUP BY s.store_id, s.store_name, s.region
ORDER BY revenue DESC, s.store_name;
```

## Lỗi thường gặp

- lọc bảng bên phải trong WHERE nên LEFT JOIN trở thành INNER JOIN
- COUNT(*) trả về 1 cho cửa hàng không có đơn

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
