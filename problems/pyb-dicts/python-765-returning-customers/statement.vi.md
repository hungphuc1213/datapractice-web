# Khách quay lại, khách mới và khách rời bỏ

> Chủ đề: **Dictionary & set** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

So sánh khách hàng của tháng 3 và tháng 4.

## Hàm cần viết

```python
def customer_flow(march, april):
    ...
```

## Đối số

- **`march`**: list các giá trị (str): khách mua trong tháng 3
- **`april`**: list các giá trị (str): khách mua trong tháng 4

## Yêu cầu

- `returning`: mua cả hai tháng.
- `new`: mua tháng 4 nhưng không mua tháng 3.
- `lost`: mua tháng 3 nhưng không mua tháng 4.
- Trả về ba số đếm trong một dict, các khóa theo đúng thứ tự.

## Giá trị trả về

Một dict `{'returning': int, 'new': int, 'lost': int}`.

## Ví dụ (Test case 1)

```python
march = ['C016', 'C012', 'C011', 'C027', ...]  # 4 trên tổng 9
april = ['C024', 'C022', 'C018', 'C006', ...]  # 4 trên tổng 8

>>> customer_flow(march, april)
{'returning': 3, 'new': 5, 'lost': 6}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
