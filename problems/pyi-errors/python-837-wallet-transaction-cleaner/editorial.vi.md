## Hướng làm

1. Chuẩn hóa loại, rồi kiểm tra.
2. Chuyển số tiền trong một khối try nhỏ.
3. Cộng dồn vào dict theo loại; tính net ở cuối.

## Lời giải mẫu

```python
def clean_summary(txns):
    out = {"clean": 0, "bad_type": 0, "bad_amount": 0, "topup": 0, "pay": 0, "refund": 0}
    for t in txns:
        kind = t["type"].strip().lower()
        if kind not in ("topup", "pay", "refund"):
            out["bad_type"] += 1
            continue
        try:
            amount = int(t["amount"])
        except (ValueError, TypeError):
            out["bad_amount"] += 1
            continue
        out["clean"] += 1
        out[kind] += amount
    out["net"] = out["topup"] - out["pay"] + out["refund"]
    return out
```

## Lỗi thường gặp

- net = topup + pay + refund
- so sánh loại gốc: 'TopUp ' và 'PAY' bị coi là loại lỗi

## Tự làm lại

Đóng tab này, tự viết lại hàm `clean_summary` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
