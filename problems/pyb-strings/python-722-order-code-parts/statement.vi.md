# Tách mã đơn hàng

> Chủ đề: **Làm việc với chuỗi** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Mỗi mã đơn có ba phần ngăn cách bởi `-`: thành phố, số đơn và kho.

## Hàm cần viết

```python
def code_parts(codes):
    ...
```

## Đối số

- **`codes`**: list các giá trị (str): mã đơn dạng 'HCM-00123-B' (thành phố, số, kho)

## Yêu cầu

- Với mỗi mã trả về tuple `(thành_phố, số_đơn, kho)`.
- Số đơn phải là `int` (`'00123'` → `123`).

## Giá trị trả về

List các tuple `(str, int, str)`, mỗi mã một tuple.

## Ví dụ (Test case 1)

```python
codes = ['CT-82022-A', 'DN-18769-C', 'HP-18013-A', 'DN-20109-B', ...]  # 4 trên tổng 8

>>> code_parts(codes)
[('CT', 82022, 'A'),
 ('DN', 18769, 'C'),
 ('HP', 18013, 'A'),
 ('DN', 20109, 'B'),
 ('CT', 9657, 'A'),
 ('CT', 15221, 'A'),
 ('HCM', 95127, 'A'),
 ('HP', 98411, 'B')]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
