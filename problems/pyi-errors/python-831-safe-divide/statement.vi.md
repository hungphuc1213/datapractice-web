# Phép chia an toàn

> Chủ đề: **Lỗi & kiểm tra dữ liệu** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Tỷ lệ thành công theo từng merchant. Merchant mới chưa có lượt thanh toán nào.

## Hàm cần viết

```python
def success_rates(pairs):
    ...
```

## Đối số

- **`pairs`**: list các dict, mỗi dòng một dict:
    - `success` (int): giao dịch thành công
    - `total` (int): tổng số lần thanh toán

## Yêu cầu

- Tỷ lệ = success / total, làm tròn 4 chữ số.
- total = 0 → `None` (bắt `ZeroDivisionError` hoặc kiểm tra trước).

## Giá trị trả về

List các số thực / None.

## Ví dụ (Test case 1)

```python
pairs = [{'success': 469, 'total': 849},
 {'success': 15, 'total': 0},
 {'success': 424, 'total': 208},
 {'success': 183, 'total': 503}, ...]  # 4 trên tổng 6

>>> success_rates(pairs)
[0.5524, None, 2.0385, 0.3638, 1.6081, 0.3447]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
