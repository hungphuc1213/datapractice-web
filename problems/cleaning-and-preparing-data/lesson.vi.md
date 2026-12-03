# Làm sạch dữ liệu với pandas

Những vấn đề bạn đã gặp khi làm sạch bằng SQL đều xuất hiện trong pandas, chỉ khác công cụ: booking bị "gửi lại" nên trùng, rating bị thiếu, tên thành phố gõ mười kiểu, giá lưu dạng `"₫120,000"`, số điện thoại đủ mọi định dạng, nhiều kỹ năng nhồi trong một cột chữ. Làm sạch trước, phân tích sau.

Ví dụ `bookings`:

| booking_id | customer | city | price | phone | status | skills_needed |
|---|---|---|---|---|---|---|
| B1 | An | " ha noi" | "₫120,000" | "0901 234 567" | Done | "electrical; plumbing" |
| B1 | An | " ha noi" | "₫120,000" | "0901 234 567" | Done | "electrical; plumbing" |
| B2 | Binh | "HN" | "95000" | "+84 912-345-678" | done | "Plumbing" |
| B3 | Chi | "Hồ Chí Minh" | NaN | "84 933 111 222" | CANCELED | NaN |

## 1. Kiểm tra dữ liệu

```python
df.info()                              # kiểu dữ liệu, số giá trị khác null
df.isna().sum()                        # số ô thiếu mỗi cột
df["status"].value_counts(dropna=False)
df.duplicated().sum()                  # số dòng trùng hoàn toàn
df["booking_id"].duplicated().sum()    # số khóa bị trùng
```

## 2. Dữ liệu trùng

```python
df = df.drop_duplicates()                                   # trùng hoàn toàn
df = df.drop_duplicates(subset=["booking_id"], keep="last") # một dòng mỗi khóa, lấy lần xuất hiện cuối
```

Để giữ phiên bản mới nhất **theo thời gian**, sắp xếp trước:

```python
df = df.sort_values("sent_at").drop_duplicates("booking_id", keep="last")
```

`keep="first"` / `"last"` / `False` (bỏ mọi bản sao).

## 3. Giá trị thiếu

```python
df["rating"] = df["rating"].fillna(df["rating"].median())                         # một giá trị chung
df["rating"] = df["rating"].fillna(df.groupby("service")["rating"].transform("mean"))  # theo từng nhóm
df = df.dropna(subset=["price"])                                                 # bỏ dòng
```

`groupby(...).transform("mean")` trả về giá trị **khớp với từng dòng**, nên điền được mỗi dòng bằng trung bình của chính nhóm nó. Điền hay bỏ là do đề quyết định; làm tròn giá trị điền nếu đề yêu cầu.

## 4. Chuẩn hóa chuỗi với .str

```python
df["city"] = (
    df["city"].str.strip()
              .str.lower()
              .str.replace(r"\s+", " ", regex=True)
)
city_map = {"ha noi": "Hanoi", "hn": "Hanoi", "hồ chí minh": "HCMC", "hcm": "HCMC", "sai gon": "HCMC"}
df["city"] = df["city"].replace(city_map)
```

- Luôn `strip` + `lower` trước khi map; nếu không `" Ha Noi"` sẽ không khớp khóa.
- `replace(dict)` giữ nguyên giá trị lạ; `map(dict)` biến chúng thành NaN. Chọn có chủ đích.
- `.str.title()` viết hoa chữ cái đầu mỗi từ.

## 5. Số lưu dạng chữ

```python
df["price"] = pd.to_numeric(
    df["price"].astype(str).str.replace(r"[^\d.]", "", regex=True),
    errors="coerce",
)
```

`"₫120,000"` → `120000`; giá trị không đọc được thành NaN (`errors="coerce"`) thay vì làm chương trình lỗi. Kiểm tra bằng `df["price"].isna().sum()` để biết bao nhiêu giá trị không chuyển được.

