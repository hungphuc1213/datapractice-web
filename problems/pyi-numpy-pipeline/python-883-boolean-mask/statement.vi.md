# Lọc dữ liệu bằng boolean mask

> Chủ đề: **NumPy & một pipeline dữ liệu nhỏ** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Vắc-xin và thực phẩm tươi phải giữ trong khoảng 2 °C đến 8 °C.

## Hàm cần viết

```python
def out_of_range(temps):
    ...
```

## Đối số

- **`temps`**: mảng NumPy (float): nhiệt độ đo được (°C)

## Yêu cầu

- Số đo < 2 hoặc > 8 là ngoài khoảng (2 và 8 vẫn được).
- Trả về `(số_lần_ngoài, phần_trăm_ngoài)` với phần trăm làm tròn 1 chữ số.
- Dùng mặt nạ boolean: `(temps < 2) | (temps > 8)`.

## Giá trị trả về

Một tuple `(int, float)`.

## Ví dụ (Test case 1)

```python
temps = np.array([4.7, 2.6, 7.7, 1.7, 4.2, 5.2, 3.5, 4.3, 6.4, 5.2, 9.7, 4.6, 4.9,
       7.6, 7.3, 8. , 4.4, 6.4, 2.7, 4.4, 3.7, 5.9, 7.6, 4.6, 4.8, 7.1,
       3.6, 7.9, 1. , 4.5, 5.1, 4.6, 4.1, 3.1, 0.9, 3.1, 6.1, 6. ])

>>> out_of_range(temps)
(4, 10.5)
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
