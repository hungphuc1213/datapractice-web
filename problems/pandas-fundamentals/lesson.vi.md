# pandas cơ bản: chọn, lọc & sắp xếp

pandas là thư viện Python mà analyst dùng để làm việc với bảng. **DataFrame** là một bảng (dòng × cột có tên); **Series** là một cột. Trong mọi bài của khóa này bạn viết hàm `solve(...)` nhận mỗi bảng đầu vào là một DataFrame và **trả về một DataFrame**. Checker so sánh các cột và giá trị bạn trả về với kết quả mong đợi.

```python
import pandas as pd

def solve(menu_items):
    result = menu_items[["name", "price"]]
    return result
```

Ví dụ `menu_items`:

| item_id | name | category | size | price | calories | is_decaf |
|---|---|---|---|---|---|---|
| 1 | Espresso | coffee | S | 35000 | 5 | False |
| 2 | Caffe Latte | coffee | L | 55000 | 190 | False |
| 3 | Green Tea | tea | L | 40000 | NaN | False |
| 4 | Decaf Latte | coffee | M | 52000 | 150 | True |
| 5 | Cold Brew | coffee | L | 50000 | 10 | False |

## 1. Xem dữ liệu

![Cấu trúc một DataFrame: index, cột, dòng và một Series](/lessons/pandas-fundamentals/df-anatomy.svg)

```python
df.head()          # 5 dòng đầu
df.shape           # (5, 7)
df.dtypes          # kiểu của từng cột
df.info()          # kiểu + số giá trị khác null
df.describe()      # count, mean, min, các tứ phân vị, max của cột số
df["category"].value_counts()   # coffee 4, tea 1
```

## 2. Chọn cột

```python
df["price"]                     # một Series
df[["name", "price"]]           # một DataFrame (chú ý hai lớp ngoặc vuông)
df.rename(columns={"name": "item_name"})
```

**Thứ tự** cột của kết quả là thứ tự trong list bạn truyền vào. Đặt tên cột đúng như đề yêu cầu.

## 3. Lọc dòng bằng boolean mask

So sánh trên một cột tạo ra Series True/False; đặt nó trong `[]` sẽ giữ các dòng True.

![Lọc dòng bằng boolean mask](/lessons/pandas-fundamentals/boolean-mask.svg)

```python
df[df["price"] <= 50000]
df[(df["category"] == "tea") | (df["size"] == "L")]
df[(df["category"] == "coffee") & ~df["is_decaf"]]
```

- Dùng `&` (và), `|` (hoặc), `~` (phủ định), **không** dùng từ khóa Python `and`/`or`/`not`.
- Bọc mỗi điều kiện trong ngoặc: `&` được tính trước `==`.
- `df["category"].isin(["tea", "cold brew"])` = `IN` trong SQL.
- `df["price"].between(40000, 55000)` mặc định bao gồm cả hai đầu.

## 4. loc và iloc

![loc chọn theo nhãn, iloc chọn theo vị trí](/lessons/pandas-fundamentals/loc-iloc.svg)

```python
df.loc[df["price"] > 50000, ["name", "price"]]   # dòng theo điều kiện/nhãn, cột theo tên
df.iloc[0:3, 0:2]                                 # dòng/cột theo vị trí (không lấy đầu cuối)
```

`loc` theo nhãn (đầu cuối của slice **được** lấy); `iloc` theo vị trí (không lấy đầu cuối). Ưu tiên `loc` để lọc và chọn cột trong một bước; nó cũng tránh cảnh báo "SettingWithCopy" khi gán giá trị:

```python
df.loc[df["size"] == "L", "price"] = df["price"] * 1.1
```

## 5. Giá trị thiếu: NaN

```python
df["calories"].isna()            # True ở ô bị thiếu
df[df["calories"].isna()]        # Green Tea
df["calories"].notna()
df["calories"].fillna(0)
df.dropna(subset=["calories"])
```

`NaN == NaN` là False, nên đừng bao giờ kiểm tra `df["calories"] == None`. Các phép tổng hợp (`mean`, `sum`) mặc định bỏ qua NaN, giống SQL.

## 6. Lọc chuỗi với .str

```python
df[df["name"].str.contains("Latte", case=False)]
df[df["name"].str.startswith("Caffe")]
df["name"].str.lower()
```

`str.contains` mặc định coi mẫu là biểu thức chính quy; truyền `regex=False` khi tìm chuỗi thường có ký tự đặc biệt. Nếu cột có NaN, thêm `na=False`.

## 7. Cột mới (vectorized)

Phép tính trên cả cột rất nhanh và không cần vòng lặp:

```python
df["price_with_tax"] = (df["price"] * 1.08).round(0)
df["price_per_100kcal"] = df["price"] / df["calories"] * 100
```

Chia cho 0 ra `inf`; chia cho NaN ra NaN. Nếu đề muốn NaN thay vì inf: `.replace([np.inf, -np.inf], np.nan)`.

`df.assign(...)` trả về DataFrame mới, tiện để viết chuỗi thao tác:

```python
result = df.assign(price_k=lambda d: d["price"] / 1000)[["name", "price_k"]]
```

## 8. Sắp xếp và top-N

```python
df.sort_values("price", ascending=False)
df.sort_values(["category", "price"], ascending=[True, False])
df.nlargest(3, "price", keep="all")    # top 3, giữ các giá trị bằng nhau ở vị trí thứ 3
```

`keep="all"` có thể trả về nhiều hơn 3 dòng khi có đồng hạng; `keep="first"` trả về đúng 3. Đọc kỹ đề.

Sau khi lọc/sắp xếp, `reset_index(drop=True)` cho index sạch 0..n-1.

## 9. Ngày tháng

```python
df["ordered_at"] = pd.to_datetime(df["ordered_at"])
df[(df["ordered_at"] >= "2026-02-01") & (df["ordered_at"] < "2026-02-08")]
df["ordered_at"].dt.day_name()
```

Chuyển chuỗi sang datetime **trước** khi so sánh, nếu không bạn đang so sánh chuỗi.

## Checklist

- Trả về DataFrame có đúng các cột được yêu cầu, đúng thứ tự?
- Điều kiện nối bằng `&`/`|` và mỗi điều kiện nằm trong ngoặc?
- NaN được kiểm tra bằng `isna()` / `notna()`?
- Chiều sắp xếp và quy tắc đồng hạng (`keep=`) đúng đề?
- `reset_index(drop=True)` nếu không muốn giữ index cũ?
