## Hướng làm

1. `while balance < goal:` lặp đến khi đạt mục tiêu.
2. Cập nhật số dư có lãi, rồi đếm thêm một tháng.

## Lời giải mẫu

```python
def months_to_goal(deposit, rate, goal):
    balance = 0
    months = 0
    while balance < goal:
        balance = balance * (1 + rate) + deposit
        months += 1
    return months
```

## Lỗi thường gặp

- bỏ qua lãi: chỉ cộng tiền gửi
- chỉ tính lãi trên tiền gửi tháng đó, không trên số dư

## Tự làm lại

Đóng tab này, tự viết lại hàm `months_to_goal` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
