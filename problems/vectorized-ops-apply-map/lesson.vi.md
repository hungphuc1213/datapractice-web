# Tính toán cột & logic điều kiện

Phần lớn cột phân tích là công thức hoặc quy tắc nghiệp vụ: load factor = hành khách / số ghế, "đúng giờ nếu trễ ≤ 15 phút", "hạng giá theo khoảng giá". pandas có nhiều công cụ; chọn đúng công cụ giúp code ngắn, đúng và nhanh.

Ví dụ `flights`:

| flight_no | aircraft | seats | passengers | distance_km | delay_min | fare |
|---|---|---|---|---|---|---|
| VN101 | A321neo | 200 | 180 | 1150 | 0 | 1.6M |
| VN205 | A350-900 | 305 | 250 | 1700 | 25 | 2.1M |
| VJ311 | A320 | 180 | 90 | 600 | 70 | 0.9M |
| QH402 | B787-9 | 294 | 294 | 2300 | NaN | 2.8M |

## 1. Ưu tiên phép tính vectorized

```python
df["load_factor"] = (df["passengers"] / df["seats"]).round(3)
df["revenue_per_seat_km"] = df["fare"] * df["passengers"] / (df["seats"] * df["distance_km"])
```

Tính theo từng phần tử, không vòng lặp, NaN lan truyền. Đây nên là lựa chọn mặc định.

## 2. Hai kết quả: np.where

![np.where biến một điều kiện thành một trong hai giá trị](/lessons/vectorized-ops-apply-map/np-where.svg)

```python
import numpy as np
df["status"] = np.where(df["delay_min"] <= 15, "on time", "delayed")
```

**Bẫy NaN:** `NaN <= 15` là False, nên QH402 thành "delayed". Nếu delay bị thiếu phải là "unknown", hãy xử lý tường minh (xem np.select) hoặc `.fillna()` trước, theo đúng đề.

## 3. Nhiều kết quả: np.select

```python
conditions = [
    df["delay_min"].isna(),
    df["delay_min"] <= 15,
    df["delay_min"] <= 60,
]
choices = ["unknown", "on time", "late"]
df["status"] = np.select(conditions, choices, default="very late")
```

Giống `CASE` trong SQL: điều kiện đúng đầu tiên thắng, nên thứ tự rất quan trọng. Các lựa chọn nên cùng kiểu (cùng chuỗi hoặc cùng số).

## 4. Tra cứu: map với dict hoặc Series

```python
family = {"A321neo": "A320 family", "A320": "A320 family", "A350-900": "A350", "B787-9": "787"}
df["family"] = df["aircraft"].map(family)
```

- Khóa không có trong dict sẽ thành **NaN**. Thêm `.fillna("Other")` khi đề muốn giá trị mặc định.
- `map` nhận được Series (index = khóa): `df["aircraft"].map(seat_price_by_aircraft)`.
- `replace(dict)` khác: giá trị không có trong dict được giữ nguyên.

## 5. Chia khoảng số: pd.cut và pd.qcut

**cut** = mốc cố định do bạn chọn:

![pd.cut (khoảng đều) và pd.qcut (số lượng đều)](/lessons/vectorized-ops-apply-map/cut-vs-qcut.svg)

```python
df["distance_band"] = pd.cut(
    df["distance_km"],
    bins=[0, 800, 1500, float("inf")],
    labels=["short", "medium", "long"],
    right=True,              # các khoảng (0, 800], (800, 1500], (1500, inf]
)
```

- `right=True` (mặc định) nghĩa là lấy mốc bên phải: 800 là "short". `right=False` cho `[0, 800)`, nên 800 thành "medium".
- Giá trị bằng mốc đầu tiên (0) nằm **ngoài** `(0, 800]` → NaN, trừ khi thêm `include_lowest=True`.

**qcut** = mốc theo phân vị, các nhóm có số lượng bằng nhau:

```python
df["lf_quartile"] = pd.qcut(df["load_factor"], q=4, labels=["Q1", "Q2", "Q3", "Q4"])
```

Nhiều giá trị giống nhau có thể làm hai mốc phân vị trùng nhau; `duplicates="drop"` tránh lỗi nhưng sẽ ra ít nhóm hơn. Kết quả là kiểu `Categorical`; dùng `.astype(str)` nếu đáp án là chuỗi thường.

## 6. Giới hạn: clip

```python
df["compensation"] = (df["delay_min"] - 60).clip(lower=0) * 10_000          # không bao giờ âm
df["capped_comp"]  = df["compensation"].clip(upper=500_000)                  # tối đa 500k
```

`clip` thay cho `np.where(x < 0, 0, x)` và giữ NaN là NaN.

## 7. apply: khi thật sự cần logic tùy biến

```python
def message(row):
    if pd.isna(row["delay_min"]):
        return f"{row['flight_no']}: no data"
    return f"{row['flight_no']}: {int(row['delay_min'])} min late" if row["delay_min"] > 0 else f"{row['flight_no']}: on time"

df["status_message"] = df.apply(message, axis=1)
```

- `axis=1` truyền từng **dòng** (một Series có index là tên cột).
- `Series.apply(func)` truyền từng giá trị của một cột.
- `apply` là vòng lặp Python: ổn với dữ liệu nhỏ hoặc khi ghép chuỗi, chậm với hàng triệu dòng. Ưu tiên công cụ vectorized khi có.

## 8. Ghép chuỗi vectorized

```python
df["label"] = df["flight_no"] + " (" + df["aircraft"] + ")"
df["route"] = df["origin"].str.upper() + "-" + df["destination"].str.upper()
```

Cột số phải chuyển sang chuỗi trước: `df["seats"].astype(str)`.

## 9. Kết hợp các cờ (flag)

```python
df["is_full"] = df["passengers"] >= df["seats"]
df["needs_review"] = df["is_full"] & (df["delay_min"] > 30)
df["flags"] = np.where(df["needs_review"], "review", "")
```

Cột boolean cộng được: `df["is_full"].sum()` = số chuyến kín chỗ; `.mean()` = tỷ lệ.

## Chọn công cụ

| Nhu cầu | Công cụ |
|---|---|
| Công thức | phép tính trên cột |
| 2 kết quả | `np.where` |
| 3+ kết quả | `np.select` |
| Tra giá trị → giá trị | `map` (dict/Series) |
| Khoảng số cố định | `pd.cut` |
| Nhóm đều nhau | `pd.qcut` |
| Chặn dưới / chặn trên | `clip` |
| Còn lại | `apply` (phương án cuối) |

## Checklist

- Đã xử lý NaN trước khi so sánh (np.where / np.select coi NaN là False)?
- Khóa của `map` đầy đủ, hoặc có giá trị mặc định bằng fillna?
- Mốc của `cut`: đóng bên phải hay bên trái, có include_lowest?
- Kết quả Categorical đã chuyển sang str nếu cần?
- Chỉ dùng `apply(axis=1)` khi không có công cụ vectorized phù hợp?
