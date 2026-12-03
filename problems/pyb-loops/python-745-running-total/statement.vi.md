# Doanh thu lũy kế

> Chủ đề: **Vòng lặp** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Dashboard hiển thị doanh thu lũy kế từ đầu tháng cho từng ngày.

## Hàm cần viết

```python
def running_total(sales):
    ...
```

## Đối số

- **`sales`**: list các giá trị (int): doanh thu một ngày (VND)

## Yêu cầu

- Phần tử thứ i của kết quả = tổng các ngày 1..i.
- Cùng độ dài với đầu vào.

## Giá trị trả về

List các số nguyên.

## Ví dụ (Test case 1)

```python
sales = [9800000, 14100000, 10900000, 13700000, ...]  # 4 trên tổng 8

>>> running_total(sales)
[9800000, 23900000, 34800000, 48500000, 57600000, 63300000, 68900000, 78400000]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
