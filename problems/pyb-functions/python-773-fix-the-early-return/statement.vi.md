# Sửa lỗi return quá sớm

> Chủ đề: **Hàm** · Độ khó: **dễ** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

Tổng doanh số của nhóm thấp bất thường: hàm có vẻ chỉ tính một người.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def team_sales(reps):
    ...
```

## Đối số

- **`reps`**: list các dict, mỗi dòng một dict:
    - `name` (str): nhân viên
    - `actual` (int): doanh số tháng (VND)
    - `target` (int): mục tiêu tháng (VND)

## Yêu cầu

- Trả về tổng `actual` của mọi nhân viên.
- Sửa thụt lề của dòng `return`.

## Giá trị trả về

Một số `int`.

## Ví dụ (Test case 1)

```python
reps = [{'name': 'Quynh', 'actual': 62000000, 'target': 79000000},
 {'name': 'My', 'actual': 78000000, 'target': 100000000},
 {'name': 'Lan', 'actual': 158000000, 'target': 76000000},
 {'name': 'Khoa', 'actual': 124000000, 'target': 68000000},
 {'name': 'Phat', 'actual': 177000000, 'target': 50000000}]

>>> team_sales(reps)
599000000
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
