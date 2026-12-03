## Hướng làm

1. Viết `attainment(actual, target)` với phép kiểm bằng 0 trước.
2. Gọi nó trong dict comprehension hoặc vòng lặp.

## Lời giải mẫu

```python
def attainment(actual, target):
    if target == 0:
        return None
    return round(actual / target, 3)


def attainments(reps):
    return {r["name"]: attainment(r["actual"], r["target"]) for r in reps}
```

## Lỗi thường gặp

- trả về 0 khi target bằng 0 thay vì None
- trả về phần trăm (× 100)

## Tự làm lại

Đóng tab này, tự viết lại hàm `attainments` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
