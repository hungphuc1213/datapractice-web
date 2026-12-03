## Hướng làm

1. Duyệt `catalog.items()`.
2. Tạo list rỗng lần đầu gặp một nhóm, rồi append.
3. Sắp xếp khi tạo dict kết quả.

## Lời giải mẫu

```python
def skus_by_category(catalog):
    groups = {}
    for sku, cat in catalog.items():
        if cat not in groups:
            groups[cat] = []
        groups[cat].append(sku)
    return {cat: sorted(groups[cat]) for cat in sorted(groups)}
```

## Lỗi thường gặp

- groups[cat] = sku chỉ giữ mã cuối của mỗi nhóm
- không sắp xếp nhóm và mã

## Tự làm lại

Đóng tab này, tự viết lại hàm `skus_by_category` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
