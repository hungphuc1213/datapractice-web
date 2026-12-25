## Hướng giải

1. Quy định bảo vệ con người nên phải đếm người: COUNT(DISTINCT customer_id).
2. Lấy ngưỡng bằng CROSS JOIN và đưa nó vào GROUP BY.
3. Dùng cùng một điều kiện cho giá trị và cờ đánh dấu.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
Tính chi tiêu trung bình mỗi khách theo thành phố, ẩn các nhóm nhỏ.
Nhóm nhỏ là nhóm có số khách hàng khác nhau ít hơn min_customers. Đếm số khách, không đếm số lần mua.
```

## Query tham khảo

```sql
SELECT p.city, COUNT(DISTINCT p.customer_id) AS customers,
       CASE WHEN COUNT(DISTINCT p.customer_id) >= r.min_customers
            THEN ROUND(SUM(p.amount) * 1.0 / COUNT(DISTINCT p.customer_id), 2) END AS avg_spend,
       COUNT(DISTINCT p.customer_id) < r.min_customers AS is_suppressed
FROM purchases p
CROSS JOIN privacy_rules r
GROUP BY p.city, r.min_customers
ORDER BY p.city;
```

## Lỗi thường gặp

- áp quy định lên số lần mua thay vì số khách
- loại hẳn các thành phố nhỏ khỏi bảng

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
