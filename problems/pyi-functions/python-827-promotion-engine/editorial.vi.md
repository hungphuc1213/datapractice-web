## Hướng làm

1. Sắp quy tắc theo ưu tiên một lần.
2. Một hàm phụ áp một quy tắc; duyệt các quy tắc cho từng giá.
3. Áp sàn bằng `max(current, p * 0.5)`.

## Lời giải mẫu

```python
def apply_one(price, rule):
    if rule["kind"] == "pct":
        return price * (1 - rule["value"] / 100)
    return price - rule["value"]


def promotions(prices, rules):
    ordered = sorted(rules, key=lambda r: r["priority"])
    names = "+".join(r["name"] for r in ordered)
    result = []
    for p in prices:
        current = p
        for r in ordered:
            current = apply_one(current, r)
        result.append((p, round(max(current, p * 0.5)), names))
    return result
```

## Lỗi thường gặp

- không có sàn 50%
- quy tắc phần trăm tính trên giá gốc, không phải giá hiện tại

## Tự làm lại

Đóng tab này, tự viết lại hàm `promotions` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
