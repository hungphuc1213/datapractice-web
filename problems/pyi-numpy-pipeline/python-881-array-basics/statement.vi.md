# Cơ bản về mảng NumPy

> Chủ đề: **NumPy & một pipeline dữ liệu nhỏ** · Độ khó: **dễ** · Dạng bài: **Điền vào chỗ trống** · Ngôn ngữ: **Python**

## Đề bài

Cảm biến tủ lạnh gửi số đo dạng mảng NumPy. Hãy tóm tắt bằng các phương thức của mảng.

Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.

## Hàm cần viết

```python
def temp_stats(temps):
    ...
```

## Đối số

- **`temps`**: mảng NumPy (float): nhiệt độ đo được (°C)

## Yêu cầu

- Trả về `(số_lượng, trung_bình, nhỏ_nhất, lớn_nhất)` với trung bình làm tròn 2 chữ số.
- Dùng `.size`, `.mean()`, `.min()`, `.max()`.

## Giá trị trả về

Một tuple.

## Ví dụ (Test case 1)

```python
temps = np.array([3.9, 8.7, 9.3, 5.3, 2.2, 5.4, 5.1, 3.1, 8.4, 7.2, 1.9, 6.9, 1.9,
       4. , 3. , 3.4, 5. , 4. , 4.3, 7.9, 4.3, 5.9, 1.6, 5.4])

>>> temp_stats(temps)
(24, 4.92, 1.6, 9.3)
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
