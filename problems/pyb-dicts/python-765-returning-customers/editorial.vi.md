## Hướng làm

1. Đổi hai list thành set.
2. `&` là giao, `-` là hiệu.
3. Đếm bằng `len()`.

## Lời giải mẫu

```python
def customer_flow(march, april):
    m, a = set(march), set(april)
    return {"returning": len(m & a), "new": len(a - m), "lost": len(m - a)}
```

## Lỗi thường gặp

- đảo new và lost (march - april là khách rời đi, không phải khách mới)
- dùng | (hợp) cho khách quay lại

## Tự làm lại

Đóng tab này, tự viết lại hàm `customer_flow` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
