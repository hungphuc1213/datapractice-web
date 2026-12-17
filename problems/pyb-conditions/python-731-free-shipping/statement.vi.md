# Kiểm tra điều kiện miễn phí ship

> Chủ đề: **Điều kiện & logic** · Độ khó: **dễ** · Dạng bài: **Điền vào chỗ trống** · Ngôn ngữ: **Python**

## Đề bài

FreshCart miễn phí giao hàng khi đơn **từ 300.000 đ trở lên**; còn lại phí giao là 30.000 đ.

Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.

## Hàm cần viết

```python
def shipping_fees(order_values):
    ...
```

## Đối số

- **`order_values`**: list các giá trị (int): giá trị đơn (VND)

## Yêu cầu

- Trả về phí giao của từng đơn, đúng thứ tự.
- Đơn đúng 300.000 đ được miễn phí.

## Giá trị trả về

List các số nguyên (0 hoặc 30000).

## Ví dụ (Test case 1)

```python
order_values = [340000, 300000, 380000, 500000, ...]  # 4 trên tổng 6

>>> shipping_fees(order_values)
[0, 0, 0, 0, 0, 30000]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
