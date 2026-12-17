# Tách dòng sản phẩm của đơn hàng

> Chủ đề: **Comprehension & cách lặp kiểu Python** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Shop xuất các món của mỗi đơn trong một ô chữ. Phân tích cần mỗi món một dòng.

## Hàm cần viết

```python
def order_lines(orders):
    ...
```

## Đối số

- **`orders`**: list các dict, mỗi dòng một dict:
    - `order_id` (str): mã đơn
    - `items` (str): các món dạng 'SKU:sl;SKU:sl'

## Yêu cầu

- Với `'O001'` và `'EB1:2;CH2:1'` tạo `('O001', 'EB1', 2)` và `('O001', 'CH2', 1)`.
- Số lượng là int; giữ thứ tự đơn và món.
- Thử dùng comprehension lồng nhau.

## Giá trị trả về

List các tuple `(mã_đơn, sku, số_lượng)`.

## Ví dụ (Test case 1)

```python
orders = [{'order_id': 'O001', 'items': 'SP5:2;PB4:1'},
 {'order_id': 'O002', 'items': 'PB4:3'},
 {'order_id': 'O003', 'items': 'CH2:2'}]

>>> order_lines(orders)
[('O001', 'SP5', 2), ('O001', 'PB4', 1), ('O002', 'PB4', 3), ('O003', 'CH2', 2)]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
