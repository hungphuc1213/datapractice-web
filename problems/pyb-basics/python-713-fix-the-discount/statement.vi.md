# Sửa lỗi tính giảm giá

> Chủ đề: **Python cơ bản: biến, kiểu dữ liệu & toán tử** · Độ khó: **dễ** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

Khách thân thiết được giảm `pct` phần trăm trên giá niêm yết, nhưng code trả về các con số lạ.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def price_after_discount(price, pct):
    ...
```

## Đối số

- **`price`**: một giá trị (int): giá niêm yết (VND)
- **`pct`**: một giá trị (int): phần trăm giảm, ví dụ 15

## Yêu cầu

- Giá sau giảm = price × (1 − pct / 100).
- Làm tròn đến đồng bằng `round()`.

## Giá trị trả về

Một số `int`: giá sau giảm.

## Ví dụ (Test case 1)

```python
price = 113000
pct = 20

>>> price_after_discount(price, pct)
90400
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
