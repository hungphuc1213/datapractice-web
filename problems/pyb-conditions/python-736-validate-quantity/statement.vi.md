# Kiểm tra số lượng hợp lệ

> Chủ đề: **Điều kiện & logic** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Trước khi lưu đơn, mọi số lượng phải được kiểm tra.

## Hàm cần viết

```python
def check_quantities(quantities):
    ...
```

## Đối số

- **`quantities`**: list các giá trị (int): số lượng nhập trong form đặt hàng (có thể trống)

## Yêu cầu

- Trống (`None`) → `'missing'`.
- 0 hoặc âm → `'invalid'`.
- Dương → `'ok'`.
- Cẩn thận: 0 không phải trống, mà là không hợp lệ.

## Giá trị trả về

List các nhãn.

## Ví dụ (Test case 1)

```python
quantities = [0, 10, 6, None, ...]  # 4 trên tổng 9

>>> check_quantities(quantities)
['invalid', 'ok', 'ok', 'missing', 'ok', 'invalid', 'invalid', 'ok', 'ok']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
