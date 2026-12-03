# Tổng doanh số các ngày

> Chủ đề: **Vòng lặp** · Độ khó: **dễ** · Dạng bài: **Điền vào chỗ trống** · Ngôn ngữ: **Python**

## Đề bài

Quản lý TeaTime muốn tính tổng doanh thu của giai đoạn bằng vòng lặp.

Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.

## Hàm cần viết

```python
def total_sales(sales):
    ...
```

## Đối số

- **`sales`**: list các giá trị (int): doanh thu một ngày (VND)

## Yêu cầu

- Khởi tạo biến tổng bằng 0 **trước** vòng lặp.
- Cộng từng ngày trong vòng lặp.
- Gợi ý: bài này để luyện vòng lặp; dùng `sum()` cho cùng kết quả và cũng được chấm đúng.

## Giá trị trả về

Một số `int`: tổng doanh thu.

## Ví dụ (Test case 1)

```python
sales = [9800000, 14100000, 10900000, 13700000, ...]  # 4 trên tổng 8

>>> total_sales(sales)
78400000
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
