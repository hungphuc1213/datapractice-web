# Khoảng giá (min-max)

> Chủ đề: **List & tuple** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Tóm tắt khoảng giá của một nhóm sách.

## Hàm cần viết

```python
def price_range(prices):
    ...
```

## Đối số

- **`prices`**: list các giá trị (int): giá một cuốn sách (VND)

## Yêu cầu

- Trả về giá thấp nhất, giá cao nhất và chênh lệch giữa hai giá đó.

## Giá trị trả về

Một tuple `(min, max, max - min)`.

## Ví dụ (Test case 1)

```python
prices = [288000, 433000, 325000, 419000, ...]  # 4 trên tổng 7

>>> price_range(prices)
(148000, 433000, 285000)
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
