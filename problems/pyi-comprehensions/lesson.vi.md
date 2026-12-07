# Comprehension & cách lặp kiểu Python

Ở khóa Beginner bạn tạo list bằng vòng lặp, một list rỗng và `append`. Code Python trình độ Intermediate diễn đạt điều đó trong một dòng dễ đọc. Chủ đề này giúp bạn viết vòng lặp theo cách các analyst giàu kinh nghiệm vẫn đọc.

## 1. List comprehension

![Vòng lặp và list comprehension](/lessons/pyi-comprehensions/comprehension.svg)

```python
prices = [120000, 89000, 450000]

with_vat = []
for p in prices:
    with_vat.append(round(p * 1.1))

with_vat = [round(p * 1.1) for p in prices]   # cùng kết quả
```

Đọc từ trái sang phải: *"giá có VAT đã làm tròn, cho mỗi p trong prices"*. Thêm điều kiện lọc ở cuối:

```python
cheap = [p for p in prices if p < 100000]
```

## 2. Dict và set comprehension

```python
price_of = {p["sku"]: p["price"] for p in products}          # dict
brands = {p["brand"] for p in products}                      # set: không trùng lặp
```

## 3. zip: đi song song hai list

![Ghép hai list bằng zip](/lessons/pyi-comprehensions/zip.svg)

```python
skus = ["G001", "G002"]
prices = [120000, 89000]
dict(zip(skus, prices))      # {'G001': 120000, 'G002': 89000}
```

Đừng viết `{s: p for s in skus for p in prices}`: hai mệnh đề `for` ghép *mọi* sku với *mọi* giá.

## 4. Sắp xếp bằng key

`sorted(items, key=...)` sắp theo giá trị mà hàm key trả về. Tuple sắp theo nhiều tiêu chí lần lượt; đặt dấu trừ trước số để sắp giảm dần:

```python
best = sorted(products, key=lambda p: (-p["rating"], p["price"]))   # điểm cao→thấp, rồi rẻ hơn trước
```

`reverse=True` đảo *mọi* tiêu chí, thường không đúng ý bạn khi có giá trị bằng nhau.

## 5. any và all

```python
all(o["paid"] for o in orders)        # True nếu mọi đơn đã thanh toán
any(not o["shipped"] for o in orders) # True nếu có ít nhất một đơn chưa giao
```

Chúng nhận một generator (comprehension trong ngoặc tròn) và dừng ngay khi biết câu trả lời.

## 6. Comprehension lồng nhau

Các mệnh đề `for` xuất hiện theo đúng thứ tự như vòng lặp lồng:

```python
lines = [(o["id"], item) for o in orders for item in o["items"].split(";")]
```

Nếu comprehension cần hơn hai mệnh đề `for` hoặc điều kiện dài, vòng lặp thường sẽ rõ ràng hơn.

## 7. Đếm trong comprehension

```python
in_stock = sum(1 for p in products if p["stock"] > 0)
```

## Ghi nhớ

- `[biểu_thức for x in xs if đk]`, `{k: v for ...}`, `{x for ...}`.
- `zip` ghép phần tử theo vị trí.
- Sắp bằng khóa tuple; đặt dấu trừ trước số để sắp giảm dần.
- `any` / `all` / `sum(1 for ...)` trả lời câu hỏi về một tập dữ liệu trong một dòng.
