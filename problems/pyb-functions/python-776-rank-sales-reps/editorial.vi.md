## Hướng làm

1. Tạo các tuple (tên, tỷ lệ).
2. Sắp với khóa `(-tỷ_lệ, tên)`: dấu trừ làm số giảm dần, tên vẫn A→Z.

## Lời giải mẫu

```python
def rank_reps(reps):
    rows = [(r["name"], round(r["actual"] / r["target"], 3)) for r in reps]
    return sorted(rows, key=lambda x: (-x[1], x[0]))
```

## Lỗi thường gặp

- xếp theo doanh số tuyệt đối
- dùng reverse=True trên (tỷ lệ, tên): khi bằng nhau tên xếp Z→A

## Tự làm lại

Đóng tab này, tự viết lại hàm `rank_reps` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
