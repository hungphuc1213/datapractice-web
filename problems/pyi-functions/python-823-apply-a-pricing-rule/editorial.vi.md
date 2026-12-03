## Hướng làm

1. Gọi `rule(p)` cho từng giá.
2. Không tự quyết quy tắc làm gì: nơi gọi truyền vào.

## Lời giải mẫu

```python
def apply_rule(prices, rule):
    return [round(rule(p)) for p in prices]
```

## Lỗi thường gặp

- chỉ áp quy tắc cho giá đầu tiên
- bỏ qua quy tắc và trả về giá gốc

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_rules` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
