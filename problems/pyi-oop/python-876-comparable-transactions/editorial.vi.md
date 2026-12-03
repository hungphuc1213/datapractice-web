## Hướng làm

1. `order=True` so sánh các trường theo thứ tự khai báo.
2. Đặt `sort_key` tính sẵn lên đầu và loại các trường khác khỏi phép so sánh.

## Lời giải mẫu

```python
from dataclasses import dataclass, field


@dataclass(order=True)
class Transaction:
    sort_key: tuple = field(init=False, repr=False)
    txn_id: str = field(compare=False)
    date: str = field(compare=False)
    amount: int = field(compare=False)

    def __post_init__(self):
        self.sort_key = (self.date, -self.amount)
```

## Lỗi thường gặp

- order=True không có khóa sắp xếp thì so sánh txn_id trước
- khóa sắp (date, amount): cùng ngày thì nhỏ trước

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_sort` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
