# Duyệt đơn hàng

> Chủ đề: **Điều kiện & logic** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Đơn được duyệt khi đã thanh toán **và** (còn hàng hoặc khách chấp nhận chờ hàng).

## Hàm cần viết

```python
def approve(orders):
    ...
```

## Đối số

- **`orders`**: list các dict, mỗi dòng một dict:
    - `paid` (bool): khách đã thanh toán
    - `in_stock` (bool): đủ hàng trong kho
    - `backorder_ok` (bool): khách chấp nhận chờ hàng về

## Yêu cầu

- Trả về `True` / `False` cho từng đơn.
- Chú ý dấu ngoặc: `and` được tính trước `or`.

## Giá trị trả về

List các giá trị bool.

## Ví dụ (Test case 1)

```python
orders = [{'paid': False, 'in_stock': False, 'backorder_ok': True},
 {'paid': True, 'in_stock': True, 'backorder_ok': False},
 {'paid': True, 'in_stock': True, 'backorder_ok': True},
 {'paid': True, 'in_stock': False, 'backorder_ok': False}, ...]  # 4 trên tổng 10

>>> approve(orders)
[False, True, True, False, True, True, True, False, ...]  # 10 phần tử
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
