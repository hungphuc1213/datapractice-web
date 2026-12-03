# Chọn voucher có lợi nhất

> Chủ đề: **Điều kiện & logic** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Khi thanh toán, hệ thống áp đúng một voucher giúp khách tiết kiệm nhiều nhất.

## Hàm cần viết

```python
def best_vouchers(orders):
    ...
```

## Đối số

- **`orders`**: list các dict, mỗi dòng một dict:
    - `total` (int): tổng đơn (VND)
    - `is_new` (bool): đơn đầu tiên của khách
    - `items` (int): số món

## Yêu cầu

- `NEW50`: giảm 50.000 đ cho khách mới có đơn từ 200.000 đ.
- `BIG10`: giảm 10% cho đơn từ 1.000.000 đ, tối đa 150.000 đ.
- `MULTI`: giảm 30.000 đ cho đơn từ 5 món.
- Chọn mức giảm lớn nhất; nếu bằng nhau giữ voucher đứng trước theo thứ tự NEW50, BIG10, MULTI.
- Không voucher nào áp dụng → `(None, 0)`.

## Giá trị trả về

List các tuple `(mã_voucher, số_tiền_giảm)`.

## Ví dụ (Test case 1)

```python
orders = [{'total': 2000000, 'is_new': False, 'items': 6},
 {'total': 150000, 'is_new': True, 'items': 2},
 {'total': 890000, 'is_new': True, 'items': 5},
 {'total': 520000, 'is_new': False, 'items': 2}, ...]  # 4 trên tổng 6

>>> best_vouchers(orders)
[('BIG10', 150000), (None, 0), ('NEW50', 50000), (None, 0), ('MULTI', 30000), ('BIG10', 131000)]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
