# Doanh thu theo nhóm hàng

> Chủ đề: **Dictionary & set** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Quản lý cửa hàng xem nhóm hàng nào mang lại doanh thu.

## Hàm cần viết

```python
def revenue_by_category(orders):
    ...
```

## Đối số

- **`orders`**: list các dict, mỗi dòng một dict:
    - `category` (str): nhóm hàng
    - `qty` (int): số lượng
    - `price` (int): đơn giá (VND)

## Yêu cầu

- Doanh thu một dòng = qty × price.
- Trả về `{nhóm hàng: tổng doanh thu}`, các nhóm theo thứ tự xuất hiện đầu tiên.

## Giá trị trả về

Một dict.

## Ví dụ (Test case 1)

```python
orders = [{'category': 'household', 'qty': 5, 'price': 112000},
 {'category': 'grocery', 'qty': 3, 'price': 44000},
 {'category': 'grocery', 'qty': 3, 'price': 99000},
 {'category': 'dairy', 'qty': 1, 'price': 94000}, ...]  # 4 trên tổng 9

>>> revenue_by_category(orders)
{'household': 560000, 'grocery': 1900000, 'dairy': 370000, 'drinks': 290000}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
