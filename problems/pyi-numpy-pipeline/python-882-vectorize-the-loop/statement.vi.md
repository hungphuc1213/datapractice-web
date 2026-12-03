# Vector hóa vòng lặp

> Chủ đề: **NumPy & một pipeline dữ liệu nhỏ** · Độ khó: **dễ** · Dạng bài: **Viết lại cho gọn** · Ngôn ngữ: **Python**

## Đề bài

Code mẫu đổi từng số đo trong vòng lặp. NumPy làm được trên cả mảng cùng lúc.

## Hàm cần viết

```python
def to_fahrenheit(temps):
    ...
```

## Đối số

- **`temps`**: mảng NumPy (float): nhiệt độ đo được (°C)

## Yêu cầu

- °F = °C × 9 / 5 + 32, làm tròn 1 chữ số (`np.round`).
- Trả về list (`.tolist()`).
- Không được dùng vòng lặp `for` (và comprehension).

## Giá trị trả về

List các số thực.

## Ví dụ (Test case 1)

```python
temps = np.array([3.9, 8.7, 9.3, 5.3, 2.2, 5.4, 5.1, 3.1, 8.4, 7.2, 1.9, 6.9, 1.9,
       4. , 3. , 3.4, 5. , 4. , 4.3, 7.9, 4.3, 5.9, 1.6, 5.4])

>>> to_fahrenheit(temps)
[39.0, 47.7, 48.7, 41.5, 36.0, 41.7, 41.2, 37.6, ...]  # 24 phần tử
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
