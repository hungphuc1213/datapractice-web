# Tra cứu giá

> Chủ đề: **Dictionary & set** · Độ khó: **dễ** · Dạng bài: **Điền vào chỗ trống** · Ngôn ngữ: **Python**

## Đề bài

Thu ngân quét mã sản phẩm; một số mã chưa có trong bảng giá.

Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.

## Hàm cần viết

```python
def lookup_prices(price_list, skus):
    ...
```

## Đối số

- **`price_list`**: dict {sku: price}:
    - `sku` (str): mã sản phẩm
    - `price` (int): giá (VND)
- **`skus`**: list các giá trị (str): mã sản phẩm quét ở quầy

## Yêu cầu

- Trả về giá của từng mã được quét.
- Mã không có trong `price_list` có giá 0 (không được lỗi `KeyError`).

## Giá trị trả về

List giá (int).

## Ví dụ (Test case 1)

```python
price_list = {'SALT': 103000, 'SOAP': 8000, 'NOODLE': 157000, 'EGG10': 163000, 'TEA': 147000}
skus = ['SUGAR1', 'NOODLE', 'MILK1', 'MILK1', ...]  # 4 trên tổng 6

>>> lookup_prices(price_list, skus)
[0, 157000, 0, 0, 103000, 0]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
