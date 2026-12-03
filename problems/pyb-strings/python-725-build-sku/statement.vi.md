# Tạo mã SKU

> Chủ đề: **Làm việc với chuỗi** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Kho cần một mã ngắn cho mỗi biến thể sản phẩm.

## Hàm cần viết

```python
def build_skus(products):
    ...
```

## Đối số

- **`products`**: list các dict, mỗi dòng một dict:
    - `category` (str): tên nhóm hàng, chữ thường
    - `size` (str): cỡ: s, m, l, xl
    - `color` (str): tên màu

## Yêu cầu

- SKU = 3 chữ đầu của nhóm hàng + `-` + cỡ + `-` + 3 chữ đầu của màu.
- Tất cả viết hoa: `('shirt', 'm', 'black')` → `'SHI-M-BLA'`.

## Giá trị trả về

List các mã SKU.

## Ví dụ (Test case 1)

```python
products = [{'category': 'dress', 'size': 'xl', 'color': 'beige'},
 {'category': 'skirt', 'size': 'm', 'color': 'white'},
 {'category': 'trousers', 'size': 'l', 'color': 'beige'},
 {'category': 'trousers', 'size': 's', 'color': 'navy'}]

>>> build_skus(products)
['DRE-XL-BEI', 'SKI-M-WHI', 'TRO-L-BEI', 'TRO-S-NAV']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
