# Chuyển số tiền dạng text sang số

> Chủ đề: **Lỗi & kiểm tra dữ liệu** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Đối tác gửi số tiền theo nhiều định dạng: `'1.250.000đ'`, `'250,000 VND'`, `' 99,000.00 '`, `'N/A'`.

## Hàm cần viết

```python
def parse_amounts(texts):
    ...
```

## Đối số

- **`texts`**: list các giá trị (str): số tiền do người dùng / đối tác nhập

## Yêu cầu

- Bỏ khoảng trắng, `đ`, `VND`, phần `.00` ở cuối và dấu phân cách hàng nghìn `.` / `,`.
- Trả về int, hoặc `None` khi chuỗi không phải số (bắt `ValueError`).

## Giá trị trả về

List int / None.

## Ví dụ (Test case 1)

```python
texts = ['1.250.000đ', '5.084.000đ', 'N/A', '771000', ...]  # 4 trên tổng 10

>>> parse_amounts(texts)
[1250000, 5084000, None, 771000, 2018000, 6304000, 994000, 1530000, ...]  # 10 phần tử
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
