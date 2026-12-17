# Ngày đầu tiên dưới chỉ tiêu

> Chủ đề: **Vòng lặp** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Quản lý khu vực gọi cho cửa hàng ngay khi cửa hàng không đạt mục tiêu ngày.

## Hàm cần viết

```python
def first_below(sales, target):
    ...
```

## Đối số

- **`sales`**: list các giá trị (int): doanh thu ngày 1, 2, 3...
- **`target`**: một giá trị (int): mục tiêu doanh thu ngày (VND)

## Yêu cầu

- Trả về số thứ tự (từ 1) của ngày đầu tiên doanh thu dưới mục tiêu.
- Dừng vòng lặp ngay khi tìm thấy (`break` hoặc `return`).
- Không có ngày nào → `-1`.

## Giá trị trả về

Một số `int`: số ngày hoặc -1.

## Ví dụ (Test case 1)

```python
sales = [15500000, 13100000, 15300000, 11800000, ...]  # 4 trên tổng 11
target = 7200000

>>> first_below(sales, target)
7
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
