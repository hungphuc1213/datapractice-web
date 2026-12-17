# Kết hợp bảng: merge, join & concat

`merge` là JOIN của pandas; `concat` là UNION ALL. Kiến thức ở chủ đề join trong SQL áp dụng trực tiếp: xác định dòng nào phải giữ, kiểm tra khóa, và cảnh giác số dòng tăng vọt.

Bảng ví dụ:

`sessions` (user xem gì)

| session_id | user_id | title_id | minutes | device |
|---|---|---|---|---|
| 1 | U1 | T1 | 40 | tv |
| 2 | U1 | T2 | 15 | mobile |
| 3 | U2 | T1 | 60 | tv |
| 4 | U9 | T3 | 20 | mobile |

`users`: U1 (basic), U2 (premium), U3 (basic). `titles`: T1 Drama, T2 Comedy, T4 Docu.

## 1. merge cơ bản

![Các kiểu join: inner, left, right, outer](/lessons/combining-dataframes/join-types.svg)

```python
df = sessions.merge(titles, on="title_id", how="inner")
```

| how | giữ lại | SQL |
|---|---|---|
| `"inner"` (mặc định) | chỉ khóa khớp | INNER JOIN |
| `"left"` | mọi dòng bên trái | LEFT JOIN |
| `"right"` | mọi dòng bên phải | RIGHT JOIN |
| `"outer"` | mọi thứ ở cả hai bên | FULL OUTER JOIN |
| `"cross"` | mọi tổ hợp | CROSS JOIN |

Mặc định là **inner**: quên `how="left"` sẽ âm thầm làm mất các dòng không khớp.

## 2. Khóa khác tên: left_on / right_on

```python
df = sessions.merge(users, left_on="user_id", right_on="id", how="left").drop(columns="id")
```

Cả hai cột khóa đều được giữ; bỏ cột bạn không cần.

## 3. Nhiều khóa

```python
ratings.merge(watch_time, on=["user_id", "title_id"], how="inner")
```

Nếu chỉ merge theo `user_id`, mỗi rating của user sẽ ghép với mọi title họ đã xem: sai và phình to.

## 4. Anti-join với indicator

"User chưa từng xem gì":

```python
m = users.merge(sessions[["user_id"]].drop_duplicates(), on="user_id", how="left", indicator=True)
never = m.loc[m["_merge"] == "left_only", ["user_id", "plan"]]          # U3
```

`indicator=True` thêm cột `_merge`: `"both"`, `"left_only"`, `"right_only"`. "Session mồ côi" (session có user không tồn tại) là các dòng `right_only` khi merge theo chiều ngược lại, hoặc đơn giản:

```python
orphans = sessions[~sessions["user_id"].isin(users["user_id"])]      # session 4 (U9)
```

## 5. Giữ mọi đối tượng, điền số 0

"Số phút xem của mọi title, kể cả title chưa ai xem":

```python
mins = sessions.groupby("title_id", as_index=False)["minutes"].sum()
out = titles.merge(mins, on="title_id", how="left")
out["minutes"] = out["minutes"].fillna(0).astype(int)                 # T4 → 0
```

Công thức: **tổng hợp bảng giao dịch trước → left-merge vào danh sách đầy đủ → fillna(0)**.

## 6. Cột trùng tên: suffixes

Nếu cả hai bảng có cột `rating`, pandas đổi tên thành `rating_x`, `rating_y`. Hãy tự đặt tên:

```python
title_avg.merge(genre_avg, on="genre", suffixes=("_title", "_genre"))
# các cột: rating_title, rating_genre
```

## 7. Kiểm tra quan hệ khóa

Khóa bị trùng sẽ nhân số dòng, y hệt fan-out trong SQL:

```python
sessions.merge(users, on="user_id", how="left", validate="many_to_one")
```

`validate` báo lỗi nếu `users` có user_id bị trùng. Ngoài ra hãy so `len()` trước và sau khi left merge: số dòng không được tăng khi bảng bên phải là bảng tra cứu.

## 8. concat: xếp chồng bảng

![concat nối thêm dòng, merge ghép thêm cột](/lessons/combining-dataframes/concat-vs-merge.svg)

```python
mobile["device"] = "mobile"
tv["device"] = "tv"
all_sessions = pd.concat([mobile, tv], ignore_index=True)
```

- Cột được căn **theo tên**; cột thiếu ở bảng nào thì ở đó thành NaN.
- `ignore_index=True` tạo index mới 0..n-1 (nếu không index sẽ bị lặp).
- `axis=1` đặt các bảng cạnh nhau theo index; khi ghép theo khóa nên dùng `merge`.
- Dòng trùng được giữ (như UNION ALL); chỉ thêm `.drop_duplicates()` khi đề yêu cầu.

## 9. combine_first: lấp chỗ trống từ nguồn khác

```python
# Plan lấy từ bảng CRM, thiếu thì lấy từ bảng billing
crm = crm.set_index("user_id")
billing = billing.set_index("user_id")
plans = crm["plan"].combine_first(billing["plan"]).reset_index()
```

Giá trị của đối tượng thứ nhất được ưu tiên; NaN được lấp từ đối tượng thứ hai; index là hợp của cả hai.

## 10. Góc nhìn 360°

```python
def solve(users, sessions, ratings):
    watch = sessions.groupby("user_id", as_index=False).agg(
        sessions=("session_id", "count"), minutes=("minutes", "sum"))
    rate = ratings.groupby("user_id", as_index=False).agg(avg_rating=("rating", "mean"))
    out = (users.merge(watch, on="user_id", how="left", validate="one_to_one")
                .merge(rate, on="user_id", how="left", validate="one_to_one"))
    out[["sessions", "minutes"]] = out[["sessions", "minutes"]].fillna(0).astype(int)
    return out.sort_values("user_id", ignore_index=True)
```

Mỗi bảng giao dịch được tổng hợp về **một dòng mỗi user** trước khi merge, nên không có gì bị đếm hai lần.

## Checklist trước khi nộp bài

- Đã chọn `how=` có chủ đích (mặc định là inner)?
- Đúng khóa, đủ khóa, cùng kiểu dữ liệu ở hai bên (`"1"` và `1` không bao giờ khớp)?
- Đã kiểm tra fan-out (`validate=`, số dòng)? Tổng hợp trước khi merge.
- Anti-join bằng `indicator=True` hoặc `~isin`?
- Sau left merge: fillna(0) ở chỗ "không có bản ghi" nghĩa là 0?
