# Phí ship theo khu vực

> Chủ đề: **Điều kiện & logic** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Phí giao phụ thuộc khu vực, cộng thêm phụ phí cho kiện nặng.

## Hàm cần viết

```python
def zone_fees(orders):
    ...
```

## Đối số

- **`orders`**: list các dict, mỗi dòng một dict:
    - `zone` (str): inner, outer hoặc remote
    - `weight` (float): cân nặng kiện hàng (kg)

## Yêu cầu

- Phí cơ bản: inner 15.000 đ, outer 25.000 đ, remote 40.000 đ.
- Kiện **nặng hơn 3 kg** trả thêm 10.000 đ.

## Giá trị trả về

List phí giao (int), mỗi đơn một phí.

## Ví dụ (Test case 1)

```python
orders = [{'zone': 'outer', 'weight': 3.7},
 {'zone': 'remote', 'weight': 1.5},
 {'zone': 'outer', 'weight': 3.3},
 {'zone': 'inner', 'weight': 1.9}, ...]  # 4 trên tổng 6

>>> zone_fees(orders)
[35000, 40000, 35000, 15000, 25000, 25000]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
