# Bảng tra cứu SKU → giá

> Chủ đề: **Comprehension & cách lặp kiểu Python** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Hai list từ công cụ định giá: mã và giá ở cùng vị trí. Hãy tạo dict tra cứu.

## Hàm cần viết

```python
def price_map(skus, prices):
    ...
```

## Đối số

- **`skus`**: list các giá trị (str): mã sản phẩm
- **`prices`**: list các giá trị (int): giá ở cùng vị trí

## Yêu cầu

- `{sku: price}` ghép phần tử thứ i của `skus` với phần tử thứ i của `prices`.
- Dùng `zip` (trong dict comprehension hoặc `dict(zip(...))`).

## Giá trị trả về

Một dict.

## Ví dụ (Test case 1)

```python
skus = ['G058', 'G035', 'G028', 'G029', 'G048']
prices = [1610000, 1100000, 2590000, 1540000, 1440000]

>>> price_map(skus, prices)
{'G058': 1610000, 'G035': 1100000, 'G028': 2590000, 'G029': 1540000, 'G048': 1440000}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
