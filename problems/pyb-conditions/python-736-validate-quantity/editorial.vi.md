## Hướng làm

1. Kiểm `None` trước bằng `is None` (so sánh None với số sẽ lỗi).
2. Sau đó `<= 0`, còn lại là ok.

## Lời giải mẫu

```python
def check_quantities(quantities):
    labels = []
    for q in quantities:
        if q is None:
            labels.append("missing")
        elif q <= 0:
            labels.append("invalid")
        else:
            labels.append("ok")
    return labels
```

## Lỗi thường gặp

- `if not q` coi 0 là trống (0 là falsy)
- dùng q < 0: số lượng 0 vẫn được chấp nhận

## Tự làm lại

Đóng tab này, tự viết lại hàm `check_quantities` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
