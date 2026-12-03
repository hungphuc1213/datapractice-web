# Gắn nhãn bằng np.where

> Chủ đề: **NumPy & một pipeline dữ liệu nhỏ** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Dashboard tô màu cho từng số đo.

## Hàm cần viết

```python
def temp_labels(temps):
    ...
```

## Đối số

- **`temps`**: mảng NumPy (float): nhiệt độ đo được (°C)

## Yêu cầu

- `'alert'` dưới 0 hoặc trên 10, `'warning'` ngoài 2-8 (nhưng không phải alert), còn lại `'ok'`.
- Dùng `np.where` lồng nhau (hoặc `np.select`); trả về list.

## Giá trị trả về

List các nhãn.

## Ví dụ (Test case 1)

```python
temps = np.array([ 1.4,  7.9,  5.2,  2.4,  7.5,  7.2,  1.8,  7.4,  3.7,  2.8,  6.6,
        3.4,  1.8,  3.7,  4. ,  4.9,  3.2,  5.4,  5.7,  4.9,  4.9, -0.7,
        5.4,  2.7,  1.4,  4.6,  1.2,  5.3,  8.9,  7.5,  4.2,  2. ])

>>> temp_labels(temps)
['warning', 'ok', 'ok', 'ok', 'ok', 'ok', 'warning', 'ok', ...]  # 32 phần tử
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
