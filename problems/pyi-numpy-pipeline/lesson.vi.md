# NumPy & một pipeline dữ liệu nhỏ

Mảng NumPy chứa nhiều số cùng kiểu và tính toán trên tất cả cùng lúc. pandas được xây trên NumPy, nên các ý tưởng ở đây (vector hóa, mặt nạ, NaN, trục) chính là những gì bạn sẽ dùng với DataFrame ở khóa sau.

## 1. Mảng

```python
import numpy as np

temps = np.array([4.2, 5.1, 9.3, 1.8])
temps.size, temps.mean(), temps.min(), temps.max()
```

Trong chủ đề này hàm của bạn nhận dữ liệu đã ở dạng mảng NumPy.

## 2. Vector hóa: không cần vòng lặp

![Vòng lặp và NumPy vector hóa](/lessons/pyi-numpy-pipeline/vectorization.svg)

```python
fahrenheit = temps * 9 / 5 + 32        # áp dụng cho mọi phần tử
np.round(fahrenheit, 1).tolist()
```

Code vector hóa ngắn hơn và thường nhanh hơn vòng lặp Python 10-100 lần.

## 3. Mặt nạ boolean

```python
mask = (temps < 2) | (temps > 8)   # mảng True / False
mask.sum()                          # bao nhiêu số đo ngoài khoảng
temps[mask]                         # chỉ các số đo đó
```

Dùng `|` (hoặc), `&` (và), `~` (phủ định), và luôn đặt ngoặc quanh từng phép so sánh.

## 4. np.where: gắn nhãn

```python
np.where(temps > 8, "warning", "ok")
np.where(alert, "alert", np.where(warning, "warning", "ok"))   # lồng từ mức nghiêm trọng nhất
```

## 5. Trục (axis)

Với mảng 2 chiều (dòng = kho, cột = giờ):

![Trục 0 và trục 1 trong NumPy](/lessons/pyi-numpy-pipeline/axes.svg)

```python
grid.mean(axis=1)   # mỗi dòng một giá trị (gộp các cột)
grid.mean(axis=0)   # mỗi cột một giá trị (gộp các dòng)
```

## 6. NaN: số bị thiếu

Mọi phép tính có `NaN` đều ra `NaN`. Hãy dùng các hàm xử lý NaN:

```python
np.isnan(temps).sum()     # bao nhiêu giá trị bị thiếu
np.nanmean(temps)         # trung bình trên các giá trị có sẵn
temps[~np.isnan(temps)]   # giữ các giá trị có sẵn
```

Thay NaN bằng 0 thường là sai: nhiệt độ bị thiếu không phải 0 °C.

## 7. Một pipeline

Một script phân tích điển hình có các bước giống hệt khi dùng pandas:

1. **Load**: đọc bản ghi thô.
2. **Clean**: chuyển kiểu, đánh dấu giá trị thiếu là NaN.
3. **Group**: chia dữ liệu theo khóa (kho).
4. **Compute**: tính KPI bằng phương thức mảng và mặt nạ.
5. **Report**: mỗi nhóm một dòng gọn gàng, đã sắp xếp.

Giữ mỗi bước là một hàm nhỏ để kiểm thử riêng được.

## Ghi nhớ

- Mảng tính theo từng phần tử; tránh vòng lặp Python.
- Mặt nạ để lọc và đếm; `np.where` để gắn nhãn.
- `axis=1` theo dòng, `axis=0` theo cột.
- Xử lý NaN rõ ràng bằng `np.isnan` và các hàm `np.nan...`.
