## Hướng làm

1. Tạo các cặp (tên, doanh thu).
2. `sorted(..., key=lambda r: (-r[1], r[0]))` sắp doanh thu giảm dần, rồi theo tên.
3. `enumerate` cho thứ hạng.

## Lời giải mẫu

```python
def bestseller_board(books):
    rows = [(b["title"], b["sold"] * b["price"]) for b in books]
    rows = sorted(rows, key=lambda r: (-r[1], r[0]))
    return [(i + 1, title, revenue) for i, (title, revenue) in enumerate(rows[:5])]
```

## Lỗi thường gặp

- chỉ sắp theo doanh thu: sách bằng doanh thu giữ thứ tự đầu vào
- xếp hạng theo số cuốn bán thay vì doanh thu

## Tự làm lại

Đóng tab này, tự viết lại hàm `bestseller_board` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
