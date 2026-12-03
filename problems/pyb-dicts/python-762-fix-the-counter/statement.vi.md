# Sửa lỗi đếm sản phẩm

> Chủ đề: **Dictionary & set** · Độ khó: **dễ** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

Hóa đơn gộp các món giống nhau: `RICE5 x3`. Bộ đếm luôn hiện 1.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def count_items(items):
    ...
```

## Đối số

- **`items`**: list các giá trị (str): mã sản phẩm của một món được quét

## Yêu cầu

- Trả về dict `{mã: số_lượng}`, các mã theo thứ tự xuất hiện đầu tiên.
- Sửa dòng cập nhật số lượng.

## Giá trị trả về

Một dict số lượng.

## Ví dụ (Test case 1)

```python
items = ['MILK1', 'NOODLE', 'EGG10', 'NOODLE', ...]  # 4 trên tổng 9

>>> count_items(items)
{'MILK1': 4, 'NOODLE': 2, 'EGG10': 1, 'OIL1': 2}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
