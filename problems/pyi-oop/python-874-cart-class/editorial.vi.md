## Hướng làm

1. Giữ một dict `sku → (price, qty)` trong `self.items`.
2. Mỗi phương thức thay đổi hoặc đọc dict đó.

## Lời giải mẫu

```python
class Cart:
    def __init__(self):
        self.items = {}

    def add(self, sku, price, qty):
        current = self.items.get(sku, (price, 0))[1]
        self.items[sku] = (price, current + qty)

    def remove(self, sku, qty):
        if sku not in self.items:
            return
        price, current = self.items[sku]
        if current - qty <= 0:
            del self.items[sku]
        else:
            self.items[sku] = (price, current - qty)

    def total(self):
        return sum(price * qty for price, qty in self.items.values())
```

## Lỗi thường gặp

- add() thay thế số lượng thay vì cộng dồn
- remove() xóa luôn món bất kể số lượng

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_cart` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
