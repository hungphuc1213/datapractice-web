# Sửa lỗi che số điện thoại

> Chủ đề: **Làm việc với chuỗi** · Độ khó: **dễ** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

Báo cáo phải che số điện thoại khách: chỉ hiện **3 số cuối**, các số còn lại thành `*`.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def mask_phones(phones):
    ...
```

## Đối số

- **`phones`**: list các giá trị (str): số điện thoại 10 chữ số

## Yêu cầu

- `'0912345678'` → `'*******678'` (cùng độ dài với số gốc).
- Sửa phần cắt chuỗi trong code mẫu.

## Giá trị trả về

List các số đã che (str).

## Ví dụ (Test case 1)

```python
phones = ['0786842255', '0514227150', '0988627169', '0361242968']

>>> mask_phones(phones)
['*******255', '*******150', '*******169', '*******968']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