Giá trị có nháy (`'"95000"'`) cũng được xử lý bởi regex đó. Nếu dấu thập phân là dấu phẩy (`"95,5"`), đổi nó thành dấu chấm trước.

## 6. Tách thông tin bằng regex

```python
# '2 units, urgent' → units = 2, urgent = True
df["units"]  = df["note"].str.extract(r"(\d+)\s*units?", expand=False).astype(float)
df["urgent"] = df["note"].str.contains(r"\burgent\b", case=False, na=False)
```

- `str.extract` trả về **nhóm bắt đầu tiên** `( … )`; dòng không khớp nhận NaN.
- `\b` = ranh giới từ: `\burgent\b` khớp "urgent" và "URGENT!" nhưng không khớp "urgently" hay "nonurgent".
- Số điện thoại: giữ lại chữ số, rồi chuẩn hóa đầu số:

```python
digits = df["phone"].str.replace(r"\D", "", regex=True)          # '84912345678'
df["phone"] = "0" + digits.str[-9:]                              # '0912345678' (9 số cuối)
```

## 7. Chuẩn hóa nhóm phân loại

```python
status_map = {"done": "completed", "completed": "completed", "canceled": "cancelled", "cancelled": "cancelled"}
df["status"] = df["status"].str.strip().str.lower().map(status_map).fillna("other")
counts = df["status"].value_counts().rename_axis("status").reset_index(name="bookings")
```

`value_counts()` trả về Series; `rename_axis(...).reset_index(name=...)` biến nó thành DataFrame hai cột gọn gàng.

## 8. Ô chứa nhiều giá trị: split + explode

![Tách ô nhiều giá trị rồi explode thành nhiều dòng](/lessons/cleaning-and-preparing-data/split-explode.svg)

```python
skills = (
    df.assign(skill=df["skills_needed"].str.lower().str.split(r"\s*;\s*"))
      .explode("skill")
)
electricians = skills.loc[skills["skill"].str.strip() == "electrical", "booking_id"].unique()
```

`str.split` cho mỗi dòng một list; `explode` biến mỗi phần tử của list thành một dòng riêng (NaN vẫn là một dòng NaN). So sánh chính xác từng token sau khi tách, thay vì `str.contains("electric")` vốn cũng khớp nhầm "non-electrical".

## 9. Kiểu dữ liệu và ngày tháng

```python
df["booked_at"] = pd.to_datetime(df["booked_at"], errors="coerce", dayfirst=True)
df["is_billable"] = df["status"].eq("completed") & df["price"].gt(0)
df["qty"] = df["qty"].astype("Int64")   # cột số nguyên cho phép NaN
```

## 10. Pipeline làm sạch

![Quy trình làm sạch dữ liệu theo từng bước](/lessons/cleaning-and-preparing-data/cleaning-pipeline.svg)

```python
def solve(bookings):
    df = bookings.drop_duplicates().copy()
    df["city"] = df["city"].str.strip().str.lower().replace(city_map)
    df["price"] = pd.to_numeric(df["price"].astype(str).str.replace(r"[^\d.]", "", regex=True), errors="coerce")
    df = df[df["status"].str.lower().str.strip().eq("done")]
    return (df.groupby("city", as_index=False)["price"].sum()
              .rename(columns={"price": "revenue"})
              .sort_values("revenue", ascending=False, ignore_index=True))
```

Dùng `.copy()` sau khi lọc nếu bạn sẽ sửa kết quả, để tránh `SettingWithCopyWarning`.

## Checklist

- Trùng hoàn toàn hay một dòng mỗi khóa (sort + keep)?
- Điền hay bỏ giá trị thiếu đúng như đề (giá trị chung hay theo nhóm)?
- strip + lower trước khi map; chọn replace hay map có chủ đích?
- Số dạng chữ được tách bằng regex + `to_numeric(errors="coerce")`?
- Ô nhiều giá trị được split và explode, rồi so khớp chính xác từng token?
