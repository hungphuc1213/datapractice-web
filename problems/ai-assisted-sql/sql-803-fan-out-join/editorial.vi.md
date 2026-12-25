## Hướng giải

1. Kiểm tra grain sau mỗi lần join: hai item × hai lần thanh toán = bốn dòng cho một đơn.
2. Tổng hợp items và payments về một dòng mỗi đơn trước.
3. Join hai bảng tổng hợp vào orders rồi mới group theo kênh.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
Tính số đơn, giá trị đặt hàng và số tiền đã thanh toán theo từng kênh.
Một đơn có thể có nhiều dòng trong order_items và nhiều dòng trong payments. Gộp mỗi bảng về một dòng cho mỗi đơn rồi mới join.
```

## Query tham khảo

```sql
WITH i AS (
    SELECT order_id, SUM(quantity * unit_price) AS ordered_value
    FROM order_items
    GROUP BY order_id
),
p AS (
    SELECT order_id, SUM(amount) AS paid_amount
    FROM payments
    GROUP BY order_id
)
SELECT o.channel, COUNT(*) AS orders, SUM(i.ordered_value) AS ordered_value, SUM(p.paid_amount) AS paid_amount
FROM orders o
LEFT JOIN i ON i.order_id = o.order_id
LEFT JOIN p ON p.order_id = o.order_id
GROUP BY o.channel
ORDER BY ordered_value DESC, o.channel;
```

## Lỗi thường gặp

- join trực tiếp items với payments nên hai bảng nhân dòng lẫn nhau (fan-out)
- che fan-out bằng SUM(DISTINCT) nên làm mất các số tiền trùng nhau

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
