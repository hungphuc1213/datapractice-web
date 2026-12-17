# 3 mức giá cao nhất

> Chủ đề: **List & tuple** · Độ khó: **dễ** · Dạng bài: **Điền vào chỗ trống** · Ngôn ngữ: **Python**

## Đề bài

PageTurn hiển thị ba cuốn sách đắt nhất trên trang chủ.

Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.

## Hàm cần viết

```python
def top3(prices):
    ...
```

## Đối số

- **`prices`**: list các giá trị (int): giá một cuốn sách (VND)

## Yêu cầu

- Trả về 3 giá cao nhất, giá cao nhất đứng đầu.
- Không thay đổi list gốc: dùng `sorted()`, không dùng `.sort()`.

## Giá trị trả về

List 3 số nguyên.

## Ví dụ (Test case 1)

```python
prices = [288000, 433000, 325000, 419000, ...]  # 4 trên tổng 7

>>> top3(prices)
[433000, 419000, 325000]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
