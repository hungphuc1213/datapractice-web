# Tổng hợp theo trục (axis)

> Chủ đề: **NumPy & một pipeline dữ liệu nhỏ** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Một ma trận: mỗi dòng là một kho, mỗi cột là một thời điểm đo.

## Hàm cần viết

```python
def warehouse_means(grid):
    ...
```

## Đối số

- **`grid`**: mảng NumPy 2 chiều:
    - `h0` (float): số đo lúc 0 giờ
    - `h4` (float): số đo lúc 4 giờ
    - `h8` (float): số đo lúc 8 giờ
    - `h12` (float): số đo lúc 12 giờ
    - `h16` (float): số đo lúc 16 giờ
    - `h20` (float): số đo lúc 20 giờ

## Yêu cầu

- Trả về `{'by_warehouse': [...], 'by_hour': [...]}`: trung bình mỗi dòng và mỗi cột, làm tròn 2 chữ số.
- Dùng `.mean(axis=...)`.

## Giá trị trả về

Một dict gồm hai list.

## Ví dụ (Test case 1)

```python
grid = np.array([[4.3, 7.5, 8. , 5.2, 3.1, 5.3],
       [5.7, 4.3, 7.9, 7.1, 3.5, 6.9],
       [4.1, 5.5, 4.9, 5.1, 6.2, 5.5],
       [6.3, 8.8, 6.3, 7.4, 4.5, 7.1]])

>>> warehouse_means(grid)
{'by_warehouse': [5.57, 5.9, 5.22, 6.73], 'by_hour': [5.1, 6.52, 6.78, 6.2, 4.32, 6.2]}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
