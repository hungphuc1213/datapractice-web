# Working with Dates & Time Series

Time is in almost every business question: sessions per day, revenue per week, day-over-day change, 3-day rolling averages, days between visits, busiest hour. pandas has a full toolkit for it once your columns are real datetimes.

Example `charging_sessions` (EV charging):

| session_id | station | vehicle | started_at | ended_at | kwh | revenue |
|---|---|---|---|---|---|---|
| 1 | ST1 | V1 | 2026-05-01 07:50 | 2026-05-01 08:35 | 22.0 | 88000 |
| 2 | ST1 | V2 | 2026-05-01 18:10 | 2026-05-01 19:40 | 41.5 | 166000 |
| 3 | ST2 | V1 | 2026-05-03 08:05 | 2026-05-03 08:50 | 20.0 | 80000 |
| 4 | ST1 | V3 | 2026-05-04 12:00 | 2026-05-04 12:30 | 10.0 | 40000 |

## 1. Parse first

```python
df["started_at"] = pd.to_datetime(df["started_at"])
df["ended_at"]   = pd.to_datetime(df["ended_at"])
```

Use `format="%d/%m/%Y %H:%M"` or `dayfirst=True` when the text is day-first, and `errors="coerce"` to turn bad values into `NaT` (the datetime NaN).

## 2. The .dt accessor

```python
df["date"]    = df["started_at"].dt.date          # python date objects
df["day"]     = df["started_at"].dt.normalize()   # datetime at 00:00 (keeps datetime dtype)
df["hour"]    = df["started_at"].dt.hour
df["weekday"] = df["started_at"].dt.day_name()    # 'Friday'
df["month"]   = df["started_at"].dt.to_period("M")
```

## 3. Durations: Timedelta

```python
df["duration"] = df["ended_at"] - df["started_at"]               # Timedelta
df["duration_min"] = df["duration"].dt.total_seconds() / 60       # 45.0, 90.0, …
```

`.dt.seconds` is only the seconds **component** (it ignores days); use `total_seconds()`.

## 4. Resample: aggregate by calendar period

`resample` works on a DatetimeIndex (or with `on=`):

![resample: daily rows to weekly totals](/lessons/time-series-with-pandas/resample.svg)

```python
daily = df.resample("D", on="started_at")["kwh"].sum()
```

| started_at | kwh |
|---|---|
| 2026-05-01 | 63.5 |
| 2026-05-02 | 0.0 |
| 2026-05-03 | 20.0 |
| 2026-05-04 | 10.0 |

Unlike `groupby(date)`, resample **creates the empty days** (May 2). With `sum` they get 0; with `mean` they get NaN.

Common rules: `"D"` day, `"W"` week ending Sunday (`"W-MON"` ending Monday), `"MS"` month start, `"h"` hour. Per group:

```python
weekly = (df.set_index("started_at")
            .groupby("city")["revenue"]
            .resample("W-SUN").sum()
            .reset_index())
```

## 5. Filling the calendar: reindex

When you already have one row per day but some days are missing:

```python
counts = df.groupby(df["started_at"].dt.normalize()).size()
full = pd.date_range("2026-05-01", "2026-05-07", freq="D")
counts = counts.reindex(full, fill_value=0).rename_axis("day").reset_index(name="sessions")
```

The statement's date range decides `start`/`end`, not just the dates present in the data.

## 6. Rolling windows

![A 3-day rolling window](/lessons/time-series-with-pandas/rolling.svg)

```python
daily = daily.to_frame("kwh")
daily["kwh_3d"] = daily["kwh"].rolling(3).mean()                  # NaN for the first 2 days
daily["kwh_3d_min1"] = daily["kwh"].rolling(3, min_periods=1).mean()
daily["kwh_3d_time"] = daily["kwh"].rolling("3D").mean()          # by time span, not row count
```

- `rolling(3)` = last 3 **rows**. If days are missing, that is not 3 days: resample/reindex first, or use `rolling("3D")`.
- `min_periods` controls when the first value appears.

## 7. Change vs previous period

```python
daily["dod_change"] = daily["kwh"].diff()               # today − yesterday
daily["dod_pct"]    = daily["kwh"].pct_change() * 100   # % change
daily["prev_day"]   = daily["kwh"].shift(1)
```

`shift(1)` moves values down one row (yesterday's value on today's row). Division by a previous 0 gives inf: replace if needed.

## 8. Per entity: cumulative, gaps between events

```python
df = df.sort_values(["vehicle", "started_at"])
df["cum_kwh"] = df.groupby("vehicle")["kwh"].cumsum()
df["prev_visit"] = df.groupby("vehicle")["started_at"].shift(1)
df["days_since_prev"] = (df["started_at"] - df["prev_visit"]).dt.days
```

**Always sort before cumsum/shift/diff**: they follow the current row order. `groupby(...).shift()` restarts for each vehicle, so the first visit gets NaT.

`.dt.days` counts whole 24-hour periods. For calendar-day differences, normalize first: `(a.dt.normalize() - b.dt.normalize()).dt.days`.

## 9. Utilisation by hour

```python
by_hour = (df.groupby(df["started_at"].dt.hour)["session_id"].count()
             .reindex(range(24), fill_value=0)
             .rename_axis("hour").reset_index(name="sessions"))
peak = by_hour.loc[by_hour["sessions"].idxmax(), "hour"]
```

## 10. A daily KPI report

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

- Converted with `pd.to_datetime` (format / dayfirst as in the data)?
- Empty days needed? resample or reindex over the statement's full range.
- Rolling over rows vs over time ("3D")? min_periods as expected?
- Sorted by entity and time before cumsum / shift / diff?
- Durations with `total_seconds()`; day gaps with `.dt.days` (normalize for calendar days)?
