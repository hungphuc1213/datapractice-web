# Áp dụng một quy tắc giá

> Chủ đề: **Hàm nâng cao** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Hàm cũng là giá trị: có thể truyền một hàm vào hàm khác. Hãy viết `apply_rule(prices, rule)`.

## Hàm cần viết

```python
def apply_rule(prices, rule):
    ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_rules(prices)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`prices`**: list các giá trị (int): giá vé (VND)

## Yêu cầu

- `rule` là một hàm nhận một giá và trả về giá mới.
- Trả về list giá mới, làm tròn đến đồng.
- Bài chấm gọi hàm với ba quy tắc: giảm 20%, trừ 10.000 đ và phụ thu cuối tuần 15%.

## Giá trị trả về

Một list số nguyên cho mỗi quy tắc.

## Ví dụ (Test case 1)

```python
prices = [90000, 150000, 120000, 150000]

>>> run_rules(prices)
[[72000, 120000, 96000, 120000],
 [80000, 140000, 110000, 140000],
 [103500, 172500, 138000, 172500]]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
