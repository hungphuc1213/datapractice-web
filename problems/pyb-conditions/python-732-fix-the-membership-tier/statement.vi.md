# Sửa lỗi xếp hạng thành viên

> Chủ đề: **Điều kiện & logic** · Độ khó: **dễ** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

Gold từ 10.000.000 đ, Silver từ 5.000.000 đ, dưới mức đó là Member. Code đang cho gần như mọi người cùng một hạng.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def tiers(spends):
    ...
```

## Đối số

- **`spends`**: list các giá trị (int): tổng chi tiêu trong năm (VND)

## Yêu cầu

- Trả về `'Gold'`, `'Silver'` hoặc `'Member'` cho từng khách.
- Sửa thứ tự các điều kiện.

## Giá trị trả về

List tên hạng.

## Ví dụ (Test case 1)

```python
spends = [10000000, 10800000, 8200000, 4500000, ...]  # 4 trên tổng 6

>>> tiers(spends)
['Gold', 'Gold', 'Silver', 'Member', 'Silver', 'Silver']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
