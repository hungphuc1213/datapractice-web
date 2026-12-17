# Làm việc với file CSV & JSON

Phần lớn dữ liệu bạn nhận được là file CSV xuất ra hoặc JSON trả về từ API. Trong chủ đề này nội dung file được đưa vào hàm dưới dạng chữ, đúng như những gì bạn có sau `open(path).read()` hoặc `response.text`.

## 1. Đọc CSV

```python
import csv
import io

for row in csv.DictReader(io.StringIO(csv_text)):   # với file thật: csv.DictReader(open(path))
    row["qty"] = int(row["qty"])                     # mọi giá trị đều là chữ
```

`DictReader` dùng dòng tiêu đề làm khóa và xử lý được ô có dấu phẩy trong ngoặc kép. Đừng tự tách dòng bằng `","`.

## 2. Ghi các dòng CSV

```python
lines = ["date,orders,revenue"]
for day in sorted(totals):
    lines.append(f"{day},{totals[day][0]},{totals[day][1]}")
```

Với chữ có thể chứa dấu phẩy, hãy dùng `csv.writer` thay vì f-string.

## 3. JSON ↔ Python

| JSON | Python |
|---|---|
| object `{}` | dict |
| array `[]` | list |
| `null` / `true` | `None` / `True` |

```python
import json

order = json.loads(json_text)                 # chữ → Python
order["customer"]["address"]["city"]          # nối khóa để đi sâu vào trong
json.dumps(result, sort_keys=True)            # Python → chữ
```

## 4. Làm phẳng JSON lồng nhau

Một bảng cần mỗi cột một giá trị:

![Làm phẳng JSON lồng nhau](/lessons/pyi-files/flatten-json.svg)

```python
{"order_id": o["order_id"],
 "customer_city": o["customer"]["address"]["city"],
 "voucher_code": o["voucher"]["code"] if o["voucher"] else None}
```

Kiểm tra phần tùy chọn (`voucher` có thể là `null`) trước khi đi vào bên trong.

## 5. Tách list thành nhiều dòng

Một đơn có ba món thành ba dòng: vòng lặp lồng qua đơn, rồi qua món. pandas gọi thao tác này là `explode`.

![Tách list thành nhiều dòng](/lessons/pyi-files/explode-lists.svg)

## 6. Ghép hai nguồn dữ liệu

Nạp phía tra cứu vào một dict, rồi tra từng dòng. `.get` giữ lại các dòng không tìm thấy khóa, giống LEFT JOIN trong SQL:

```python
info = restaurants.get(row["restaurant"], {})
info.get("name")      # None khi không biết nhà hàng
```

Dùng `restaurants[row["restaurant"]]` hoặc lọc bỏ khóa thiếu sẽ hoạt động như INNER JOIN và âm thầm làm mất đơn.

## 7. API có phân trang

API thường trả dữ liệu theo từng trang. Duyệt hết các trang trước khi tổng hợp; chỉ đọc trang đầu là lỗi âm thầm kinh điển.

## Ghi nhớ

- `csv.DictReader` + chuyển kiểu; không tự tách CSV bằng tay.
- `json.loads` / `json.dumps`; null trong JSON là `None`.
- Làm phẳng trường lồng, tách list, ghép bằng tra cứu dict.
- `.get` = left join; kiểm tra đủ mọi trang.
