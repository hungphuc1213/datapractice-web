## Hướng làm

1. Chuyển từng đánh giá về chữ thường.
2. `.count(keyword)` đếm số lần trong một đánh giá.
3. Cộng dồn lại.

## Lời giải mẫu

```python
def count_keyword(reviews, keyword):
    total = 0
    for r in reviews:
        total += r.lower().count(keyword)
    return total
```

## Lỗi thường gặp

- chỉ đếm cách viết thường (bỏ sót FreeShip, FREESHIP)
- đếm số đánh giá có từ khóa, không phải số lần xuất hiện

## Tự làm lại

Đóng tab này, tự viết lại hàm `count_keyword` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
