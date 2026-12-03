## Hướng làm

1. Một hàm phụ trả về `(amount, reason)` và dừng ở lỗi đầu tiên.
2. Chỉ đặt `try` quanh `int()`.

## Lời giải mẫu

```python
def check_row(r):
    if r["amount"] is None:
        return None, "missing_amount"
    try:
        amount = int(r["amount"])
    except ValueError:
        return None, "not_a_number"
    if amount < 0:
        return None, "negative"
    if r["currency"] is None or r["currency"].upper() != "VND":
        return None, "currency"
    return amount, None


def check_rows(rows):
    out = []
    for r in rows:
        amount, reason = check_row(r)
        out.append({"row_id": r["row_id"], "status": "ok" if reason is None else "bad", "amount": amount, "reason": reason})
    return out
```

## Lỗi thường gặp

- chỉ nhận 'VND' viết hoa
- kiểm loại tiền trước số tiền

## Tự làm lại

Đóng tab này, tự viết lại hàm `check_rows` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
