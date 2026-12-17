# Đếm số khách hàng duy nhất

> Chủ đề: **Dictionary & set** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Nhiều hóa đơn thuộc cùng các khách quen. Hôm nay có bao nhiêu khách khác nhau?

## Hàm cần viết

```python
def unique_customers(customer_ids):
    ...
```

## Đối số

- **`customer_ids`**: list các giá trị (str): mã khách của một hóa đơn

## Yêu cầu

- Mỗi mã khách chỉ đếm một lần.
- Gợi ý: `set` chỉ giữ giá trị không trùng.

## Giá trị trả về

Một số `int`.

## Ví dụ (Test case 1)

```python
customer_ids = ['C014', 'C022', 'C016', 'C021', ...]  # 4 trên tổng 11

>>> unique_customers(customer_ids)
9
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
