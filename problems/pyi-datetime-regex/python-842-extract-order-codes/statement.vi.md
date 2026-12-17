# Trích xuất mã đơn bằng regex

> Chủ đề: **Ngày giờ & biểu thức chính quy** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Tin nhắn khách có mã vận đơn dạng `SS-482913`. Hãy lấy chúng ra cho công cụ CSKH.

## Hàm cần viết

```python
def order_codes(messages):
    ...
```

## Đối số

- **`messages`**: list các giá trị (str): tin nhắn của khách

## Yêu cầu

- Mã là `SS-` (viết hoa) theo sau bởi đúng 6 chữ số.
- Trả về mọi mã của mọi tin nhắn, theo thứ tự (`re.findall`).
- `SS-12345` (5 chữ số), `ss-123456` và `SS 654321` không phải mã.

## Giá trị trả về

List các mã.

## Ví dụ (Test case 1)

```python
messages = ['SS-863579 late is parcel SS 654321 my Hi',
 'is my ss-123456 late Hi parcel',
 'parcel order is my Hi late',
 'parcel SS-985596 my Hi SS-12345 late is',
 'my SS-435913 order parcel is late Hi']

>>> order_codes(messages)
['SS-863579', 'SS-985596', 'SS-435913']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
