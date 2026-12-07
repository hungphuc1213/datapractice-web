# Hàm

Hàm gói các bước dưới một cái tên để bạn dùng lại, kiểm thử và đọc code như một danh sách quy tắc kinh doanh: `commission(amount)`, `kpi_bonus(sales, target)`, `monthly_payout(reps)`.

## 1. Định nghĩa và gọi hàm

![Các phần của một hàm](/lessons/pyb-functions/function-anatomy.svg)

```python
def commission(amount):
    """5% số tiền, làm tròn đến đồng."""
    return round(amount * 0.05)

commission(80_000_000)    # 4000000
```

- **Tham số** là các tên trong định nghĩa; **đối số** là giá trị bạn truyền vào khi gọi.
- Đoạn chữ tùy chọn trong ba dấu nháy là *docstring*: mô tả hàm làm gì.

## 2. return và print

`return` trả giá trị về cho nơi gọi và **kết thúc hàm**. `print` chỉ hiện chữ lên màn hình; hàm không có `return` trả về `None`.

![return và print](/lessons/pyb-functions/return-vs-print.svg)

```python
def bad(amount):
    print(amount * 0.05)     # hiện con số...
bad(100) + 1                 # ...nhưng trả về None -> TypeError
```

Vì `return` kết thúc hàm, đặt `return` trong vòng lặp sẽ dừng sau phần tử đầu tiên. Hãy đặt nó sau vòng lặp (cùng thụt lề với `for`), trừ khi bạn muốn dừng sớm.

## 3. Đối số mặc định và đối số theo tên

```python
def bonus(sales, rate=0.02):
    return round(sales * rate)

bonus(50_000_000)             # dùng rate=0.02
bonus(50_000_000, rate=0.03)  # đối số theo tên: rõ ràng, dễ đọc
```

Tham số có giá trị mặc định phải đứng sau tham số không có.

## 4. Trả về nhiều giá trị

Trả về tuple (hoặc dict khi cần tên rõ ràng):

```python
def stats(sales):
    return (sum(sales), sum(sales) / len(sales), max(sales))

total, avg, best = stats(sales)
```

## 5. Phạm vi biến

Biến tạo bên trong hàm là biến **cục bộ**: biến mất khi hàm kết thúc và không làm thay đổi biến cùng tên bên ngoài. Hãy truyền những gì hàm cần qua đối số và return kết quả, thay vì dựa vào biến toàn cục.

## 6. Hàm nhỏ, ghép lại

Tách phép tính dài thành các hàm phụ rồi kết hợp:

```python
def tiered_commission(amount):
    first = min(amount, 50_000_000) * 0.03
    second = min(max(amount - 50_000_000, 0), 50_000_000) * 0.05
    third = max(amount - 100_000_000, 0) * 0.07
    return round(first + second + third)

def kpi_bonus(sales, target):
    return 2_000_000 if sales >= target else 0

def payout(rep):
    return rep["base"] + tiered_commission(rep["sales"]) + kpi_bonus(rep["sales"], rep["target"])
```

Mỗi hàm phụ dễ kiểm tra riêng, và `payout` đọc giống hệt chính sách nhân sự.

## 7. Xử lý trường hợp đặc biệt trước

Xử lý trường hợp đặc biệt trước và return sớm:

```python
def attainment(actual, target):
    if target == 0:
        return None
    return round(actual / target, 3)
```

## Ghi nhớ

- `def tên(tham_số):` + thân hàm thụt vào + `return giá_trị`.
- `return` kết thúc hàm; `print` không trả về gì.
- Đối số mặc định làm tham số thành tùy chọn; đối số theo tên giúp lời gọi rõ ràng.
- Xây kết quả lớn từ các hàm phụ nhỏ, đặt tên rõ ràng.
