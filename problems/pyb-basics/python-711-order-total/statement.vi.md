# Tổng tiền một đơn hàng

> Chủ đề: **Python cơ bản: biến, kiểu dữ liệu & toán tử** · Độ khó: **dễ** · Dạng bài: **Điền vào chỗ trống** · Ngôn ngữ: **Python**

## Đề bài

Quán cà phê BeanBox bán theo ly. Hoàn thành hàm trả về số tiền khách phải trả.

Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.

## Hàm cần viết

```python
def order_total(price, qty):
    ...
```

## Đối số

- **`price`**: một giá trị (int): giá một ly (VND)
- **`qty`**: một giá trị (int): số ly

## Yêu cầu

- Tổng tiền = giá × số lượng.
- Trả về số (int), không phải chuỗi.

## Giá trị trả về

Một số `int`: số tiền phải trả.

## Ví dụ (Test case 1)

```python
price = 33000
qty = 5

>>> order_total(price, qty)
165000
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
