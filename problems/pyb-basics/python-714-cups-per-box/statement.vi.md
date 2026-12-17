# Số hộp đựng ly cần cho một đơn

> Chủ đề: **Python cơ bản: biến, kiểu dữ liệu & toán tử** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Một công ty đặt nhiều ly nước. Nhân viên xếp vào các hộp đựng cùng cỡ.

## Hàm cần viết

```python
def pack_cups(cups, box_size):
    ...
```

## Đối số

- **`cups`**: một giá trị (int): số ly của một đơn lớn
- **`box_size`**: một giá trị (int): số ly vừa một hộp

## Yêu cầu

- Trả về số hộp **đầy** và số ly còn lẻ.
- Dùng `//` (chia lấy phần nguyên) và `%` (chia lấy dư).

## Giá trị trả về

Một tuple `(số_hộp_đầy, số_ly_lẻ)`, hai số nguyên.

## Ví dụ (Test case 1)

```python
cups = 114
box_size = 4

>>> pack_cups(cups, box_size)
(28, 2)
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
