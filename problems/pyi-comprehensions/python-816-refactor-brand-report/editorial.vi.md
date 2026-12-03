## Hướng làm

1. Lọc một lần vào `good`.
2. Set comprehension cho danh sách thương hiệu; dict comprehension tạo kết quả.

## Lời giải mẫu

```python
def brand_report(products):
    good = [p for p in products if p["rating"] >= 4.0]
    brands = sorted({p["brand"] for p in good})
    return {b: round(sum(p["price"] for p in good if p["brand"] == b) / sum(1 for p in good if p["brand"] == b))
            for b in brands}
```

## Lỗi thường gặp

- lấy trung bình mọi sản phẩm, không chỉ sản phẩm từ 4.0
- dùng > 4.0 thay vì >= 4.0

## Tự làm lại

Đóng tab này, tự viết lại hàm `brand_report` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
