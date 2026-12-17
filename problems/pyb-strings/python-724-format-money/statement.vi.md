# Định dạng số tiền

> Chủ đề: **Làm việc với chuỗi** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Hóa đơn hiển thị số tiền với dấu phẩy mỗi ba chữ số và đơn vị `đ`.

## Hàm cần viết

```python
def format_vnd(amounts):
    ...
```

## Đối số

- **`amounts`**: list các giá trị (int): số tiền (đồng)

## Yêu cầu

- `1250000` → `'1,250,000 đ'`.
- Dùng f-string với định dạng `{x:,}`.

## Giá trị trả về

List các chuỗi đã định dạng.

## Ví dụ (Test case 1)

```python
amounts = [1121, 8180200, 2040500, 297400]

>>> format_vnd(amounts)
['1,121 đ', '8,180,200 đ', '2,040,500 đ', '297,400 đ']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
