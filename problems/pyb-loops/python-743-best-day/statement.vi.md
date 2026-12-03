# Ngày bán tốt nhất

> Chủ đề: **Vòng lặp** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Tìm ngày bán tốt nhất của giai đoạn, luyện tập vòng lặp.

## Hàm cần viết

```python
def best_day(sales):
    ...
```

## Đối số

- **`sales`**: list các giá trị (int): doanh thu ngày 1, 2, 3...

## Yêu cầu

- Ngày được đánh số từ 1.
- Nếu nhiều ngày cùng doanh thu cao nhất, trả về ngày **đầu tiên**.
- Gợi ý: hãy thử viết bằng vòng lặp trước; dùng `max()` và `.index()` cho cùng kết quả và cũng được chấm đúng.

## Giá trị trả về

Một tuple `(số_ngày, doanh_thu)`.

## Ví dụ (Test case 1)

```python
sales = [9800000, 14100000, 10900000, 13700000, ...]  # 4 trên tổng 9

>>> best_day(sales)
(2, 14100000)
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
