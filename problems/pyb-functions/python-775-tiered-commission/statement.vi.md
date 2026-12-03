# Hoa hồng lũy tiến

> Chủ đề: **Hàm** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Hoa hồng tính lũy tiến như thuế thu nhập: mỗi mức chỉ áp cho phần doanh số nằm trong bậc đó.

## Hàm cần viết

```python
def tiered_commissions(sales):
    ...
```

## Đối số

- **`sales`**: list các giá trị (int): doanh số tháng của một nhân viên (VND)

## Yêu cầu

- 3% cho 50.000.000 đ đầu tiên.
- 5% cho phần từ 50.000.000 đến 100.000.000 đ.
- 7% cho phần trên 100.000.000 đ.
- Làm tròn hoa hồng của từng người về 0 chữ số.

## Giá trị trả về

List các số nguyên.

## Ví dụ (Test case 1)

```python
sales = [50000000, 117000000, 113000000, 149000000, 90000000]

>>> tiered_commissions(sales)
[1500000, 5190000, 4910000, 7430000, 3500000]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
