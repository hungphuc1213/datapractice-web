## Hướng làm

1. Tính doanh thu trước: hai số còn lại dùng nó.
2. VAT nằm trong số tiền đã gồm VAT: revenue − revenue / (1 + rate).
3. Tạo dict với ba khóa.

## Lời giải mẫu

```python
def day_summary(price, cups, cost_per_cup, vat_rate):
    revenue = price * cups
    vat = round(revenue - revenue / (1 + vat_rate))
    profit = revenue - vat - cost_per_cup * cups
    return {"revenue": revenue, "vat": vat, "profit": profit}
```

## Lỗi thường gặp

- tính VAT bằng revenue × thuế suất, như thể giá chưa gồm VAT
- quên trừ VAT khỏi lợi nhuận

## Tự làm lại

Đóng tab này, tự viết lại hàm `day_summary` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
