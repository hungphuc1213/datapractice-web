# Tỷ lệ đạt KPI

> Chủ đề: **Hàm** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Viết một hàm phụ tính tỷ lệ đạt của một nhân viên, rồi dùng nó cho cả nhóm.

## Hàm cần viết

```python
def attainments(reps):
    ...
```

## Đối số

- **`reps`**: list các dict, mỗi dòng một dict:
    - `name` (str): nhân viên
    - `actual` (int): doanh số tháng (VND)
    - `target` (int): mục tiêu tháng (VND); 0 với người mới

## Yêu cầu

- Tỷ lệ đạt = actual / target, làm tròn 3 chữ số.
- Target bằng 0 (người mới) → `None` thay vì chia cho 0.
- Trả về dict `{tên: tỷ_lệ}` theo thứ tự đầu vào.

## Giá trị trả về

Một dict.

## Ví dụ (Test case 1)

```python
reps = [{'name': 'Quynh', 'actual': 62000000, 'target': 79000000},
 {'name': 'My', 'actual': 78000000, 'target': 100000000},
 {'name': 'Lan', 'actual': 158000000, 'target': 76000000},
 {'name': 'Khoa', 'actual': 124000000, 'target': 68000000},
 {'name': 'Quynhh', 'actual': 46000000, 'target': 0}]

>>> attainments(reps)
{'Quynh': 0.785, 'My': 0.78, 'Lan': 2.079, 'Khoa': 1.824, 'Quynhh': None}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
