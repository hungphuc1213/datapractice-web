# Làm sạch tên khách hàng

> Chủ đề: **Làm việc với chuỗi** · Độ khó: **dễ** · Dạng bài: **Điền vào chỗ trống** · Ngôn ngữ: **Python**

## Đề bài

Nhân viên gõ tên khách rất nhanh: thừa khoảng trắng giữa các từ và viết hoa lung tung.

Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.

## Hàm cần viết

```python
def clean_names(names):
    ...
```

## Đối số

- **`names`**: list các giá trị (str): tên khách do nhân viên nhập

## Yêu cầu

- Chỉ giữ một khoảng trắng giữa các từ: `' '.join(name.split())`.
- Viết hoa chữ cái đầu mỗi từ bằng `.title()`.
- Trả về list mới theo đúng thứ tự.

## Giá trị trả về

List các tên đã làm sạch (str).

## Ví dụ (Test case 1)

```python
names = ['hoang  quan', 'HOANG LINH', '  dang  chi ', 'vo   dung', '  VO BINH ']

>>> clean_names(names)
['Hoang Quan', 'Hoang Linh', 'Dang Chi', 'Vo Dung', 'Vo Binh']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
