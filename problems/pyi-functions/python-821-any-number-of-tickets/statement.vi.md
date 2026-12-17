# Nhận số lượng vé tùy ý (*args)

> Chủ đề: **Hàm nâng cao** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Viết `group_price(*prices)`: nhận số lượng giá vé tùy ý. Nhóm từ 4 vé trở lên được giảm 10% trên tổng.

## Hàm cần viết

```python
def group_price(*prices):
    ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_groups(groups)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`groups`**: list các dòng (mỗi dòng là một list):
    - `ticket_1` (int): giá vé 1 (trống nếu nhóm ít người hơn)
    - `ticket_2` (int): giá vé 2 (trống nếu nhóm ít người hơn)
    - `ticket_3` (int): giá vé 3 (trống nếu nhóm ít người hơn)
    - `ticket_4` (int): giá vé 4 (trống nếu nhóm ít người hơn)

## Yêu cầu

- `group_price(90000, 75000)` → 165000; `group_price(90000, 90000, 75000, 65000)` → 288000.
- Làm tròn đến đồng.
- Bài chấm gọi hàm của bạn cho từng nhóm, ví dụ `group_price(*[90000, 75000])`.

## Giá trị trả về

Hàm trả về một số int; bài chấm gom kết quả của từng nhóm.

## Ví dụ (Test case 1)

```python
groups = [[90000, 90000, 75000, 65000],
 [65000, 65000, None, None],
 [90000, 75000, 65000, None],
 [75000, 75000, None, None],
 [65000, 90000, 65000, 120000]]

>>> run_groups(groups)
[288000, 130000, 230000, 150000, 306000]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
