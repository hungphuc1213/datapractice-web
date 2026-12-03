## Hướng làm

1. Mỗi sản phẩm là một dict: đọc `p['category']`, `p['size']`, `p['color']`.
2. Cắt `[:3]`, nối bằng f-string rồi `.upper()`.

## Lời giải mẫu

```python
def build_skus(products):
    skus = []
    for p in products:
        sku = f"{p['category'][:3]}-{p['size']}-{p['color'][:3]}"
        skus.append(sku.upper())
    return skus
```

## Lỗi thường gặp

- quên .upper(): 'shi-m-bla'
- nối các phần mà không có '-'

## Tự làm lại

Đóng tab này, tự viết lại hàm `build_skus` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
