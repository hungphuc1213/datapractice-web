# Xử lý ngày tháng & chuỗi thời gian

Thời gian có mặt trong hầu hết câu hỏi kinh doanh: số phiên mỗi ngày, doanh thu mỗi tuần, thay đổi so với hôm trước, trung bình trượt 3 ngày, số ngày giữa hai lần ghé, giờ cao điểm. pandas có bộ công cụ đầy đủ, miễn là cột của bạn là datetime thật.

Ví dụ `charging_sessions` (sạc xe điện):

| session_id | station | vehicle | started_at | ended_at | kwh | revenue |
|---|---|---|---|---|---|---|
| 1 | ST1 | V1 | 2026-05-01 07:50 | 2026-05-01 08:35 | 22.0 | 88000 |
| 2 | ST1 | V2 | 2026-05-01 18:10 | 2026-05-01 19:40 | 41.5 | 166000 |
| 3 | ST2 | V1 | 2026-05-03 08:05 | 2026-05-03 08:50 | 20.0 | 80000 |
| 4 | ST1 | V3 | 2026-05-04 12:00 | 2026-05-04 12:30 | 10.0 | 40000 |

## 1. Chuyển kiểu trước

```python
df["started_at"] = pd.to_datetime(df["started_at"])
df["ended_at"]   = pd.to_datetime(df["ended_at"])
```

Dùng `format="%d/%m/%Y %H:%M"` hoặc `dayfirst=True` khi chuỗi ghi ngày trước, và `errors="coerce"` để biến giá trị lỗi thành `NaT` (NaN của datetime).

## 2. Accessor .dt

```python
df["date"]    = df["started_at"].dt.date          # đối tượng date của Python
df["day"]     = df["started_at"].dt.normalize()   # datetime lúc 00:00 (giữ kiểu datetime)
df["hour"]    = df["started_at"].dt.hour
df["weekday"] = df["started_at"].dt.day_name()    # 'Friday'
df["month"]   = df["started_at"].dt.to_period("M")
```

## 3. Khoảng thời gian: Timedelta

```python
df["duration"] = df["ended_at"] - df["started_at"]               # Timedelta
df["duration_min"] = df["duration"].dt.total_seconds() / 60       # 45.0, 90.0, …
```

`.dt.seconds` chỉ là **thành phần** giây (bỏ qua phần ngày); hãy dùng `total_seconds()`.

## 4. Resample: tổng hợp theo kỳ lịch

`resample` chạy trên DatetimeIndex (hoặc dùng `on=`):

![resample: từ dữ liệu ngày sang tổng theo tuần](/lessons/time-series-with-pandas/resample.svg)

```python
daily = df.resample("D", on="started_at")["kwh"].sum()
```

| started_at | kwh |
|---|---|
| 2026-05-01 | 63.5 |
| 2026-05-02 | 0.0 |
| 2026-05-03 | 20.0 |
| 2026-05-04 | 10.0 |

Khác với `groupby(date)`, resample **tạo ra cả những ngày trống** (2/5). Với `sum` chúng nhận 0; với `mean` chúng nhận NaN.

Các quy tắc hay dùng: `"D"` ngày, `"W"` tuần kết thúc Chủ nhật (`"W-MON"` kết thúc thứ Hai), `"MS"` đầu tháng, `"h"` giờ. Theo từng nhóm:

```python
weekly = (df.set_index("started_at")
            .groupby("city")["revenue"]
            .resample("W-SUN").sum()
            .reset_index())
```

## 5. Lấp đầy lịch: reindex

Khi đã có mỗi ngày một dòng nhưng thiếu vài ngày:

```python
counts = df.groupby(df["started_at"].dt.normalize()).size()
full = pd.date_range("2026-05-01", "2026-05-07", freq="D")
counts = counts.reindex(full, fill_value=0).rename_axis("day").reset_index(name="sessions")
```

Khoảng ngày của đề quyết định `start`/`end`, không chỉ những ngày có trong dữ liệu.

## 6. Cửa sổ trượt (rolling)

![Cửa sổ trượt 3 ngày](/lessons/time-series-with-pandas/rolling.svg)

```python
daily = daily.to_frame("kwh")
daily["kwh_3d"] = daily["kwh"].rolling(3).mean()                  # NaN ở 2 ngày đầu
daily["kwh_3d_min1"] = daily["kwh"].rolling(3, min_periods=1).mean()
daily["kwh_3d_time"] = daily["kwh"].rolling("3D").mean()          # theo khoảng thời gian, không theo số dòng
```

- `rolling(3)` = 3 **dòng** gần nhất. Nếu thiếu ngày thì đó không phải 3 ngày: resample/reindex trước, hoặc dùng `rolling("3D")`.
- `min_periods` quyết định khi nào giá trị đầu tiên xuất hiện.

## 7. Thay đổi so với kỳ trước

```python
daily["dod_change"] = daily["kwh"].diff()               # hôm nay − hôm qua
daily["dod_pct"]    = daily["kwh"].pct_change() * 100   # % thay đổi
daily["prev_day"]   = daily["kwh"].shift(1)
```

`shift(1)` dời giá trị xuống một dòng (giá trị hôm qua nằm trên dòng hôm nay). Chia cho kỳ trước bằng 0 ra inf: thay thế nếu cần.

## 8. Theo từng đối tượng: lũy kế, khoảng cách giữa các sự kiện

```python
df = df.sort_values(["vehicle", "started_at"])
df["cum_kwh"] = df.groupby("vehicle")["kwh"].cumsum()
df["prev_visit"] = df.groupby("vehicle")["started_at"].shift(1)
df["days_since_prev"] = (df["started_at"] - df["prev_visit"]).dt.days
```

**Luôn sắp xếp trước khi cumsum/shift/diff**: chúng đi theo thứ tự dòng hiện tại. `groupby(...).shift()` bắt đầu lại cho mỗi xe, nên lần ghé đầu tiên nhận NaT.

`.dt.days` đếm số chu kỳ 24 giờ trọn vẹn. Muốn chênh lệch theo ngày lịch, normalize trước: `(a.dt.normalize() - b.dt.normalize()).dt.days`.

## 9. Mức sử dụng theo giờ

```python
by_hour = (df.groupby(df["started_at"].dt.hour)["session_id"].count()
             .reindex(range(24), fill_value=0)
             .rename_axis("hour").reset_index(name="sessions"))
peak = by_hour.loc[by_hour["sessions"].idxmax(), "hour"]
```

## 10. Báo cáo KPI theo ngày

```python
def solve(sessions):
    df = sessions.assign(started_at=pd.to_datetime(sessions["started_at"]))
    out = (df.resample("D", on="started_at")
             .agg(sessions=("session_id", "count"), kwh=("kwh", "sum"), revenue=("revenue", "sum"))
             .reset_index()
             .rename(columns={"started_at": "day"}))
    out["revenue_per_kwh"] = (out["revenue"] / out["kwh"]).round(0)
    out["revenue_7d"] = out["revenue"].rolling(7, min_periods=1).sum()
    return out
```

## Checklist

- Đã chuyển bằng `pd.to_datetime` (format / dayfirst đúng dữ liệu)?
- Cần ngày trống? resample hoặc reindex trên toàn bộ khoảng ngày của đề.
- Rolling theo số dòng hay theo thời gian ("3D")? min_periods đúng mong đợi?
- Đã sắp theo đối tượng và thời gian trước cumsum / shift / diff?
- Khoảng thời gian dùng `total_seconds()`; số ngày dùng `.dt.days` (normalize nếu tính ngày lịch)?
