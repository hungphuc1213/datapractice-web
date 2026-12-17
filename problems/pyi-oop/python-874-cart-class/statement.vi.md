# Tạo class giỏ hàng

> Chủ đề: **Class & đối tượng** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Cửa hàng NeoBank bán SIM, thẻ và token. Hãy viết class `Cart`.

## Hàm cần viết

```python
class Cart:
    def __init__(self): ...
    def add(self, sku, price, qty): ...
    def remove(self, sku, qty): ...
    def total(self): ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_cart(ops)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`ops`**: list các dict, mỗi dòng một dict:
    - `op` (str): 'add' hoặc 'remove'
    - `sku` (str): mã món
    - `price` (int): đơn giá
    - `qty` (int): số lượng

## Yêu cầu

- `Cart()` bắt đầu rỗng.
- `add(sku, price, qty)` thêm số lượng (cùng sku thì cộng dồn).
- `remove(sku, qty)` giảm số lượng; về 0 hoặc âm thì món biến mất; xóa sku không có thì không làm gì.
- `total()` trả về tổng price × qty.
- Bài chấm ghi `cart.total()` sau mỗi thao tác.

## Giá trị trả về

Kết quả bài chấm: list các tổng tiền.

## Ví dụ (Test case 1)

```python
ops = [{'op': 'remove', 'sku': 'CARD', 'price': 120000, 'qty': 2},
 {'op': 'add', 'sku': 'CASE', 'price': 80000, 'qty': 2},
 {'op': 'remove', 'sku': 'CARD', 'price': 120000, 'qty': 2},
 {'op': 'add', 'sku': 'SIM', 'price': 50000, 'qty': 2}, ...]  # 4 trên tổng 9

>>> run_cart(ops)
[0, 160000, 160000, 260000, 210000, 50000, 410000, 560000, 920000]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
