# GroupBy & tổng hợp dữ liệu chuyên sâu

`groupby` là `GROUP BY` của pandas, xây trên ý tưởng **split → apply → combine**: chia dòng thành nhóm, áp hàm lên từng nhóm, ghép kết quả lại. Chủ đề này xoay quanh việc biết mình cần bước apply *nào* (aggregate, transform hay filter).

Ví dụ `orders`:

| order_id | seller | category | amount | voucher | status | month |
|---|---|---|---|---|---|---|
| 1 | S1 | phone | 500 | V10 | delivered | 2026-01 |
| 2 | S1 | case | 20 | NaN | delivered | 2026-01 |
| 3 | S1 | phone | 450 | NaN | returned | 2026-02 |
| 4 | S2 | case | 25 | V10 | delivered | 2026-01 |
| 5 | S2 | case | 30 | NaN | delivered | 2026-02 |

## 1. Aggregate: mỗi nhóm một dòng

![groupby: tách nhóm, tính toán, gộp lại](/lessons/groupby-split-apply-combine/split-apply-combine.svg)

```python
df.groupby("category")["amount"].sum()                        # Series có index là category
df.groupby("category", as_index=False)["amount"].sum()        # DataFrame có cột category
df.groupby(["seller", "category"], as_index=False)["amount"].sum()
```

`as_index=False` (hoặc `.reset_index()`) cho bạn các cột bình thường, đúng dạng checker mong đợi.

## 2. Named aggregation: nhiều chỉ số, tên gọn

```python
scorecard = df.groupby("seller", as_index=False).agg(
    orders=("order_id", "count"),
    revenue=("amount", "sum"),
    avg_order=("amount", "mean"),
    categories=("category", "nunique"),
    first_month=("month", "min"),
)
```

Cú pháp là `tên_mới=(cột, hàm)`. Không bị cột MultiIndex, không phải đổi tên sau đó.

## 3. count và size

```python
df.groupby("seller")["voucher"].count()   # số voucher khác null mỗi seller: S1 1, S2 1
df.groupby("seller").size()               # số dòng mỗi seller:              S1 3, S2 2
```

`count` bỏ qua NaN, `size` đếm mọi dòng (giống `COUNT(col)` và `COUNT(*)`).

## 4. Tỷ trọng trong nhóm

"Tỷ trọng mỗi status trong đơn của một seller":

```python
counts = df.groupby(["seller", "status"]).size().reset_index(name="n")
counts["share"] = counts["n"] / counts.groupby("seller")["n"].transform("sum")
```

Hoặc viết thẳng: `df.groupby("seller")["status"].value_counts(normalize=True)`.

## 5. transform: giá trị của nhóm trên từng dòng

`transform` trả về kết quả **có cùng index với đầu vào**, nên gán lại được thành cột:

![agg và transform](/lessons/groupby-split-apply-combine/agg-vs-transform.svg)

```python
df["seller_total"] = df.groupby("seller")["amount"].transform("sum")
df["share_of_seller"] = df["amount"] / df["seller_total"]
df["cat_avg"] = df.groupby("category")["amount"].transform("mean")
above = df[df["amount"] > df["cat_avg"]]          # đơn cao hơn trung bình category của nó
```

Một dòng thay cho "tổng hợp rồi merge ngược lại". Tương đương SQL: `SUM(amount) OVER (PARTITION BY seller)`.

Các transform hay dùng khác: `"rank"`, `"cumsum"`, `"count"`, `lambda s: s - s.mean()`.

## 6. filter: giữ hoặc bỏ cả nhóm

```python
active = df.groupby("seller").filter(lambda g: len(g) >= 3)    # seller có ≥ 3 đơn, giữ mọi dòng của họ
```

Hàm nhận DataFrame của từng nhóm và trả về True/False. Giống `HAVING` trong SQL nhưng giữ nguyên các dòng gốc. Cách vectorized thường nhanh hơn:

```python
active = df[df.groupby("seller")["order_id"].transform("count") >= 3]
```

## 7. Dòng tốt nhất mỗi nhóm: idxmax / sort + head

"Category doanh thu cao nhất của mỗi seller":

```python
rev = df.groupby(["seller", "category"], as_index=False)["amount"].sum()
top = rev.loc[rev.groupby("seller")["amount"].idxmax()]        # mỗi seller một dòng
```

`idxmax` trả về nhãn index của giá trị lớn nhất đầu tiên, nên khi đồng hạng sẽ giữ dòng đứng trước theo thứ tự hiện tại. Muốn kiểm soát đồng hạng, sắp xếp trước rồi dùng `head`:

```python
top = (rev.sort_values(["seller", "amount", "category"], ascending=[True, False, True])
          .groupby("seller").head(1))
```

`groupby(...).head(n)` = top-n mỗi nhóm sau khi sắp xếp.

## 8. Nhiều khóa và xoay kết quả

```python
by_cat_month = df.groupby(["category", "month"])["amount"].sum().unstack(fill_value=0)
```

`unstack` chuyển tầng index cuối (month) thành cột, tạo pivot table nhanh. `fill_value=0` điền các tổ hợp không có đơn.

Khi dữ liệu có cột ngày thay vì cột tháng, hãy tạo khóa tháng trước (ngày giờ được học kỹ ở chủ đề 7):

```python
df["month"] = df["order_date"].dt.strftime("%Y-%m")   # 2026-01-15 -> "2026-01"
```

## 9. Khóa NaN và kiểu category

- Dòng có khóa nhóm là NaN mặc định bị **bỏ**. Dùng `groupby(col, dropna=False)` để giữ chúng thành một nhóm riêng.
- Gom theo cột Categorical có thể sinh dòng cho category không dùng tới; truyền `observed=True` để tránh.

## 10. Tổng hợp lại: báo cáo theo tier

```python
def solve(orders, sellers):
    df = orders.merge(sellers[["seller", "tier"]], on="seller", how="left")
    report = df.groupby("tier", as_index=False).agg(
        sellers=("seller", "nunique"),
        orders=("order_id", "count"),
        revenue=("amount", "sum"),
        return_rate=("status", lambda s: (s == "returned").mean()),
    )
    report["return_rate"] = report["return_rate"].round(3)
    return report.sort_values("revenue", ascending=False, ignore_index=True)
```

## Checklist trước khi nộp bài

- Cần mỗi nhóm một dòng (agg), mỗi dòng gốc một giá trị (transform) hay giữ/bỏ cả nhóm (filter)?
- Có `as_index=False` / `reset_index()` để khóa là cột?
- `count` (khác null), `size` (số dòng) hay `nunique` (số giá trị khác nhau)?
- Đồng hạng ở idxmax / head đã xử lý bằng sort tường minh?
- Khóa NaN: mặc định bị bỏ, dùng `dropna=False` nếu phải giữ.
