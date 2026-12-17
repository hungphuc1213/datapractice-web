# Mã SKU theo nhóm hàng

> Chủ đề: **Dictionary & set** · Độ khó: **khó** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Danh mục cho biết mỗi mã thuộc nhóm nào. Sơ đồ kệ hàng cần chiều ngược lại.

## Hàm cần viết

```python
def skus_by_category(catalog):
    ...
```

## Đối số

- **`catalog`**: dict {sku: category}:
    - `sku` (str): mã sản phẩm
    - `category` (str): nhóm hàng

## Yêu cầu

- Trả về `{nhóm hàng: [các mã]}`.
- Các nhóm sắp A→Z; mã trong mỗi nhóm sắp A→Z.

## Giá trị trả về

Một dict gồm các list.

## Ví dụ (Test case 1)

```python
catalog = {'BREAD': 'fresh', 'SOAP': 'household', 'SUGAR1': 'grocery', 'SALT': 'grocery', ...}  # 4 trên tổng 8

>>> skus_by_category(catalog)
{'drinks': ['COFFEE'],
 'fresh': ['BREAD', 'EGG10'],
 'grocery': ['FLOUR', 'NOODLE', 'SALT', 'SUGAR1'],
 'household': ['SOAP']}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
