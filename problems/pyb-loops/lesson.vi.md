# Vòng lặp

Vòng lặp lặp lại cùng các bước cho từng phần tử: từng ngày doanh số, từng đơn hàng, từng khách hàng. Phần lớn code của analyst là "duyệt dữ liệu và theo dõi một điều gì đó".

## 1. Vòng lặp for

```python
sales = [1200000, 950000, 1430000]
for s in sales:
    print(s)
```

`s` lần lượt nhận từng giá trị. Khối thụt vào chạy một lần cho mỗi phần tử.

- `range(n)` cho 0, 1, ..., n-1; `range(a, b)` cho a, ..., b-1.
- `enumerate(items)` cho các cặp `(vị_trí, phần_tử)`; `enumerate(items, start=1)` đánh số từ 1, tiện cho "ngày 1, ngày 2...".

```python
for day, s in enumerate(sales, start=1):
    print(day, s)
```

## 2. Mẫu tích lũy

Tạo kết quả **trước** vòng lặp, cập nhật **bên trong**, dùng **sau** vòng lặp:

![Lần theo vòng lặp tích lũy](/lessons/pyb-loops/accumulator.svg)

```python
total = 0                 # trước
for s in sales:
    total += s            # bên trong
average = total / len(sales)   # sau
```

Cùng ý tưởng cho việc đếm (`count += 1` khi thỏa điều kiện), cho giá trị tốt nhất hiện tại, và cho việc tạo list (`result.append(...)`). Lỗi kinh điển là đặt `total = 0` bên trong vòng lặp: biến bị đặt lại mỗi lần và chỉ còn phần tử cuối.

## 3. Tìm phần tử tốt nhất

```python
best_i, best_v = 0, sales[0]
for i, v in enumerate(sales):
    if v > best_v:            # > giữ phần tử tốt nhất ĐẦU TIÊN, >= giữ phần tử CUỐI
        best_i, best_v = i, v
```

## 4. Vòng lặp while

`while` lặp khi điều kiện còn đúng; dùng khi chưa biết trước số bước:

![Vòng lặp while dưới dạng lưu đồ](/lessons/pyb-loops/while-loop.svg)

```python
balance, months = 0, 0
while balance < goal:
    balance = balance * (1 + rate) + deposit
    months += 1
```

Hãy chắc chắn vòng lặp thay đổi một thứ gì đó để cuối cùng điều kiện thành sai, nếu không nó sẽ chạy mãi (hệ thống chấm sẽ dừng nó vì quá thời gian).

## 5. break, continue và return sớm

- `break` thoát vòng lặp ngay; `continue` bỏ qua để sang phần tử tiếp theo.
- Trong hàm, `return` bên trong vòng lặp dừng tất cả: rất hợp cho bài "ngày đầu tiên dưới mục tiêu".

```python
def first_below(sales, target):
    for day, s in enumerate(sales, start=1):
        if s < target:
            return day
    return -1          # chỉ chạy tới đây khi không ngày nào thỏa
```

## 6. Duyệt theo đoạn và vòng lặp lồng nhau

`sales[w*7 : w*7 + 7]` là tuần `w` (bắt đầu từ 0). Duyệt các tuần bằng `range(4)`, và duyệt các ngày của từng tuần bên trong: vòng lặp **lồng nhau**. Lỗi lệch một đơn vị (`+ 6` thay vì `+ 7`) là lỗi phổ biến nhất ở đây.

## Ghi nhớ

- `for item in items` cho từng phần tử; dùng `enumerate` khi cần cả vị trí.
- Biến tích lũy: khởi tạo trước vòng lặp, cập nhật bên trong.
- `while` cho "đến khi đạt điều kiện"; luôn tiến dần về điều kiện dừng.
- `return` / `break` để dừng sớm; kiểm tra giá trị biên và lỗi lệch một đơn vị.
