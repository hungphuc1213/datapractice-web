## Hướng làm

1. Tạo list rỗng.
2. Duyệt sách và thêm tên vào list khi số tồn kho dương.

## Lời giải mẫu

```python
def in_stock_titles(books):
    result = []
    for b in books:
        if b["stock"] > 0:
            result.append(b["title"])
    return result
```

## Lỗi thường gặp

- xóa phần tử khi đang duyệt chính list đó: cuốn đứng ngay sau cuốn bị xóa bị bỏ qua
- giữ stock >= 0, tức là mọi cuốn

## Tự làm lại

Đóng tab này, tự viết lại hàm `in_stock_titles` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
