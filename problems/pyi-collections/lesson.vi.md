# Bộ công cụ collections

Câu hỏi đếm, gom nhóm và "top N" xuất hiện trong mọi bài phân tích. Thư viện chuẩn có sẵn công cụ nhanh cho chúng, giúp bạn thôi viết đi viết lại cùng một vòng lặp.

## 1. Counter

![Counter và defaultdict](/lessons/pyi-collections/counter-defaultdict.svg)

```python
from collections import Counter

views = Counter(["drama", "anime", "drama", "kids", "drama"])
views["drama"]            # 3
views.most_common(2)      # [('drama', 3), ('anime', 1)]
```

`most_common` xử lý bằng nhau theo thứ tự xuất hiện. `Counter` cũng cộng dồn được: `c[key] += minutes` chạy cả với khóa mới.

## 2. defaultdict

```python
from collections import defaultdict

history = defaultdict(list)
for v in views_log:
    history[v["user"]].append(v["title"])   # không cần "if key not in"
```

`defaultdict(int)` để đếm, `defaultdict(list)` để gom nhóm, `defaultdict(set)` để gom giá trị khác nhau (ví dụ các ngày hoạt động của mỗi người dùng).

## 3. heapq: top N mà không sắp xếp toàn bộ

![Lấy N giá trị lớn nhất](/lessons/pyi-collections/heapq-top-n.svg)

```python
import heapq

heapq.nlargest(5, videos, key=lambda v: v["views"])
heapq.nsmallest(3, prices)
```

Với hàng triệu dòng và N nhỏ, cách này rẻ hơn nhiều so với `sorted(...)[:5]`.

## 4. Set để kiểm tra thành viên nhanh

`x in một_list` duyệt cả list; `x in một_set` trả lời gần như ngay lập tức. Chuyển đổi một lần, trước vòng lặp:

```python
blocked = set(banned_users)
bots = sum(1 for u in views if u in blocked)
```

Phép toán trên set trả lời câu hỏi giao nhau: `a & b` (có ở cả hai), `a - b` (chỉ có ở a), `a | b` (có ở một trong hai).

## 5. Xếp hạng

| Cách | Giá trị bằng nhau | Hạng kế tiếp |
|---|---|---|
| row number | khác hạng | +1 |
| rank chuẩn | cùng hạng | bỏ số (1, 1, 3) |
| dense rank | cùng hạng | liền mạch (1, 1, 2) |

Dense rank: sắp xếp, rồi chỉ tăng hạng khi giá trị thay đổi. Bạn sẽ gặp lại ba cách này trong window function của SQL.

## 6. Generator: xử lý dữ liệu dạng luồng

Hàm có `yield` sinh ra từng giá trị một thay vì tạo cả list:

```python
def batches(values, size):
    batch = []
    for v in values:
        batch.append(v)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch           # đừng quên lô cuối ngắn hơn

for b in batches(log_rows, 1000):
    load(b)
```

Bộ nhớ luôn nhỏ dù đầu vào lớn đến đâu.

## Ghi nhớ

- `Counter` đếm và tìm giá trị phổ biến nhất; `defaultdict` gom nhóm không cần kiểm tra khóa.
- `heapq.nlargest` cho top N; `set` cho `in` nhanh.
- Phân biệt row number, rank và dense rank.
- `yield` biến hàm thành generator để xử lý dạng luồng.
