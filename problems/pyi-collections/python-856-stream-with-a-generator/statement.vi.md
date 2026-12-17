# Xử lý dữ liệu dạng luồng bằng generator

> Chủ đề: **Module collections** · Độ khó: **khó** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Log quá lớn để nạp một lần. Hãy viết **generator** `batches(values, size)` lần lượt yield các list liên tiếp tối đa `size` giá trị.

## Hàm cần viết

```python
def batches(values, size):
    ...
    yield batch
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_batches(values, size)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`values`**: list các giá trị (int): số phút xem của một phiên
- **`size`**: một giá trị (int): kích thước lô

## Yêu cầu

- `list(batches([1, 2, 3, 4, 5], 2))` → `[[1, 2], [3, 4], [5]]`.
- Dùng `yield` (bắt buộc).
- Bài chấm đọc generator của bạn và ghi `(số_phần_tử, tổng)` cho mỗi lô.

## Giá trị trả về

Kết quả bài chấm: list các tuple `(len, sum)`.

## Ví dụ (Test case 1)

```python
values = [63, 102, 73, 99, ...]  # 4 trên tổng 26
size = 10

>>> run_batches(values, size)
[(10, 606), (10, 543), (6, 406)]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
