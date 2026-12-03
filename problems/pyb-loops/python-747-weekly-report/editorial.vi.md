## Hướng làm

1. Duyệt 4 tuần bằng `range(4)`; tuần w gồm `sales[w*7 : w*7 + 7]`.
2. Bên trong, tìm vị trí tốt nhất và đếm số ngày đạt mục tiêu.
3. Đổi vị trí trong tuần thành ngày trong tháng: `w*7 + vị_trí + 1`.

## Lời giải mẫu

```python
def weekly_report(sales, target):
    report = []
    for w in range(4):
        start = w * 7
        week = sales[start:start + 7]
        best = 0
        for i in range(1, 7):
            if week[i] > week[best]:
                best = i
        on_target = 0
        for s in week:
            if s >= target:
                on_target += 1
        report.append({"week": w + 1, "total": sum(week), "best_day": start + best + 1,
                       "days_on_target": on_target})
    return report
```

## Lỗi thường gặp

- best_day là vị trí trong tuần (1-7), không phải số ngày trong tháng
- cắt sales[start:start + 6]: mỗi tuần thiếu ngày cuối

## Tự làm lại

Đóng tab này, tự viết lại hàm `weekly_report` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
