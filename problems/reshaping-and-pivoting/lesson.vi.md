# Pivot table & xoay chiều dữ liệu

Cùng một dữ liệu có thể ở dạng **dài** (mỗi quan sát một dòng) hoặc **rộng** (mỗi đối tượng một dòng, mỗi loại một cột). Phân tích và vẽ biểu đồ thường cần dạng dài; báo cáo và bảng kiểu Excel cần dạng rộng. Reshape là chuyển qua lại giữa hai dạng này.

Ví dụ `visits` (dạng dài):

| member_id | gym | class_type | week | visits |
|---|---|---|---|---|
| M1 | D1 | yoga | 2026-W10 | 2 |
| M1 | D1 | hiit | 2026-W10 | 1 |
| M2 | D1 | yoga | 2026-W11 | 3 |
| M3 | D3 | spin | 2026-W10 | 2 |

## 1. pivot_table: gom nhóm + trải cột trong một lệnh

![pivot_table: từ dữ liệu dạng long sang ma trận có dòng tổng](/lessons/reshaping-and-pivoting/pivot-table.svg)

```python
pt = pd.pivot_table(
    visits,
    index="gym",            # dòng
    columns="class_type",   # cột mới
    values="visits",        # cột cần tổng hợp
    aggfunc="sum",          # mặc định là "mean"!
    fill_value=0,           # tổ hợp trống → 0
)
```

| gym | hiit | spin | yoga |
|---|---|---|---|
| D1 | 1 | 0 | 5 |
| D3 | 0 | 2 | 0 |

- `aggfunc` mặc định là **mean**: quên khai báo là lỗi sai kinh điển.
- Kết quả có `gym` là index và `class_type` là tên của hàng cột. Để trả về DataFrame phẳng:

```python
pt = pt.reset_index()
pt.columns.name = None          # bỏ nhãn "class_type" phía trên các cột
```

- Nhiều hàm: `aggfunc=["sum", "mean"]` cho cột MultiIndex; làm phẳng bằng
  `pt.columns = [f"{a}_{b}" for a, b in pt.columns]`.

### Dòng/cột tổng với margins

```python
pd.pivot_table(visits, index="gym", columns="class_type", values="visits",
               aggfunc="sum", fill_value=0, margins=True, margins_name="Total")
```

Thêm dòng và cột `Total` được tính từ **dữ liệu gốc** (với mean, ô tổng là trung bình toàn bộ, không phải trung bình của các trung bình).

## 2. pivot: đổi hình dạng, không tổng hợp

```python
wide = weekly.pivot(index="gym", columns="week", values="visits")
```

`pivot` chỉ sắp xếp lại; nếu cặp (gym, week) xuất hiện hai lần sẽ báo lỗi "Index contains duplicate entries". Hãy tổng hợp trước hoặc dùng `pivot_table`.

## 3. melt: rộng → dài

Khảo sát lưu dạng rộng:

![melt và pivot: wide ↔ long](/lessons/reshaping-and-pivoting/melt-pivot.svg)

| member_id | gym | score_staff | score_clean | score_equipment |
|---|---|---|---|---|
| M1 | D1 | 4 | 5 | 3 |

```python
long = survey.melt(
    id_vars=["member_id", "gym"],                  # các cột giữ nguyên
    value_vars=["score_staff", "score_clean", "score_equipment"],
    var_name="aspect",
    value_name="score",
)
long["aspect"] = long["aspect"].str.removeprefix("score_")
```

| member_id | gym | aspect | score |
|---|---|---|---|
| M1 | D1 | staff | 4 |
| M1 | D1 | clean | 5 |
| M1 | D1 | equipment | 3 |

Giờ "điểm trung bình theo gym và khía cạnh" chỉ là `groupby(["gym", "aspect"])["score"].mean()`.

## 4. stack / unstack: di chuyển tầng index

```python
s = visits.groupby(["gym", "week"])["visits"].sum()   # Series có index 2 tầng
grid = s.unstack("week", fill_value=0)                # week → cột
back = grid.stack()                                   # cột → tầng index bên trong
```

`unstack` = pivot tầng index cuối (hoặc tầng được chỉ định); `stack` = ngược lại. Hữu ích để tìm, ví dụ, tuần tốt nhất của mỗi gym: `grid.idxmax(axis=1)`.

## 5. crosstab: đếm tổ hợp

```python
pd.crosstab(members["gym"], members["main_class"])                       # số lượng
pd.crosstab(members["gym"], members["main_class"], normalize="index")    # tỷ trọng theo dòng (mỗi dòng cộng = 1)
pd.crosstab(members["gym"], members["main_class"], margins=True)
```

`normalize="index"` → tỷ trọng trong từng dòng, `"columns"` → trong từng cột, `True` → so với tổng toàn bảng.

## 6. Ô chứa list: explode

```python
# goals = "lose weight, build muscle"
g = members.assign(goal=members["goals"].str.split(r",\s*")).explode("goal")
g["goal"] = g["goal"].str.strip().str.lower()
g["goal"].value_counts()
```

## 7. Cột one-hot: get_dummies

```python
dummies = members["goals"].str.get_dummies(sep=", ")     # mỗi mục tiêu một cột 0/1
members = members.join(dummies)

pd.get_dummies(members["main_class"], prefix="class", dtype=int)
```

`str.get_dummies(sep=…)` xử lý trực tiếp ô nhiều giá trị. Truyền `dtype=int` cho `pd.get_dummies` nếu cần 0/1 thay vì True/False.

## 8. Pivot theo tuần

```python
visits["week"] = visits["visited_at"].dt.to_period("W-SUN").dt.start_time.dt.date
weekly = visits.pivot_table(index="gym", columns="week", values="member_id",
                            aggfunc="count", fill_value=0)
```

Đếm dòng bằng `aggfunc="count"` trên một cột không null bất kỳ, hoặc `"nunique"` để đếm số member khác nhau.

## 9. Định dạng báo cáo cuối

```python
def solve(visits, members):
    df = visits.merge(members[["member_id", "segment"]], on="member_id", how="left")
    out = (df.pivot_table(index="segment", columns="class_type", values="visits",
                          aggfunc="sum", fill_value=0)
             .reset_index())
    out.columns.name = None
    return out[["segment", "hiit", "spin", "yoga"]]       # cố định thứ tự cột
```

Cột của pivot được sắp theo bảng chữ cái; hãy sắp lại tường minh cho khớp đề.

## Checklist

- Đã khai báo `aggfunc` (mặc định là mean)?
- `fill_value=0` cho tổ hợp trống nếu đề muốn số 0?
- `reset_index()` + `columns.name = None` để kết quả phẳng; cột MultiIndex đã làm phẳng?
- Chỉ dùng `pivot` khi khóa không trùng; nếu không thì `pivot_table`.
- melt với `id_vars` đúng; nhãn đã làm sạch (bỏ tiền tố)?
- crosstab normalize = index / columns / toàn bảng đúng yêu cầu.
