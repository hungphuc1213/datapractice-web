# Dictionary & set

Dictionary ánh xạ **khóa** tới **giá trị**: mã sản phẩm tới giá, nhóm hàng tới doanh thu, khách hàng tới hồ sơ. Set chứa các giá trị không trùng. Cùng nhau chúng giúp tra cứu, đếm và gom nhóm — phần cốt lõi của mọi báo cáo.

## 1. Dictionary

![Khóa và giá trị của dictionary](/lessons/pyb-dicts/dict-pairs.svg)

```python
prices = {"RICE5": 120000, "OIL1": 65000}
prices["RICE5"]               # 120000
prices["SALT"]                # KeyError: khóa không tồn tại
prices.get("SALT", 0)         # 0: giá trị mặc định thay vì lỗi
prices["SALT"] = 8000         # thêm mới hoặc ghi đè
"OIL1" in prices              # True (kiểm tra trong các khóa)
len(prices)                   # 3
```

Khóa không trùng và thường là chuỗi hoặc số. Từ Python 3.7, dict giữ **thứ tự thêm vào**.

## 2. Duyệt một dict

```python
for sku in prices:                 # các khóa
    ...
for sku, price in prices.items():  # khóa và giá trị cùng lúc
    ...
list(prices.values())              # các giá trị
```

## 3. Đếm và gom nhóm

Đếm là mẫu phổ biến nhất:

![Đếm phần tử bằng dictionary](/lessons/pyb-dicts/counting.svg)

```python
counts = {}
for item in items:
    counts[item] = counts.get(item, 0) + 1
```

Tổng theo nhóm làm tương tự:

```python
totals = {}
for o in orders:
    totals[o["category"]] = totals.get(o["category"], 0) + o["qty"] * o["price"]
```

Lỗi hay gặp là `counts[item] = 1` (ghi đè) thay vì cộng thêm 1.

Gom các phần tử vào list:

```python
groups = {}
for sku, cat in catalog.items():
    if cat not in groups:
        groups[cat] = []
    groups[cat].append(sku)
```

## 4. Dict lồng nhau

Giá trị có thể lại là một dict — một bản ghi nhỏ:

```python
profile = {"C01": {"orders": 3, "total": 950000, "top_category": "drinks"}}
profile["C01"]["total"]      # 950000
```

## 5. Sắp xếp một dict

Dict không tự sắp xếp, nhưng bạn có thể tạo dict mới theo thứ tự cần:

```python
{k: totals[k] for k in sorted(totals)}                          # theo khóa
dict(sorted(totals.items(), key=lambda kv: -kv[1]))             # theo giá trị, lớn trước
```

## 6. Set

```python
march = {"C01", "C02", "C05"}
april = {"C02", "C05", "C09"}
march & april     # {'C02', 'C05'}  giao: có ở cả hai
april - march     # {'C09'}         hiệu: khách mới
march - april     # {'C01'}         khách rời đi
march | april     # hợp: có ở ít nhất một bên
len(set(ids))     # số giá trị không trùng
```

Set không có thứ tự và không có phần trùng; phép kiểm `x in s` rất nhanh.

## Ghi nhớ

- `d[key]` lỗi khi thiếu khóa; `d.get(key, default)` thì không.
- `counts[k] = counts.get(k, 0) + 1` để đếm; cùng mẫu đó để cộng tổng theo nhóm.
- `.items()` duyệt khóa và giá trị cùng lúc.
- Set loại phần trùng và so sánh các nhóm bằng `&`, `-`, `|`.
