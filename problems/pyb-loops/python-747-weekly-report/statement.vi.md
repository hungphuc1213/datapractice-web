# Báo cáo doanh số theo tuần

> Chủ đề: **Vòng lặp** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Doanh số bốn tuần: tạo một dòng tổng kết cho mỗi tuần.

## Hàm cần viết

```python
def weekly_report(sales, target):
    ...
```

## Đối số

- **`sales`**: list các giá trị (int): doanh thu của 28 ngày
- **`target`**: một giá trị (int): mục tiêu ngày (VND)

## Yêu cầu

- Tuần 1 = ngày 1-7, tuần 2 = ngày 8-14, v.v.
- Mỗi tuần: số `week`, tổng doanh thu `total`, `best_day` (số ngày 1-28 của ngày tốt nhất, ngày đầu tiên nếu bằng nhau) và `days_on_target` (số ngày doanh thu >= mục tiêu).
- Trả về các tuần theo thứ tự, dạng list các dict.

## Giá trị trả về

List 4 dict với các khóa `week`, `total`, `best_day`, `days_on_target`.

## Ví dụ (Test case 1)

```python
sales = [10300000, 14200000, 11300000, 13900000, ...]  # 4 trên tổng 28
target = 7800000

>>> weekly_report(sales, target)
[{'week': 1, 'total': 72200000, 'best_day': 2, 'days_on_target': 5},
 {'week': 2, 'total': 58600000, 'best_day': 9, 'days_on_target': 3},
 {'week': 3, 'total': 76800000, 'best_day': 20, 'days_on_target': 5},
 {'week': 4, 'total': 72400000, 'best_day': 27, 'days_on_target': 4}]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
