# Tổng kết doanh số ngày

> Chủ đề: **Python cơ bản: biến, kiểu dữ liệu & toán tử** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Cuối ngày chủ quán muốn biết ba con số. Giá bán đã **bao gồm** VAT.

## Hàm cần viết

```python
def day_summary(price, cups, cost_per_cup, vat_rate):
    ...
```

## Đối số

- **`price`**: một giá trị (int): giá một ly, đã gồm VAT
- **`cups`**: một giá trị (int): số ly bán hôm nay
- **`cost_per_cup`**: một giá trị (int): chi phí nguyên liệu một ly
- **`vat_rate`**: một giá trị (float): thuế suất VAT, ví dụ 0.08

## Yêu cầu

- `revenue` = price × cups (đã gồm VAT).
- `vat` = revenue − revenue / (1 + vat_rate), làm tròn 0 chữ số.
- `profit` = revenue − vat − cost_per_cup × cups.
- Trả về dict với các khóa theo đúng thứ tự.

## Giá trị trả về

Một dict `{'revenue': ..., 'vat': ..., 'profit': ...}` gồm các số nguyên.

## Ví dụ (Test case 1)

```python
price = 36000
cups = 247
cost_per_cup = 18000
vat_rate = 0.1

>>> day_summary(price, cups, cost_per_cup, vat_rate)
{'revenue': 8892000, 'vat': 808364, 'profit': 3637636}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
