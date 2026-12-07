# Hàm nâng cao

Hàm ở mức Beginner nhận vài giá trị và trả về một kết quả. Code phân tích thực tế còn truyền hàm qua lại, tạo hàm ngay khi chạy và không bao giờ được làm nơi gọi bất ngờ. Chủ đề này đi qua những tính năng của hàm bạn sẽ gặp trong các thư viện như pandas.

## 1. *args: số lượng đối số tùy ý

```python
def group_price(*prices):        # prices là một tuple
    total = sum(prices)
    return round(total * 0.9) if len(prices) >= 4 else total

group_price(90000, 75000)
group_price(*[90000, 90000, 75000, 65000])   # * tách list thành các đối số
```

`**kwargs` làm điều tương tự cho đối số theo tên (một dict).

## 2. Bẫy giá trị mặc định khả biến

Giá trị mặc định được tạo **một lần**, lúc định nghĩa hàm:

![Bẫy giá trị mặc định khả biến và cách sửa](/lessons/pyi-functions/mutable-default.svg)

```python
def book(seat, booked=[]):    # LỖI: mọi lần gọi dùng chung list này
    booked.append(seat)
    return booked

def book(seat, booked=None):  # cách sửa
    if booked is None:
        booked = []
    booked.append(seat)
    return booked
```

## 3. Hàm là giá trị

Bạn có thể gán hàm cho biến hoặc truyền nó vào hàm khác:

```python
def apply_rule(prices, rule):
    return [round(rule(p)) for p in prices]

apply_rule(prices, lambda p: p * 0.8)          # giảm 20%
apply_rule(prices, lambda p: max(p - 10000, 0))
```

`lambda x: ...` là hàm ngắn không tên, tiện dùng làm `key` hoặc quy tắc.

## 4. Closure: hàm tạo ra hàm

![Closure giữ biến bên ngoài như thế nào](/lessons/pyi-functions/closure.svg)

```python
def make_discount(pct):
    def apply(price):
        return round(price * (1 - pct / 100))   # nhớ pct
    return apply                                 # chính hàm, không phải apply(...)

student = make_discount(20)
student(100000)    # 80000
```

## 5. Hàm thuần: không sửa dữ liệu đầu vào

Một hàm sửa các dict nó nhận vào sẽ làm hỏng mọi báo cáo dùng lại dữ liệu đó sau này. Hãy trả về đối tượng mới:

```python
def with_fee(bookings):
    return [{**b, "total": (b["price"] + 5000) * b["tickets"]} for b in bookings]
```

`{**b, "total": ...}` sao chép `b` sang dict mới và thêm một khóa.

## 6. Tham số chỉ truyền theo tên

Dấu `*` đứng riêng bắt các tham số phía sau phải gọi theo tên, giúp lời gọi dễ đọc:

```python
def ticket_price(base, *, member=False, student=False):
    ...

ticket_price(90000, student=True)   # OK
ticket_price(90000, True)           # TypeError
```

## 7. Ghép các hàm nhỏ

Quy tắc lớn (bộ máy khuyến mãi, chính sách lương) trở thành vài hàm phụ cộng một vòng lặp áp dụng chúng theo thứ tự. Mỗi hàm phụ có thể kiểm thử riêng.

## Ghi nhớ

- `*args` gom đối số vị trí; `*list` tách list ra.
- Không dùng giá trị mặc định khả biến: dùng `None` và tạo đối tượng bên trong hàm.
- Truyền hàm làm đối số; trả về hàm bên trong để tạo closure.
- Ưu tiên hàm thuần; dùng `*` cho các cờ chỉ truyền theo tên.
