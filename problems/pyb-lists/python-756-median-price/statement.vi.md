# Giá trung vị

> Chủ đề: **List & tuple** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Giá trung vị không bị vài cuốn rất đắt kéo lên, khác với giá trung bình.

## Hàm cần viết

```python
def median_price(prices):
    ...
```

## Đối số

- **`prices`**: list các giá trị (int): giá một cuốn sách (VND)

## Yêu cầu

- Sắp xếp giá.
- Số lượng lẻ: giá trị ở giữa. Số lượng chẵn: trung bình của hai giá trị ở giữa.
- Gợi ý: hãy tự sắp xếp và lấy phần tử giữa của list để luyện tập; dùng `statistics.median` cũng cho kết quả đúng.

## Giá trị trả về

Một số (int hoặc float).

## Ví dụ (Test case 1)

```python
prices = [148000, 288000, 433000, 325000, ...]  # 4 trên tổng 6

>>> median_price(prices)
306500.0
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
