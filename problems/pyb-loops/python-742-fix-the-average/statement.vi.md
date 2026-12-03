# Sửa lỗi tính trung bình

> Chủ đề: **Vòng lặp** · Độ khó: **dễ** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

Doanh thu trung bình ngày đang bị cao hơn thực tế, và cửa hàng mới chưa có doanh thu làm code bị lỗi.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def average_sales(sales):
    ...
```

## Đối số

- **`sales`**: list các giá trị (int): doanh thu một ngày (VND)

## Yêu cầu

- Trung bình = tổng / số ngày, làm tròn 0 chữ số.
- Không có ngày nào (list rỗng) → trả về 0.

## Giá trị trả về

Một số `int`: giá trị trung bình.

## Ví dụ (Test case 1)

```python
sales = [9800000, 14100000, 10900000, 13700000]

>>> average_sales(sales)
12125000
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
