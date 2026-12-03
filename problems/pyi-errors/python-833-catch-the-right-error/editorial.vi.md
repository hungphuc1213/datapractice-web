## Hướng làm

1. Thay `except:` bằng `except ValueError:`: code sẽ báo `KeyError: 'amout'`.
2. Sửa lại tên khóa.

## Lời giải mẫu

```python
def parse_txn_amounts(txns):
    out = []
    for t in txns:
        try:
            out.append(int(t["amount"]))
        except ValueError:
            out.append(None)
    return out
```

## Lỗi thường gặp

- `except:` bắt cả KeyError do gõ sai `t['amout']`, nên mọi dòng thành None

## Tự làm lại

Đóng tab này, tự viết lại hàm `parse_txn_amounts` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
