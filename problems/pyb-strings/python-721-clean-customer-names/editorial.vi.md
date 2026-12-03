## Hướng làm

1. `name.split()` tách theo mọi cụm khoảng trắng và bỏ phần rỗng.
2. `' '.join(...)` nối các từ bằng một khoảng trắng.
3. `.title()` viết hoa mọi từ.

## Lời giải mẫu

```python
def clean_names(names):
    cleaned = []
    for name in names:
        cleaned.append(" ".join(name.split()).title())
    return cleaned
```

## Lỗi thường gặp

- chỉ dùng strip(): khoảng trắng thừa **bên trong** tên vẫn còn
- dùng capitalize(): chỉ từ đầu tiên được viết hoa

## Tự làm lại

Đóng tab này, tự viết lại hàm `clean_names` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
