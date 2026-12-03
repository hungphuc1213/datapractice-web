# Xếp hạng nhân viên kinh doanh

> Chủ đề: **Hàm** · Độ khó: **khó** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Bảng xếp hạng xếp theo tỷ lệ đạt KPI, không theo doanh số tuyệt đối.

## Hàm cần viết

```python
def rank_reps(reps):
    ...
```

## Đối số

- **`reps`**: list các dict, mỗi dòng một dict:
    - `name` (str): nhân viên
    - `actual` (int): doanh số tháng (VND)
    - `target` (int): mục tiêu tháng (VND)

## Yêu cầu

- Tỷ lệ đạt = actual / target, làm tròn 3 chữ số.
- Sắp theo tỷ lệ giảm dần; bằng nhau → tên A→Z.
- Trả về các tuple `(tên, tỷ_lệ)`.

## Giá trị trả về

List các tuple.

## Ví dụ (Test case 1)

```python
reps = [{'name': 'Chau', 'actual': 78000000, 'target': 100000000},
 {'name': 'Phat', 'actual': 78000000, 'target': 100000000},
 {'name': 'Ha', 'actual': 124000000, 'target': 68000000},
 {'name': 'Tam', 'actual': 177000000, 'target': 50000000}, ...]  # 4 trên tổng 6

>>> rank_reps(reps)
[('Tam', 3.54), ('Ha', 1.824), ('Lan', 1.193), ('Chau', 0.78), ('Phat', 0.78), ('Nhi', 0.605)]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
