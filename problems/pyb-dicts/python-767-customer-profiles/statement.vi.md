# Tạo hồ sơ khách hàng

> Chủ đề: **Dictionary & set** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Bộ phận CRM cần hồ sơ ngắn cho từng khách.

## Hàm cần viết

```python
def customer_profiles(orders):
    ...
```

## Đối số

- **`orders`**: list các dict, mỗi dòng một dict:
    - `customer` (str): mã khách
    - `category` (str): nhóm hàng đã mua
    - `amount` (int): giá trị đơn (VND)

## Yêu cầu

- Mỗi khách: `orders` (số đơn), `total` (tổng giá trị) và `top_category` (nhóm hàng chi nhiều tiền nhất; nếu bằng nhau, nhóm xuất hiện trước theo thứ tự dữ liệu).
- Khách sắp theo mã.

## Giá trị trả về

Một dict `{khách: {'orders': int, 'total': int, 'top_category': str}}`.

## Ví dụ (Test case 1)

```python
orders = [{'customer': 'C05', 'category': 'grocery', 'amount': 315000},
 {'customer': 'C02', 'category': 'household', 'amount': 518000},
 {'customer': 'C02', 'category': 'grocery', 'amount': 274000},
 {'customer': 'C02', 'category': 'drinks', 'amount': 386000}, ...]  # 4 trên tổng 14

>>> customer_profiles(orders)
{'C01': {'orders': 2, 'total': 538000, 'top_category': 'grocery'},
 'C02': {'orders': 5, 'total': 1918000, 'top_category': 'fresh'},
 'C03': {'orders': 2, 'total': 224000, 'top_category': 'household'},
 'C04': {'orders': 1, 'total': 414000, 'top_category': 'grocery'},
 'C05': {'orders': 1, 'total': 315000, 'top_category': 'grocery'},
 'C06': {'orders': 3, 'total': 1013000, 'top_category': 'drinks'}}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
