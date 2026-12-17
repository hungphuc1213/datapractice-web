# Tạo các dòng hóa đơn

> Chủ đề: **Làm việc với chuỗi** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Nội dung hóa đơn sẵn sàng để in cho một đơn hàng.

## Hàm cần viết

```python
def invoice_lines(items):
    ...
```

## Đối số

- **`items`**: list các dict, mỗi dòng một dict:
    - `name` (str): tên sản phẩm
    - `qty` (int): số lượng
    - `price` (int): đơn giá (VND)

## Yêu cầu

- Mỗi sản phẩm một dòng: `'<Tên> x<sl>: <thành tiền> đ'`, tên viết hoa chữ đầu mỗi từ, thành tiền = qty × price có dấu phẩy, ví dụ `'Linen Shirt x2: 780,000 đ'`.
- Dòng cuối `'TOTAL: <tổng> đ'` là tổng thành tiền.

## Giá trị trả về

List các chuỗi: các dòng sản phẩm, rồi dòng TOTAL.

## Ví dụ (Test case 1)

```python
items = [{'name': 'silk scarf', 'qty': 1, 'price': 250000},
 {'name': 'LEATHER BELT', 'qty': 2, 'price': 240000}]

>>> invoice_lines(items)
['Silk Scarf x1: 250,000 đ', 'Leather Belt x2: 480,000 đ', 'TOTAL: 730,000 đ']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
