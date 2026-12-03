# Kiểm tra thành viên nhanh bằng set

> Chủ đề: **Bộ công cụ collections** · Độ khó: **trung bình** · Dạng bài: **Viết lại cho gọn** · Ngôn ngữ: **Python**

## Đề bài

Tài khoản bot làm tăng ảo lượt xem. `x in list_lớn` duyệt cả list cho mỗi lượt xem; set trả lời ngay lập tức.

## Hàm cần viết

```python
def clean_view_count(views, banned):
    ...
```

## Đối số

- **`views`**: list các giá trị (str): người dùng của một lượt xem
- **`banned`**: list các giá trị (str): tài khoản bị chặn (bot)

## Yêu cầu

- Trả về `(lượt_sạch, lượt_bot)`: lượt xem của người không bị chặn và của tài khoản bị chặn.
- Đổi `banned` thành `set` trước vòng lặp (bắt buộc dùng `set(...)`).

## Giá trị trả về

Một tuple `(int, int)`.

## Ví dụ (Test case 1)

```python
views = ['U01396', 'U01869', 'U02978', 'U02302', ...]  # 4 trên tổng 2968
banned = ['U01993', 'U02885', 'U01224', 'U00283', ...]  # 4 trên tổng 240

>>> clean_view_count(views, banned)
(2723, 245)
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
