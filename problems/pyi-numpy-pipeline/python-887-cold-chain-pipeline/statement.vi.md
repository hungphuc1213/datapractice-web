# Pipeline dữ liệu chuỗi lạnh

> Chủ đề: **NumPy & một pipeline dữ liệu nhỏ** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Trọn quy trình: số đo thô → làm sạch → KPI theo kho. Ở khóa sau bạn sẽ làm lại bằng pandas.

## Hàm cần viết

```python
def cold_chain_report(readings):
    ...
```

## Đối số

- **`readings`**: list các dict, mỗi dòng một dict:
    - `warehouse` (str): mã kho
    - `hour` (int): giờ đo
    - `temp` (float): nhiệt độ (°C), trống nếu thiếu

## Yêu cầu

- Gom số đo theo kho (thứ tự đầu vào bất kỳ).
- Mỗi kho: `readings` (số dòng), `missing` (nhiệt độ trống), `mean` (trên các số đo có giá trị, 2 chữ số), `max`, `alerts` (số đo có giá trị nằm ngoài 2-8), `status` = `'CHECK'` nếu alerts > 2 hoặc missing > 1, ngược lại `'OK'`.
- Trả về list các dict sắp theo kho, khóa theo thứ tự: warehouse, readings, missing, mean, max, alerts, status.

## Giá trị trả về

List các dict.

## Ví dụ (Test case 1)

```python
readings = [{'warehouse': 'WH-B', 'hour': 7, 'temp': 9.5},
 {'warehouse': 'WH-B', 'hour': 1, 'temp': None},
 {'warehouse': 'WH-B', 'hour': 3, 'temp': None},
 {'warehouse': 'WH-C', 'hour': 0, 'temp': 6.8}, ...]  # 4 trên tổng 38

>>> cold_chain_report(readings)
[{'warehouse': 'WH-A',
  'readings': 14,
  'missing': 0,
  'mean': 8.01,
  'max': 10.2,
  'alerts': 6,
  'status': 'CHECK'},
 {'warehouse': 'WH-B',
  'readings': 10,
  'missing': 2,
  'mean': 8.86,
  'max': 10.1,
  'alerts': 6,
  'status': 'CHECK'},
 {'warehouse': 'WH-C',
  'readings': 14,
  'missing': 0,
  'mean': 5.67,
  'max': 8.7,
  'alerts': 1,
  'status': 'OK'}]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
