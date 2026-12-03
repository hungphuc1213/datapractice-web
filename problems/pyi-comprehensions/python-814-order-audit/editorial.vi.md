## Hướng làm

1. `all(đk for x in xs)` / `any(đk for x in xs)` nhận một generator các giá trị bool.
2. Comprehension có điều kiện cho danh sách mã.

## Lời giải mẫu

```python
def audit(orders):
    return {
        "all_paid": all(o["paid"] for o in orders),
        "any_unshipped": any(not o["shipped"] for o in orders),
        "paid_not_shipped": [o["order_id"] for o in orders if o["paid"] and not o["shipped"]],
    }
```

## Lỗi thường gặp

- dùng any() cho all_paid
- any_unshipped tính bằng not any(shipped)

## Tự làm lại

Đóng tab này, tự viết lại hàm `audit` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
