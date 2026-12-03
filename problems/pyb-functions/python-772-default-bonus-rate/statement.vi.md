# Tỷ lệ thưởng mặc định

> Chủ đề: **Hàm** · Độ khó: **dễ** · Dạng bài: **Điền vào chỗ trống** · Ngôn ngữ: **Python**

## Đề bài

Hầu hết các tháng tỷ lệ thưởng là 2%, nên hàm không nên bắt buộc truyền tỷ lệ.

Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.

## Hàm cần viết

```python
def bonuses(sales):
    ...
```

## Đối số

- **`sales`**: list các giá trị (int): doanh số tháng của một nhân viên (VND)

## Yêu cầu

- Đặt giá trị mặc định 0.02 cho tham số `rate`.
- Trả về từng khoản thưởng = sales × rate, làm tròn 0 chữ số.
- Bài chấm gọi `bonuses(sales)` mà không truyền rate.

## Giá trị trả về

List các số nguyên.

## Ví dụ (Test case 1)

```python
sales = [103800000, 117800000, 95200000, 52500000, 105200000]

>>> bonuses(sales)
[2076000, 2356000, 1904000, 1050000, 2104000]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
