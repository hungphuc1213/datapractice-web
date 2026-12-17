# Bắt đúng loại exception

> Chủ đề: **Lỗi & kiểm tra dữ liệu** · Độ khó: **trung bình** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

Mọi số tiền đều ra `None`, kể cả số hợp lệ. Một câu `except:` trống đang che mất lỗi thật.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def parse_txn_amounts(txns):
    ...
```

## Đối số

- **`txns`**: list các dict, mỗi dòng một dict:
    - `txn_id` (str): mã giao dịch
    - `amount` (str): số tiền dạng chữ

## Yêu cầu

- Trả về `int(amount)` cho từng giao dịch, `None` khi chuỗi không phải số.
- Chỉ bắt `ValueError`, rồi sửa lỗi mà nó đang che.

## Giá trị trả về

List int / None.

## Ví dụ (Test case 1)

```python
txns = [{'txn_id': 'T0001', 'amount': '474000'},
 {'txn_id': 'T0002', 'amount': '195000'},
 {'txn_id': 'T0003', 'amount': '191000'},
 {'txn_id': 'T0004', 'amount': '?'}, ...]  # 4 trên tổng 6

>>> parse_txn_amounts(txns)
[474000, 195000, 191000, None, 260000, 10000]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
