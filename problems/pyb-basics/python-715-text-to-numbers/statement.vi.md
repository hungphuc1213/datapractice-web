# Chuyển số bị lưu dạng text

> Chủ đề: **Python cơ bản: biến, kiểu dữ liệu & toán tử** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

File xuất từ máy bán hàng lưu số dưới dạng chữ. Cộng số ly buổi sáng và buổi chiều.

## Hàm cần viết

```python
def add_text_numbers(a, b):
    ...
```

## Đối số

- **`a`**: một giá trị (str): số ly bán buổi sáng, dạng chữ, ví dụ '120'
- **`b`**: một giá trị (str): số ly bán buổi chiều, dạng chữ

## Yêu cầu

- Chuyển cả hai giá trị bằng `int()` trước khi cộng.
- Trả về một số.

## Giá trị trả về

Một số `int`: tổng số ly.

## Ví dụ (Test case 1)

```python
a = '191'
b = '474'

>>> add_text_numbers(a, b)
665
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
