# Chuẩn hóa số điện thoại

> Chủ đề: **Ngày giờ & biểu thức chính quy** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Khách nhập số điện thoại theo nhiều kiểu. Thông báo SMS cần một định dạng chuẩn.

## Hàm cần viết

```python
def normalise_phones(phones):
    ...
```

## Đối số

- **`phones`**: list các giá trị (str): số điện thoại như được nhập

## Yêu cầu

- Chỉ giữ chữ số (`re.sub(r'\D', '', s)`).
- Mã quốc gia `84` ở đầu chuyển thành `0`.
- Hợp lệ = 10 chữ số bắt đầu bằng 03, 05, 07, 08 hoặc 09 → trả về; ngược lại `None`.

## Giá trị trả về

List str / None.

## Ví dụ (Test case 1)

```python
phones = ['+84 786 842 255', '0242271508', '0962716916', '0542-968-638', ...]  # 4 trên tổng 7

>>> normalise_phones(phones)
['0786842255', None, '0962716916', '0542968638', None, '0593731907', '0323689180']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
