# Xử lý số đo bị thiếu (NaN)

> Chủ đề: **NumPy & một pipeline dữ liệu nhỏ** · Độ khó: **trung bình** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

Khi cảm biến mất kết nối, số đo bị thiếu (NaN). Bản tóm tắt giờ hiện `nan` ở mọi nơi.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def nan_summary(temps):
    ...
```

## Đối số

- **`temps`**: mảng NumPy (float): nhiệt độ (°C), trống khi cảm biến mất kết nối

## Yêu cầu

- Trả về `{'missing': n, 'mean': x, 'max': y}` bỏ qua NaN; trung bình làm tròn 2 chữ số.
- Sửa code mẫu bằng `np.isnan`, `np.nanmean`, `np.nanmax`.

## Giá trị trả về

Một dict.

## Ví dụ (Test case 1)

```python
temps = np.array([3.9, 8.7, 9.3, 5.3, 2.2, 5.4, nan, 3.1, 8.4, nan, 1.9, 6.9, 1.9,
       4. , 3. , 3.4, 5. , 4. , 4.3, 7.9, nan, 5.9, 1.6, nan])

>>> nan_summary(temps)
{'missing': 4, 'mean': 4.8, 'max': 9.3}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
