# Bộ máy tính khuyến mãi

> Chủ đề: **Hàm nâng cao** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Các khuyến mãi cộng dồn theo thứ tự ưu tiên, nhưng tổng mức giảm không bao giờ vượt quá 50% giá gốc.

## Hàm cần viết

```python
def promotions(prices, rules):
    ...
```

## Đối số

- **`prices`**: list các giá trị (int): giá vé trước khuyến mãi
- **`rules`**: list các dict, mỗi dòng một dict:
    - `name` (str): tên khuyến mãi
    - `priority` (int): 1 = áp dụng trước
    - `kind` (str): 'pct' (giảm % trên giá hiện tại) hoặc 'fixed' (giảm số tiền)
    - `value` (int): phần trăm hoặc số tiền

## Yêu cầu

- Áp các quy tắc từ ưu tiên 1 trở lên trên giá hiện tại ('pct' nhân, 'fixed' trừ).
- Sàn: giá cuối ít nhất bằng 50% giá gốc.
- Làm tròn giá cuối đến đồng.
- Với mỗi giá trả về `(giá_gốc, giá_cuối, 'TÊN1+TÊN2+...')` liệt kê các quy tắc đã áp theo thứ tự.

## Giá trị trả về

List các tuple.

## Ví dụ (Test case 1)

```python
prices = [120000, 90000, 90000, 180000]
rules = [{'name': 'WEEKDAY', 'priority': 1, 'kind': 'pct', 'value': 15},
 {'name': 'MEMBER', 'priority': 2, 'kind': 'pct', 'value': 10},
 {'name': 'COMBO', 'priority': 3, 'kind': 'fixed', 'value': 20000},
 {'name': 'STUDENT', 'priority': 4, 'kind': 'pct', 'value': 20}]

>>> promotions(prices, rules)
[(120000, 60000, 'WEEKDAY+MEMBER+COMBO+STUDENT'),
 (90000, 45000, 'WEEKDAY+MEMBER+COMBO+STUDENT'),
 (90000, 45000, 'WEEKDAY+MEMBER+COMBO+STUDENT'),
 (180000, 94160, 'WEEKDAY+MEMBER+COMBO+STUDENT')]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
