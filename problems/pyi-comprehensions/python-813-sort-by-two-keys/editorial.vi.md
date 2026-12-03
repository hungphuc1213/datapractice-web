## Hướng làm

1. Khóa trả về tuple sẽ sắp theo nhiều tiêu chí lần lượt.
2. Đặt dấu trừ trước số muốn sắp giảm dần.

## Lời giải mẫu

```python
def ranked_names(products):
    ordered = sorted(products, key=lambda p: (-p["rating"], p["price"]))
    return [p["name"] for p in ordered]
```

## Lỗi thường gặp

- reverse=True trên (rating, price): khi bằng điểm sản phẩm đắt đứng trước
- chỉ sắp theo điểm

## Tự làm lại

Đóng tab này, tự viết lại hàm `ranked_names` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
