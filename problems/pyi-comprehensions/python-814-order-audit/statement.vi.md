# Kiểm tra đơn hàng với any / all

> Chủ đề: **Comprehension & cách lặp kiểu Python** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Kiểm tra cuối ngày trả lời ba câu hỏi về đơn hàng hôm nay.

## Hàm cần viết

```python
def audit(orders):
    ...
```

## Đối số

- **`orders`**: list các dict, mỗi dòng một dict:
    - `order_id` (str): mã đơn
    - `paid` (bool): đã thanh toán
    - `shipped` (bool): đã giao cho vận chuyển

## Yêu cầu

- `all_paid`: mọi đơn đã thanh toán (`all`).
- `any_unshipped`: có ít nhất một đơn chưa giao (`any`).
- `paid_not_shipped`: mã các đơn đã thanh toán nhưng chưa giao, theo thứ tự.
- Trả về dict với ba khóa theo đúng thứ tự.

## Giá trị trả về

Một dict `{'all_paid': bool, 'any_unshipped': bool, 'paid_not_shipped': [mã]}`.

## Ví dụ (Test case 1)

```python
orders = [{'order_id': 'O0001', 'paid': True, 'shipped': True},
 {'order_id': 'O0002', 'paid': True, 'shipped': True},
 {'order_id': 'O0003', 'paid': True, 'shipped': True},
 {'order_id': 'O0004', 'paid': True, 'shipped': True}, ...]  # 4 trên tổng 8

>>> audit(orders)
{'all_paid': False, 'any_unshipped': True, 'paid_not_shipped': []}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
