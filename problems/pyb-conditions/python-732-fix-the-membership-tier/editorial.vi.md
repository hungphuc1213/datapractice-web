## Hướng làm

1. `if/elif` dừng ở điều kiện đúng đầu tiên.
2. Vì vậy hãy kiểm ngưỡng cao nhất trước.

## Lời giải mẫu

```python
def tiers(spends):
    result = []
    for s in spends:
        if s >= 10_000_000:
            result.append("Gold")
        elif s >= 5_000_000:
            result.append("Silver")
        else:
            result.append("Member")
    return result
```

## Lỗi thường gặp

- kiểm Silver trước: khách Gold dừng ở điều kiện Silver

## Tự làm lại

Đóng tab này, tự viết lại hàm `tiers` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
