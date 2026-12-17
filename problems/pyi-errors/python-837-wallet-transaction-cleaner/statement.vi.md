# Làm sạch giao dịch ví điện tử

> Chủ đề: **Lỗi & kiểm tra dữ liệu** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Đối soát ví PayNow hằng tháng: làm sạch giao dịch và tổng hợp.

## Hàm cần viết

```python
def clean_summary(txns):
    ...
```

## Đối số

- **`txns`**: list các dict, mỗi dòng một dict:
    - `txn_id` (str): mã giao dịch
    - `user` (str): mã người dùng
    - `type` (str): topup / pay / refund, nhập không thống nhất
    - `amount` (str): số tiền dạng chữ (có thể trống hoặc sai)

## Yêu cầu

- Loại: strip + lower; khác topup / pay / refund là loại lỗi.
- Số tiền: int, nếu không là số tiền lỗi (kiểm loại trước).
- Trả về `{'clean': n, 'bad_type': n, 'bad_amount': n, 'topup': tổng, 'pay': tổng, 'refund': tổng, 'net': topup - pay + refund}`.

## Giá trị trả về

Một dict.

## Ví dụ (Test case 1)

```python
txns = [{'txn_id': 'W0001', 'user': 'U05', 'type': 'PAY', 'amount': '411000'},
 {'txn_id': 'W0002', 'user': 'U03', 'type': 'TopUp ', 'amount': '109000'},
 {'txn_id': 'W0003', 'user': 'U07', 'type': 'TopUp ', 'amount': '138000'},
 {'txn_id': 'W0004', 'user': 'U09', 'type': 'TopUp ', 'amount': '280000'}, ...]  # 4 trên tổng 27

>>> clean_summary(txns)
{'clean': 21,
 'bad_type': 4,
 'bad_amount': 2,
 'topup': 2671000,
 'pay': 1877000,
 'refund': 1314000,
 'net': 2108000}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
