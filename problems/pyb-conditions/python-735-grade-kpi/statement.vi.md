# Xếp loại mức đạt KPI

> Chủ đề: **Điều kiện & logic** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Quản lý cửa hàng được xếp loại theo mức đạt KPI.

## Hàm cần viết

```python
def kpi_grades(attainments):
    ...
```

## Đối số

- **`attainments`**: list các giá trị (float): thực tế / mục tiêu, ví dụ 0.93

## Yêu cầu

- A từ 1.0 (100%), B từ 0.9, C từ 0.75, D dưới 0.75.
- Giá trị đúng ngưỡng thuộc hạng cao hơn (0.9 là B).

## Giá trị trả về

List các chữ 'A'-'D'.

## Ví dụ (Test case 1)

```python
attainments = [0.653, 0.9, 0.923, 0.75, ...]  # 4 trên tổng 6

>>> kpi_grades(attainments)
['D', 'B', 'B', 'C', 'A', 'D']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
