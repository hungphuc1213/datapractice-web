# Kiểm tra form đăng ký

> Chủ đề: **Lỗi & kiểm tra dữ liệu** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Mỗi form đăng ký nhận một danh sách lỗi để app hiển thị cho người dùng.

## Hàm cần viết

```python
def validate_forms(forms):
    ...
```

## Đối số

- **`forms`**: list các dict, mỗi dòng một dict:
    - `email` (str): email (có thể trống)
    - `phone` (str): số điện thoại (có thể trống)
    - `age` (int): tuổi (có thể trống)

## Yêu cầu

- `email`: trống, hoặc không có `@`, hoặc không có gì sau `@` → lỗi `'email'`.
- `phone`: trống, hoặc không đúng 10 chữ số → `'phone'`.
- `age`: trống, hoặc ngoài khoảng 16-100 → `'age'`.
- Trả về một chuỗi cho mỗi form: các lỗi nối bằng `','` theo thứ tự email, phone, age, hoặc `'ok'`.

## Giá trị trả về

List các chuỗi.

## Ví dụ (Test case 1)

```python
forms = [{'email': 'dung@', 'phone': '0911042460', 'age': 15},
 {'email': 'an', 'phone': '0947321492', 'age': 18},
 {'email': 'ha@', 'phone': '0912', 'age': 101},
 {'email': 'dung@', 'phone': '0980350137', 'age': 101}, ...]  # 4 trên tổng 9

>>> validate_forms(forms)
['email,age',
 'email',
 'email,phone,age',
 'email,age',
 'phone,age',
 'email',
 'age',
 'email,phone',
 'age']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
