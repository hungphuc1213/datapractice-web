# Hoa hồng bán hàng

> Chủ đề: **Hàm** · Độ khó: **dễ** · Dạng bài: **Điền vào chỗ trống** · Ngôn ngữ: **Python**

## Đề bài

Mỗi nhân viên kinh doanh của CloudDesk được 5% doanh số tháng.

Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.

## Hàm cần viết

```python
def commissions(sales):
    ...
```

## Đối số

- **`sales`**: list các giá trị (int): doanh số tháng của một nhân viên (VND)

## Yêu cầu

- Hoàn thành hàm phụ `commission(amount)` để **trả về** 5% số tiền, làm tròn 0 chữ số.
- `commissions(sales)` đã gọi hàm đó cho từng nhân viên.

## Giá trị trả về

List các số nguyên.

## Ví dụ (Test case 1)

```python
sales = [103800000, 117800000, 95200000, 52500000, 105200000]

>>> commissions(sales)
[5190000, 5890000, 4760000, 2625000, 5260000]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
