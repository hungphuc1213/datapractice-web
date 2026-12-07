# List & tuple

List chứa nhiều giá trị theo thứ tự: giá của một nhóm hàng, các cuốn sách trong giỏ, doanh thu từng ngày. Đây là cấu trúc dữ liệu đầu tiên mọi analyst đều dùng.

## 1. Tạo và đọc list

![Chỉ số list và các thao tác thường dùng](/lessons/pyb-lists/list-index.svg)

```python
prices = [129000, 89000, 245000, 99000]
prices[0]        # 129000 (phần tử đầu)
prices[-1]       # 99000  (phần tử cuối)
prices[1:3]      # [89000, 245000]
len(prices)      # 4
245000 in prices # True
```

Chỉ số và cắt đoạn hoạt động giống hệt chuỗi. List chứa được mọi kiểu, kể cả list khác: `[["Dune", 3], ["Grit", 5]]` là một bảng nhỏ.

## 2. Thay đổi list

List **khả biến**: các phương thức sau sửa list tại chỗ và trả về `None`.

| Phương thức | Tác dụng |
|---|---|
| `xs.append(x)` | thêm vào cuối |
| `xs.insert(i, x)` | chèn vào vị trí i |
| `xs.remove(x)` | xóa x đầu tiên |
| `xs.pop()` / `xs.pop(i)` | xóa và trả về phần tử cuối / thứ i |
| `xs.sort()` / `xs.reverse()` | sắp xếp / đảo ngược tại chỗ |

**Lỗi kinh điển:** `xs = xs.sort()` lưu `None`. Hãy dùng `sorted(xs)`, hàm này trả về list **mới** đã sắp và giữ nguyên list gốc.

```python
sorted(prices)                     # tăng dần
sorted(prices, reverse=True)[:3]   # top 3
sorted(books, key=lambda b: (-b[1], b[0]))   # theo số giảm dần, rồi theo tên
```

## 3. Hàm có sẵn cho list

`sum(xs)`, `min(xs)`, `max(xs)`, `len(xs)`, `sorted(xs)`. Trung bình là `sum(xs) / len(xs)` (cẩn thận với list rỗng). Trung vị cần list đã sắp và vị trí giữa `n // 2`.

## 4. Tạo list mới

Lọc dữ liệu an toàn nhất là tạo list mới:

```python
in_stock = []
for b in books:
    if b["stock"] > 0:
        in_stock.append(b["title"])
```

Không bao giờ xóa phần tử khỏi list đang duyệt: vòng lặp sẽ bỏ qua phần tử trượt vào vị trí vừa xóa.

## 5. Bản sao và bí danh

`b = a` **không** sao chép list; hai tên cùng trỏ tới một list, nên sửa `b` là sửa luôn `a`. Dùng `a.copy()` hoặc `list(a)` để có bản sao thật. Hàm thường nên trả về list mới thay vì sửa đối số.

![Bí danh và bản sao của list](/lessons/pyb-lists/alias-copy.svg)

## 6. Tuple

Tuple là dãy cố định, bất biến: `(2, 15)`, `("Dune", 3, 129000)`. Dùng để trả nhiều giá trị từ một hàm và gán ra các biến:

```python
def price_range(prices):
    return (min(prices), max(prices), max(prices) - min(prices))

low, high, spread = price_range(prices)
```

## 7. Bỏ phần trùng mà vẫn giữ thứ tự

```python
merged = []
for t in store_a + store_b:
    if t not in merged:
        merged.append(t)
```

`sorted(set(xs))` cũng bỏ trùng nhưng làm thay đổi thứ tự.

## Ghi nhớ

- List có thứ tự và khả biến; tuple có thứ tự và cố định.
- `sorted()` trả về list mới; `.sort()` trả về `None`.
- Lọc bằng cách tạo list mới; không sửa list khi đang duyệt nó.
- `key=lambda ...` với tuple `(-số, chữ)` giúp sắp theo nhiều tiêu chí.
