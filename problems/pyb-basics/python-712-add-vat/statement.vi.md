# Cộng thuế VAT 8%

> Chủ đề: **Python cơ bản: biến, kiểu dữ liệu & toán tử** · Độ khó: **dễ** · Dạng bài: **Điền vào chỗ trống** · Ngôn ngữ: **Python**

## Đề bài

Hóa đơn đang là số trước VAT. Hoàn thành hàm cộng 8% VAT và làm tròn đến đồng.

Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.

## Hàm cần viết

```python
def add_vat(amount):
    ...
```

## Đối số

- **`amount`**: một giá trị (int): hóa đơn trước VAT (VND)

## Yêu cầu

- Tiền sau VAT = amount × 1.08.
- Làm tròn **kết quả cuối** về 0 chữ số thập phân bằng `round()`.

## Giá trị trả về

Một số `int`: hóa đơn đã cộng VAT.

## Ví dụ (Test case 1)

```python
amount = 404768

>>> add_vat(amount)
437149
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
