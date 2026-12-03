## Hướng làm

1. Duyệt `store_a + store_b`.
2. Chỉ thêm tên sách `if t not in merged`.

## Lời giải mẫu

```python
def merge_catalogs(store_a, store_b):
    merged = []
    for t in store_a + store_b:
        if t not in merged:
            merged.append(t)
    return merged
```

## Lỗi thường gặp

- nối hai list và giữ phần trùng
- dùng sorted(set(...)): hết trùng nhưng sai thứ tự

## Tự làm lại

Đóng tab này, tự viết lại hàm `merge_catalogs` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
