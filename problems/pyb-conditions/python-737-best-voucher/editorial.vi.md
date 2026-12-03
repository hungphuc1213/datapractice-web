## Hướng làm

1. Mỗi đơn bắt đầu với `(None, 0)`.
2. Kiểm từng voucher bằng một `if` riêng và giữ lại nếu tốt hơn mức hiện tại.
3. Dùng `>` (không phải `>=`) để khi bằng nhau giữ voucher đứng trước.

## Lời giải mẫu

```python
def best_vouchers(orders):
    result = []
    for o in orders:
        best_code, best = None, 0
        if o["is_new"] and o["total"] >= 200_000 and 50_000 > best:
            best_code, best = "NEW50", 50_000
        if o["total"] >= 1_000_000:
            big = min(round(o["total"] * 0.1), 150_000)
            if big > best:
                best_code, best = "BIG10", big
        if o["items"] >= 5 and 30_000 > best:
            best_code, best = "MULTI", 30_000
        result.append((best_code, best))
    return result
```

## Lỗi thường gặp

- quên mức tối đa 150.000 đ của BIG10
- dùng if/elif: lấy voucher đầu tiên áp dụng được, không phải voucher tốt nhất

## Tự làm lại

Đóng tab này, tự viết lại hàm `best_vouchers` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
