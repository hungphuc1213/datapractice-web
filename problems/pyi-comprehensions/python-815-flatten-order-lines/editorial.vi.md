## Hướng làm

1. Vòng ngoài duyệt đơn, vòng trong duyệt `items.split(';')`.
2. Trong comprehension, các mệnh đề `for` xuất hiện theo đúng thứ tự như vòng lặp lồng.

## Lời giải mẫu

```python
def order_lines(orders):
    return [
        (o["order_id"], item.split(":")[0], int(item.split(":")[1]))
        for o in orders
        for item in o["items"].split(";")
    ]
```

## Lỗi thường gặp

- giữ số lượng dạng chữ
- chỉ giữ món đầu tiên của mỗi đơn

## Tự làm lại

Đóng tab này, tự viết lại hàm `order_lines` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
