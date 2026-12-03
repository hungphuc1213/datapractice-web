# scripts/authoring/gen_excel_date_time.py
# ruff: noqa: E501  (problem texts: long EN/VI strings are kept on one line)
"""Generate the Excel topic `excel-date-time-analysis` (excel-601..610): Date & Time Analysis.

    python scripts/authoring/gen_excel_date_time.py            # write problems/excel-date-time-analysis/
    python scripts/authoring/gen_excel_date_time.py --check    # Univer vs pandas + traps (tools container)

Dataset: StayEasy, an invented city hotel. 15 bookings (rows 2-16), a holiday list and a settings row with a fixed
report date (never TODAY(): answers must not change from one day to the next).
"""

from __future__ import annotations

import datetime as dt
import random
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from excel_authoring import TOPIC_TITLE, Col, Sheet, Tables, by_label, main, money, rowwise, serial

TOPIC = {
    "slug": "excel-date-time-analysis",
    "title": "Date & Time Analysis",
    "order": 206,
    "course": "excel",
    "description": "Dates as numbers, YEAR/MONTH/WEEKDAY, EOMONTH, EDATE, DATEDIF, NETWORKDAYS, times and timestamps, fiscal periods, overlapping date ranges.",
    "title_vi": "Phân tích ngày & giờ",
    "description_vi": "Ngày là số, YEAR/MONTH/WEEKDAY, EOMONTH, EDATE, DATEDIF, NETWORKDAYS, giờ và dấu thời gian, kỳ tài chính, khoảng ngày chồng lấn.",
}
TOPIC_TITLE.update(en=TOPIC["title"], vi=TOPIC["title_vi"])

N = 15
ROWS = range(2, N + 2)
LAST = N + 1
REPORT = dt.date(2026, 7, 15)
MONTH_START = dt.date(2026, 8, 1)
HOLIDAYS = [(dt.date(2026, 7, 27), "Company day"), (dt.date(2026, 8, 19), "Founders day"), (dt.date(2026, 9, 1), "National Day"), (dt.date(2026, 9, 2), "National Day"), (dt.date(2026, 9, 3), "Bridge day")]
SATURDAYS = [dt.date(2026, 7, 4), dt.date(2026, 7, 11), dt.date(2026, 7, 18), dt.date(2026, 7, 25)]

BOOKINGS = Sheet(
    "bookings",
    [
        Col("booking_id", "INTEGER", "Booking ID", "Mã đặt phòng"),
        Col("booked_on", "DATE", "Date the booking was made", "Ngày đặt phòng"),
        Col("check_in", "DATE", "Arrival date", "Ngày nhận phòng"),
        Col("check_out", "DATE", "Departure date (the guest does not sleep that night)", "Ngày trả phòng (khách không ngủ đêm đó)"),
        Col("nightly_rate", "NUMERIC(8,2)", "Price of one night (USD)", "Giá một đêm (USD)"),
        Col("status", "TEXT", "Confirmed or Cancelled", "Confirmed hoặc Cancelled"),
        Col("arrival_at", "TIMESTAMP", "Date and time the guest arrived at the desk", "Ngày giờ khách tới quầy lễ tân"),
        Col("member_since", "DATE", "Date the guest joined the loyalty club", "Ngày khách tham gia câu lạc bộ thành viên"),
    ],
    f"{N} bookings in rows 2-{LAST} on every test",
    f"{N} lượt đặt phòng ở dòng 2-{LAST} trên mọi test",
)
HOLIDAY_SHEET = Sheet(
    "holidays",
    [Col("holiday", "DATE", "Day off (hotel office closed)", "Ngày nghỉ (văn phòng khách sạn đóng cửa)"), Col("name", "TEXT", "Name", "Tên")],
    "5 days off in rows 2-6",
    "5 ngày nghỉ ở dòng 2-6",
)
SETTINGS = Sheet(
    "settings",
    [
        Col("report_date", "DATE", "Date of the report (use it instead of TODAY())", "Ngày lập báo cáo (dùng thay cho TODAY())"),
        Col("cancel_days", "INTEGER", "Free cancellation until this many days before check-in", "Được hủy miễn phí tới trước ngày nhận phòng bấy nhiêu ngày"),
        Col("month_start", "DATE", "First day of the month analysed", "Ngày đầu của tháng được phân tích"),
    ],
    "one row (row 2)",
    "một dòng (dòng 2)",
)

CONTEXT_EN = (
    "You are the Data Analyst of **StayEasy**, a (fictional) city hotel. Dates in Excel are numbers (days since 1900), "
    "which is what makes the date maths below possible. The report date is fixed in `settings!A2`."
)
CONTEXT_VI = (
    "Bạn là Data Analyst của **StayEasy**, một khách sạn thành phố (hư cấu). Trong Excel ngày là số (số ngày kể từ năm 1900), "
    "nhờ vậy mới làm được các phép tính ngày bên dưới. Ngày lập báo cáo cố định ở `settings!A2`."
)
LAYOUT_EN = "One answer row per booking, in the order of the `bookings` sheet (Answer row 2 = `bookings` row 2); `booking_id` is a reference to `bookings!A2`, `bookings!A3`…"
LAYOUT_VI = "Mỗi lượt đặt phòng một dòng đáp án, theo thứ tự của sheet `bookings` (dòng 2 của Answer = dòng 2 của `bookings`); `booking_id` là tham chiếu tới `bookings!A2`, `bookings!A3`…"
BID = (Col("booking_id", "number", "`booking_id` of the same row of `bookings`", "`booking_id` ở cùng dòng của `bookings`"), "=bookings!A{r}")
DATE_FMT = {"format": "date"}

# --- data ------------------------------------------------------------------------------------------


def bookings(rng: random.Random, start: dt.date = dt.date(2026, 7, 1), span: int = 80) -> list[dict[str, object]]:
    rows = []
    first = rng.randrange(20000, 29000)
    for i in range(N):
        cin = start + dt.timedelta(days=rng.randrange(0, span))
        nights = rng.randint(1, 7)
        booked = cin - dt.timedelta(days=rng.randint(2, 45))
        arrival = dt.datetime.combine(cin, dt.time(rng.randint(10, 21), rng.choice([0, 5, 15, 20, 30, 45, 50])))
        rows.append(
            {
                "booking_id": first + i,
                "booked_on": booked,
                "check_in": cin,
                "check_out": cin + dt.timedelta(days=nights),
                "nightly_rate": money(rng, 45, 220),
                "status": "Cancelled" if rng.random() < 0.12 else "Confirmed",
                "arrival_at": arrival,
                "member_since": dt.date(rng.randint(2017, 2025), rng.randint(1, 12), rng.randint(1, 28)),
            }
        )
    return rows


def settings(rng: random.Random) -> list[dict[str, object]]:
    return [{"report_date": REPORT, "cancel_days": rng.choice([1, 2, 3]), "month_start": MONTH_START}]


def holidays() -> list[dict[str, object]]:
    return [{"holiday": d, "name": n} for d, n in HOLIDAYS]


def tables(rows: list[dict[str, object]], rng: random.Random) -> Tables:
    return {"bookings": rows, "holidays": holidays(), "settings": settings(rng)}


def b601(rng: random.Random, idx: int) -> Tables:
    return tables(bookings(rng), rng)


def b602(rng: random.Random, idx: int) -> Tables:
    rows = bookings(rng, dt.date(2026, 1, 1), 360)
    if idx == 2:  # Friday check-ins
        for r in rng.sample(rows, 3):
            d = r["check_in"]
            r["check_in"] = d + dt.timedelta(days=(4 - d.weekday()) % 7)  # type: ignore[operator, union-attr]
            r["check_out"] = r["check_in"] + dt.timedelta(days=2)  # type: ignore[operator]
    return tables(rows, rng)


def b603(rng: random.Random, idx: int) -> Tables:
    rows = bookings(rng, dt.date(2026, 7, 16), 40)
    if idx == 1:
        rows[rng.randrange(N)]["check_in"] = REPORT + dt.timedelta(days=7)
    if idx == 2:
        for r in rng.sample(rows, 3):
            r["check_in"] = REPORT - dt.timedelta(days=rng.randint(1, 10))
    for r in rows:
        r["check_out"] = r["check_in"] + dt.timedelta(days=2)  # type: ignore[operator]
        r["booked_on"] = r["check_in"] - dt.timedelta(days=rng.randint(15, 40))  # type: ignore[operator]
    return tables(rows, rng)


def b604(rng: random.Random, idx: int) -> Tables:
    rows = bookings(rng)
    if idx == 2:  # stays that cross a month end
        for r, d in zip(rng.sample(rows, 3), [dt.date(2026, 7, 30), dt.date(2026, 8, 29), dt.date(2026, 9, 28)], strict=True):
            r["check_in"], r["check_out"] = d, d + dt.timedelta(days=4)
    return tables(rows, rng)


def b605(rng: random.Random, idx: int) -> Tables:
    rows = bookings(rng, dt.date(2026, 8, 3), 40)
    for r in rows:
        r["booked_on"] = r["check_in"] - dt.timedelta(days=rng.randint(10, 40))  # type: ignore[operator]
    if idx == 2:  # bookings lower in the list whose window contains the first holiday
        for r in rows[3:8]:
            r["booked_on"], r["check_in"] = dt.date(2026, 7, 20), dt.date(2026, 8, 6)
    return tables(rows, rng)


def b606(rng: random.Random, idx: int) -> Tables:
    rows = bookings(rng)
    if idx == 0:  # joined later in the year than the report month: YEAR difference is one too many
        for r in rng.sample(rows, 4):
            r["member_since"] = dt.date(rng.randint(2019, 2024), rng.randint(8, 12), rng.randint(1, 28))
    if idx == 1:  # exactly 2 and 5 years on the report date
        a, b = rng.sample(rows, 2)
        a["member_since"], b["member_since"] = dt.date(2024, 7, 15), dt.date(2021, 7, 15)
    return tables(rows, rng)


def b607(rng: random.Random, idx: int) -> Tables:
    rows = bookings(rng)
    for r in rows:
        r["arrival_at"] = dt.datetime.combine(r["check_in"], dt.time(rng.choice([12, 13, 15, 16, 17, 18, 19]), rng.choice([0, 10, 25, 40, 55])))  # type: ignore[arg-type]
    if idx == 2:
        for r in rng.sample(rows, 3):
            r["arrival_at"] = dt.datetime.combine(r["check_in"], dt.time(22, rng.choice([5, 20, 45])))  # type: ignore[arg-type]
    return tables(rows, rng)


def b608(rng: random.Random, idx: int) -> Tables:
    rows = bookings(rng, dt.date(2026, 6, 28), 33)
    if idx == 0:
        for r, d in zip(rng.sample(rows, 2), rng.sample(SATURDAYS, 2), strict=True):
            r["check_in"], r["check_out"], r["status"] = d, d + dt.timedelta(days=3), "Confirmed"
    if idx == 1:
        for r, d in zip(rng.sample(rows, 2), rng.sample(SATURDAYS, 2), strict=True):
            r["check_in"], r["check_out"], r["status"] = d - dt.timedelta(days=3), d, "Confirmed"
    if idx == 2:
        for r, d in zip(rng.sample(rows, 2), rng.sample(SATURDAYS, 2), strict=True):
            r["check_in"], r["check_out"], r["status"] = d - dt.timedelta(days=1), d + dt.timedelta(days=2), "Cancelled"
    return tables(rows, rng)


def b609(rng: random.Random, idx: int) -> Tables:
    rows = bookings(rng, dt.date(2026, 1, 1), 450)
    months = {0: [3, 6, 9, 12], 1: [4, 7, 10, 11], 2: [1, 4, 5, 8]}[idx]
    for r, m in zip(rng.sample(rows, 4), months, strict=True):
        d = dt.date(2026, m, rng.randint(1, 28))
        r["check_in"], r["check_out"] = d, d + dt.timedelta(days=2)
    return tables(rows, rng)


def b610(rng: random.Random, idx: int) -> Tables:
    rows = bookings(rng, dt.date(2026, 8, 2), 25)
    for r in rows:
        r["check_out"] = min(r["check_out"], dt.date(2026, 8, 31))  # type: ignore[type-var]
        if r["check_out"] <= r["check_in"]:  # type: ignore[operator]
            r["check_out"] = r["check_in"] + dt.timedelta(days=1)  # type: ignore[operator]
    if idx == 0:
        for r in rng.sample(rows, 3):
            r["check_in"] = dt.date(2026, 7, rng.randint(26, 30))
            r["check_out"] = dt.date(2026, 8, rng.randint(2, 5))
    if idx == 1:
        for r in rng.sample(rows, 3):
            r["check_in"] = dt.date(2026, 8, rng.randint(27, 30))
            r["check_out"] = dt.date(2026, 9, rng.randint(2, 4))
    if idx == 2:
        for r in rng.sample(rows, 3):
            d = rng.choice([dt.date(2026, 7, rng.randint(10, 25)), dt.date(2026, 9, rng.randint(3, 20))])
            r["check_in"], r["check_out"] = d, d + dt.timedelta(days=3)
    return tables(rows, rng)


# --- references ------------------------------------------------------------------------------------


def frame(f: dict[str, pd.DataFrame], **cols: list[object]) -> pd.DataFrame:
    return pd.DataFrame({"booking_id": f["bookings"].booking_id, **cols})


def eomonth(d: dt.date, months: int) -> dt.date:
    y, m = d.year + (d.month - 1 + months) // 12, (d.month - 1 + months) % 12 + 1
    nxt = dt.date(y + (m == 12), m % 12 + 1, 1)
    return nxt - dt.timedelta(days=1)


def years_between(a: dt.date, b: dt.date) -> int:
    return b.year - a.year - ((b.month, b.day) < (a.month, a.day))


def workdays(a: dt.date, b: dt.date) -> int:
    return int(np.busday_count(a, b + dt.timedelta(days=1), holidays=[h for h, _ in HOLIDAYS]))


def bucket(days: int) -> str:
    return "Past" if days < 0 else "This week" if days <= 7 else "Later"


def tier(y: int) -> str:
    return "Platinum" if y >= 5 else "Gold" if y >= 2 else "Member"


def arrival_label(t: dt.datetime) -> str:
    return "Night" if t.hour >= 22 else "Early" if t.hour < 14 else "Standard"


def overlap(cin: dt.date, cout: dt.date) -> int:
    end = dt.date(2026, 9, 1)
    return max(0, (min(cout, end) - max(cin, MONTH_START)).days)


# --- problems --------------------------------------------------------------------------------------

COMMON = {"sheets": [BOOKINGS, SETTINGS], "rows": ROWS, "layout_en": LAYOUT_EN, "layout_vi": LAYOUT_VI}
P = []

P.append(
    rowwise(
        **COMMON,
        slug="excel-601-nights-and-lead-time",
        title="Nights, Lead Time and Stay Revenue",
        title_vi="Số đêm, thời gian đặt trước và doanh thu lưu trú",
        difficulty="easy",
        tags=["date-arithmetic"],
        build=b601,
        cols=[
            BID,
            (Col("nights", "number", "check_out − check_in", "check_out − check_in"), "=bookings!D{r}-bookings!C{r}"),
            (Col("lead_days", "number", "Days between booking and arrival", "Số ngày từ lúc đặt tới lúc nhận phòng"), "=bookings!C{r}-bookings!B{r}"),
            (Col("stay_revenue", "number", "nights × nightly_rate", "nights × nightly_rate"), "=B{r}*bookings!E{r}"),
        ],
        wrong={
            "counts_both_days": ("Adds 1 to the nights -> the departure day is not a night", "Cộng thêm 1 vào số đêm -> ngày trả phòng không phải một đêm", {"B": "=bookings!D{r}-bookings!C{r}+1"}),
            "lead_reversed": ("Computes booked_on − check_in -> the lead time is negative", "Tính booked_on − check_in -> thời gian đặt trước bị âm", {"C": "=bookings!B{r}-bookings!C{r}"}),
            "precedence": ("Writes rate*check_out-check_in without parentheses -> Excel multiplies first and the revenue is huge", "Viết rate*check_out-check_in không có ngoặc -> Excel nhân trước nên doanh thu khổng lồ", {"D": "=bookings!E{r}*bookings!D{r}-bookings!C{r}"}),
        },
        reference=lambda f: frame(
            f,
            nights=[(o - i).days for i, o in zip(f["bookings"].check_in, f["bookings"].check_out, strict=True)],
            lead_days=[(i - b).days for b, i in zip(f["bookings"].booked_on, f["bookings"].check_in, strict=True)],
            stay_revenue=[(o - i).days * r for i, o, r in zip(f["bookings"].check_in, f["bookings"].check_out, f["bookings"].nightly_rate, strict=True)],
        ),
        formats={"D": {"format": "number", "decimals": 2}},
        context_en=CONTEXT_EN + " Revenue management wants three basics per booking.",
        context_vi=CONTEXT_VI + " Bộ phận quản lý doanh thu muốn ba chỉ số cơ bản cho mỗi lượt đặt.",
        rules=[
            ("`nights` = `check_out` − `check_in` (a stay from the 3rd to the 5th is 2 nights).", "`nights` = `check_out` − `check_in` (ở từ ngày 3 tới ngày 5 là 2 đêm).", "counts_both_days"),
            ("`lead_days` = `check_in` − `booked_on` (positive: how far ahead the guest booked).", "`lead_days` = `check_in` − `booked_on` (dương: khách đặt trước bao lâu).", "lead_reversed"),
            ("`stay_revenue` = `nights` × `nightly_rate`: reuse B2, or put the subtraction in parentheses.", "`stay_revenue` = `nights` × `nightly_rate`: dùng lại B2, hoặc đặt phép trừ trong ngoặc.", "precedence"),
        ],
        approach_en=[
            "A date is a number of days, so subtracting two dates gives a number of days: `=bookings!D2-bookings!C2`.",
            "If the result shows as a date, change the cell format to Number: the value is right.",
            "Revenue: `=B2*bookings!E2` reuses the nights already computed. Fill B2:D2 down.",
        ],
        approach_vi=[
            "Ngày là một số ngày, nên trừ hai ngày cho ra số ngày: `=bookings!D2-bookings!C2`.",
            "Nếu kết quả hiển thị như ngày, đổi định dạng ô sang Number: giá trị vẫn đúng.",
            "Doanh thu: `=B2*bookings!E2` dùng lại số đêm đã tính. Kéo B2:D2 xuống.",
        ],
        insight_en="Do guests who book far ahead stay longer? Compare the average nights of bookings made more than 30 days ahead.",
        insight_vi="Khách đặt sớm có ở lâu hơn không? So sánh số đêm trung bình của các lượt đặt trước hơn 30 ngày.",
        required_functions=[],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-602-month-and-weekday",
        title="Month Start and Weekday of Arrival",
        title_vi="Đầu tháng và thứ trong tuần của ngày nhận phòng",
        difficulty="easy",
        tags=["date", "weekday", "eomonth"],
        build=b602,
        cols=[
            BID,
            (Col("month_start", "date", "First day of the check-in month", "Ngày đầu của tháng nhận phòng"), "=DATE(YEAR(bookings!C{r}),MONTH(bookings!C{r}),1)"),
            (Col("weekday_no", "number", "Day of week of check_in, Monday = 1 … Sunday = 7", "Thứ của check_in, Thứ Hai = 1 … Chủ nhật = 7"), "=WEEKDAY(bookings!C{r},2)"),
            (Col("day_type", "text", '"Weekend" (Saturday, Sunday) or "Weekday"', '"Weekend" (Thứ Bảy, Chủ nhật) hoặc "Weekday"'), '=IF(C{r}>=6,"Weekend","Weekday")'),
        ],
        wrong={
            "previous_month_end": ("Uses EOMONTH(date,-1) -> that is the last day of the previous month; the first day is that + 1", "Dùng EOMONTH(ngày,-1) -> đó là ngày cuối tháng trước; ngày đầu tháng là kết quả đó + 1", {"B": "=EOMONTH(bookings!C{r},-1)"}),
            "sunday_first": ("Uses WEEKDAY without type 2 -> Sunday = 1 and Monday = 2", "Dùng WEEKDAY không có kiểu 2 -> Chủ nhật = 1 và Thứ Hai = 2", {"C": "=WEEKDAY(bookings!C{r})"}),
            "friday_weekend": ("Uses >= 5 -> Friday (5) is a weekday", "Dùng >= 5 -> Thứ Sáu (5) là ngày thường", {"D": '=IF(C{r}>=5,"Weekend","Weekday")'}),
        },
        reference=lambda f: frame(
            f,
            month_start=[serial(d.replace(day=1)) for d in f["bookings"].check_in],
            weekday_no=[d.isoweekday() for d in f["bookings"].check_in],
            day_type=["Weekend" if d.isoweekday() >= 6 else "Weekday" for d in f["bookings"].check_in],
        ),
        formats={"B": DATE_FMT},
        context_en=CONTEXT_EN + " The revenue team groups arrivals by month and by day of the week.",
        context_vi=CONTEXT_VI + " Đội doanh thu nhóm lượt nhận phòng theo tháng và theo thứ trong tuần.",
        rules=[
            ("`month_start` = the **first** day of the check-in month: `DATE(YEAR(d), MONTH(d), 1)`.", "`month_start` = ngày **đầu tiên** của tháng nhận phòng: `DATE(YEAR(d), MONTH(d), 1)`.", "previous_month_end"),
            ("`weekday_no` uses `WEEKDAY(d, 2)`: **Monday = 1** … Sunday = 7.", "`weekday_no` dùng `WEEKDAY(d, 2)`: **Thứ Hai = 1** … Chủ nhật = 7.", "sunday_first"),
            ('`day_type` = "Weekend" for Saturday and Sunday only (`>= 6`).', '`day_type` = "Weekend" chỉ cho Thứ Bảy và Chủ nhật (`>= 6`).', "friday_weekend"),
        ],
        approach_en=[
            "`YEAR`, `MONTH`, `DAY` split a date; `DATE(year, month, day)` builds one: `=DATE(YEAR(bookings!C2),MONTH(bookings!C2),1)`.",
            "`WEEKDAY(date, 2)` numbers Monday 1 to Sunday 7, so the weekend is >= 6.",
            'Reuse C2: `=IF(C2>=6,"Weekend","Weekday")`. Fill B2:D2 down.',
        ],
        approach_vi=[
            "`YEAR`, `MONTH`, `DAY` tách một ngày; `DATE(năm, tháng, ngày)` tạo ngày: `=DATE(YEAR(bookings!C2),MONTH(bookings!C2),1)`.",
            "`WEEKDAY(ngày, 2)` đánh số Thứ Hai là 1 tới Chủ nhật là 7, nên cuối tuần là >= 6.",
            'Dùng lại C2: `=IF(C2>=6,"Weekend","Weekday")`. Kéo B2:D2 xuống.',
        ],
        insight_en="Are weekend arrivals a bigger share in summer than in winter? What would that mean for staffing?",
        insight_vi="Lượt nhận phòng cuối tuần vào mùa hè có chiếm tỷ lệ lớn hơn mùa đông không? Điều đó ảnh hưởng gì tới việc xếp ca?",
        required_functions=["DATE", "WEEKDAY"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-603-days-to-arrival",
        title="Days to Arrival",
        title_vi="Số ngày tới khi nhận phòng",
        difficulty="medium",
        tags=["date-arithmetic", "nested-if"],
        build=b603,
        cols=[
            BID,
            (Col("days_to_checkin", "number", "check_in − report_date", "check_in − report_date"), "=bookings!C{r}-settings!$A$2"),
            (Col("bucket", "text", '"Past", "This week" (0-7 days) or "Later"', '"Past", "This week" (0-7 ngày) hoặc "Later"'), '=IF(B{r}<0,"Past",IF(B{r}<=7,"This week","Later"))'),
        ],
        wrong={
            "report_not_anchored": ("Writes settings!A2 without $ -> below row 2 the report date is an empty cell (0) and the days are huge", "Viết settings!A2 không có $ -> dưới dòng 2 ngày báo cáo là ô trống (0) nên số ngày rất lớn", {"B": "=bookings!C{r}-settings!A{r}"}),
            "strict_week": ("Uses < 7 -> an arrival exactly 7 days after the report date is still this week", "Dùng < 7 -> lượt nhận phòng đúng 7 ngày sau ngày báo cáo vẫn thuộc tuần này", {"C": '=IF(B{r}<0,"Past",IF(B{r}<7,"This week","Later"))'}),
            "past_not_first": ('Tests <= 7 first -> negative values are <= 7 too, so past arrivals become "This week"', 'Kiểm tra <= 7 trước -> số âm cũng <= 7 nên lượt đã qua thành "This week"', {"C": '=IF(B{r}<=7,"This week",IF(B{r}<0,"Past","Later"))'}),
        },
        reference=lambda f: (
            lambda days: frame(f, days_to_checkin=days, bucket=[bucket(d) for d in days])
        )([(d - REPORT).days for d in f["bookings"].check_in]),
        context_en=CONTEXT_EN + " Housekeeping plans the week ahead from the report date.",
        context_vi=CONTEXT_VI + " Bộ phận buồng phòng lên kế hoạch cho tuần tới tính từ ngày báo cáo.",
        rules=[
            ("`days_to_checkin` = `check_in` − `settings!$A$2` (absolute: the same report date on every row; never `TODAY()`).", "`days_to_checkin` = `check_in` − `settings!$A$2` (tuyệt đối: cùng một ngày báo cáo cho mọi dòng; không dùng `TODAY()`).", "report_not_anchored"),
            ('"This week" = 0 to **7** days ahead, 7 included.', '"This week" = từ 0 tới **7** ngày nữa, tính cả 7.', "strict_week"),
            ('Negative values are "Past": test `< 0` **first**.', 'Giá trị âm là "Past": kiểm tra `< 0` **trước tiên**.', "past_not_first"),
        ],
        approach_en=[
            "`TODAY()` changes every day, so a report based on it cannot be checked again. Use the report date cell.",
            "`=bookings!C2-settings!$A$2` gives the days until arrival (negative if already arrived).",
            'Bucket with nested IF, special case first: `=IF(B2<0,"Past",IF(B2<=7,"This week","Later"))`.',
        ],
        approach_vi=[
            "`TODAY()` thay đổi mỗi ngày, nên báo cáo dựa vào nó không thể kiểm tra lại. Hãy dùng ô ngày báo cáo.",
            "`=bookings!C2-settings!$A$2` cho số ngày tới khi nhận phòng (âm nếu khách đã tới).",
            'Phân nhóm bằng IF lồng nhau, trường hợp đặc biệt trước: `=IF(B2<0,"Past",IF(B2<=7,"This week","Later"))`.',
        ],
        insight_en="How many arrivals fall in the coming week? Is the hotel ready for a peak day?",
        insight_vi="Tuần tới có bao nhiêu lượt nhận phòng? Khách sạn đã sẵn sàng cho ngày cao điểm chưa?",
        required_functions=["IF"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-604-cancellation-and-invoice-dates",
        title="Cancellation Deadline and Invoice Due Date",
        title_vi="Hạn hủy phòng và hạn thanh toán hóa đơn",
        difficulty="medium",
        tags=["eomonth", "date-arithmetic"],
        build=b604,
        cols=[
            BID,
            (Col("cancel_deadline", "date", "check_in − cancel_days", "check_in − cancel_days"), "=bookings!C{r}-settings!$B$2"),
            (Col("invoice_due", "date", "Last day of the month after the check-out month", "Ngày cuối của tháng sau tháng trả phòng"), "=EOMONTH(bookings!D{r},1)"),
        ],
        wrong={
            "adds_days": ("Adds cancel_days -> the deadline is BEFORE the arrival", "Cộng cancel_days -> hạn hủy nằm TRƯỚC ngày nhận phòng", {"B": "=bookings!C{r}+settings!$B$2"}),
            "same_month": ("Uses EOMONTH(check_out,0) -> that is the end of the check-out month; the invoice is due at the end of the NEXT month", "Dùng EOMONTH(check_out,0) -> đó là cuối tháng trả phòng; hóa đơn đến hạn vào cuối tháng KẾ TIẾP", {"C": "=EOMONTH(bookings!D{r},0)"}),
            "from_checkin": ("Starts from check_in -> stays that cross a month end are invoiced from the check-out month", "Tính từ check_in -> kỳ ở vắt qua cuối tháng được lập hóa đơn theo tháng trả phòng", {"C": "=EOMONTH(bookings!C{r},1)"}),
        },
        reference=lambda f: frame(
            f,
            cancel_deadline=[serial(d - dt.timedelta(days=int(f["settings"].iloc[0].cancel_days))) for d in f["bookings"].check_in],
            invoice_due=[serial(eomonth(d, 1)) for d in f["bookings"].check_out],
        ),
        formats={"B": DATE_FMT, "C": DATE_FMT},
        context_en=CONTEXT_EN + " Corporate guests can cancel for free until `cancel_days` days before arrival and pay their invoice at the end of the month after their stay.",
        context_vi=CONTEXT_VI + " Khách doanh nghiệp được hủy miễn phí tới trước ngày nhận phòng `cancel_days` ngày và thanh toán hóa đơn vào cuối tháng sau kỳ lưu trú.",
        rules=[
            ("`cancel_deadline` = `check_in` − `settings!$B$2` days (before arrival).", "`cancel_deadline` = `check_in` − `settings!$B$2` ngày (trước ngày nhận phòng).", "adds_days"),
            ("`invoice_due` = last day of the month **after** check-out: `EOMONTH(check_out, 1)`.", "`invoice_due` = ngày cuối của tháng **sau** tháng trả phòng: `EOMONTH(check_out, 1)`.", "same_month"),
            ("The invoice month comes from **check_out**, not check_in.", "Tháng lập hóa đơn tính theo **check_out**, không phải check_in.", "from_checkin"),
        ],
        approach_en=[
            "Adding or subtracting a number of days moves a date: `=bookings!C2-settings!$B$2`.",
            "`EOMONTH(date, n)` = last day of the month n months later: n = 0 this month, 1 next month.",
            "`=EOMONTH(bookings!D2,1)`; format B and C as dates and fill down.",
        ],
        approach_vi=[
            "Cộng hoặc trừ một số ngày sẽ dịch chuyển ngày: `=bookings!C2-settings!$B$2`.",
            "`EOMONTH(ngày, n)` = ngày cuối của tháng sau n tháng: n = 0 là tháng này, 1 là tháng sau.",
            "`=EOMONTH(bookings!D2,1)`; định dạng B và C là ngày rồi kéo xuống.",
        ],
        insight_en="How much revenue is still cancellable on the report date (deadline not passed)?",
        insight_vi="Tính tới ngày báo cáo, bao nhiêu doanh thu vẫn có thể bị hủy (chưa qua hạn hủy)?",
        required_functions=["EOMONTH"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-605-working-days-to-prepare",
        title="Working Days to Prepare",
        title_vi="Số ngày làm việc để chuẩn bị",
        difficulty="medium",
        tags=["networkdays", "holidays"],
        build=b605,
        cols=[
            BID,
            (Col("working_days", "number", "Working days from booked_on to check_in (both included), weekends and holidays excluded", "Số ngày làm việc từ booked_on tới check_in (tính cả hai đầu), trừ cuối tuần và ngày nghỉ"), "=NETWORKDAYS(bookings!B{r},bookings!C{r},holidays!$A$2:$A$6)"),
        ],
        wrong={
            "calendar_days": ("Subtracts the dates -> that counts calendar days, weekends included", "Trừ hai ngày -> đó là số ngày lịch, có cả cuối tuần", {"B": "=bookings!C{r}-bookings!B{r}"}),
            "no_holidays": ("Omits the holiday list -> days off are counted as working days", "Bỏ danh sách ngày nghỉ -> ngày nghỉ bị tính là ngày làm việc", {"B": "=NETWORKDAYS(bookings!B{r},bookings!C{r})"}),
            "holidays_not_anchored": ("Uses a relative holiday range -> filled down it slides to A3:A7… and forgets the first days off", "Dùng vùng ngày nghỉ tương đối -> kéo xuống nó trượt thành A3:A7… và quên các ngày nghỉ đầu", {}),
        },
        reference=lambda f: frame(f, working_days=[workdays(b, c) for b, c in zip(f["bookings"].booked_on, f["bookings"].check_in, strict=True)]),
        context_en=CONTEXT_EN + " Group bookings need office work before arrival. The office is closed at weekends and on the days of the `holidays` sheet.",
        context_vi=CONTEXT_VI + " Đặt phòng theo đoàn cần văn phòng xử lý trước ngày tới. Văn phòng nghỉ cuối tuần và các ngày trong sheet `holidays`.",
        rules=[
            ("Count **working** days (Monday-Friday) with `NETWORKDAYS(start, end, holidays)`, both ends included.", "Đếm số ngày **làm việc** (Thứ Hai-Thứ Sáu) bằng `NETWORKDAYS(bắt_đầu, kết_thúc, ngày_nghỉ)`, tính cả hai đầu.", "calendar_days"),
            ("Exclude the days off listed in `holidays!A2:A6` (3rd argument).", "Loại các ngày nghỉ trong `holidays!A2:A6` (đối số thứ 3).", "no_holidays"),
            ("The holiday range is **absolute** (`holidays!$A$2:$A$6`).", "Vùng ngày nghỉ là **tuyệt đối** (`holidays!$A$2:$A$6`).", "holidays_not_anchored"),
        ],
        approach_en=[
            "`NETWORKDAYS(start, end)` counts Monday-Friday between two dates, both included.",
            "The optional 3rd argument is a range of days off to exclude too.",
            "`=NETWORKDAYS(bookings!B2,bookings!C2,holidays!$A$2:$A$6)`, filled down.",
        ],
        approach_vi=[
            "`NETWORKDAYS(bắt_đầu, kết_thúc)` đếm Thứ Hai-Thứ Sáu giữa hai ngày, tính cả hai đầu.",
            "Đối số thứ 3 (không bắt buộc) là vùng các ngày nghỉ cần loại thêm.",
            "`=NETWORKDAYS(bookings!B2,bookings!C2,holidays!$A$2:$A$6)`, rồi kéo xuống.",
        ],
        insight_en="Which bookings leave fewer than 5 working days to prepare? Should the hotel set a minimum notice for groups?",
        insight_vi="Lượt đặt nào chỉ còn chưa tới 5 ngày làm việc để chuẩn bị? Khách sạn có nên đặt thời hạn báo trước tối thiểu cho đoàn không?",
        required_functions=["NETWORKDAYS"],
    )
)
P[-1].sheets = [BOOKINGS, HOLIDAY_SHEET, SETTINGS]
P[-1].wrong["holidays_not_anchored"] = (
    P[-1].wrong["holidays_not_anchored"][0], P[-1].wrong["holidays_not_anchored"][1],
    {f"A{r}": f"=bookings!A{r}" for r in ROWS} | {f"B{r}": f"=NETWORKDAYS(bookings!B{r},bookings!C{r},holidays!A{r}:A{r + 4})" for r in ROWS},
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-606-loyalty-tenure",
        title="Loyalty Tenure and Tier",
        title_vi="Thâm niên thành viên và hạng",
        difficulty="medium",
        tags=["datedif", "nested-if"],
        build=b606,
        cols=[
            BID,
            (Col("tenure_years", "number", "Complete years from member_since to report_date", "Số năm tròn từ member_since tới report_date"), '=DATEDIF(bookings!H{r},settings!$A$2,"Y")'),
            (Col("tier", "text", '"Platinum" (5+ years), "Gold" (2+ years) or "Member"', '"Platinum" (từ 5 năm), "Gold" (từ 2 năm) hoặc "Member"'), '=IF(B{r}>=5,"Platinum",IF(B{r}>=2,"Gold","Member"))'),
        ],
        wrong={
            "year_difference": ("Subtracts the years (YEAR − YEAR) -> a member who joined in October 2024 has not completed 2 years in July 2026", "Lấy năm trừ năm (YEAR − YEAR) -> thành viên vào tháng 10/2024 chưa tròn 2 năm vào tháng 7/2026", {"B": "=YEAR(settings!$A$2)-YEAR(bookings!H{r})"}),
            "strict_tiers": ("Uses > instead of >= -> exactly 2 or 5 complete years reaches the tier", "Dùng > thay cho >= -> tròn đúng 2 hoặc 5 năm là đạt hạng", {"C": '=IF(B{r}>5,"Platinum",IF(B{r}>2,"Gold","Member"))'}),
            "report_not_anchored": ("Writes settings!A2 without $ -> below row 2 the end date is an empty cell and DATEDIF fails", "Viết settings!A2 không có $ -> dưới dòng 2 ngày kết thúc là ô trống và DATEDIF bị lỗi", {"B": '=DATEDIF(bookings!H{r},settings!A{r},"Y")'}),
        },
        reference=lambda f: (
            lambda ys: frame(f, tenure_years=ys, tier=[tier(y) for y in ys])
        )([years_between(d, REPORT) for d in f["bookings"].member_since]),
        context_en=CONTEXT_EN + " The loyalty tier depends on complete years of membership on the report date.",
        context_vi=CONTEXT_VI + " Hạng thành viên phụ thuộc số năm tham gia tròn tính tới ngày báo cáo.",
        rules=[
            ('`tenure_years` counts **complete** years: `DATEDIF(member_since, report_date, "Y")`.', '`tenure_years` đếm số năm **tròn**: `DATEDIF(member_since, report_date, "Y")`.', "year_difference"),
            ("Tiers include their threshold: 5 years -> Platinum, 2 years -> Gold (`>=`).", "Hạng tính cả ngưỡng: 5 năm -> Platinum, 2 năm -> Gold (`>=`).", "strict_tiers"),
            ("The report date is `settings!$A$2` (absolute).", "Ngày báo cáo là `settings!$A$2` (tuyệt đối).", "report_not_anchored"),
        ],
        approach_en=[
            '`DATEDIF(start, end, "Y")` returns complete years ("M" months, "D" days). The anniversary day counts.',
            '`=DATEDIF(bookings!H2,settings!$A$2,"Y")`.',
            'Tier with nested IF from the highest: `=IF(B2>=5,"Platinum",IF(B2>=2,"Gold","Member"))`. Fill down.',
        ],
        approach_vi=[
            '`DATEDIF(bắt_đầu, kết_thúc, "Y")` trả về số năm tròn ("M" tháng, "D" ngày). Ngày kỷ niệm được tính.',
            '`=DATEDIF(bookings!H2,settings!$A$2,"Y")`.',
            'Xếp hạng bằng IF lồng nhau từ cao xuống: `=IF(B2>=5,"Platinum",IF(B2>=2,"Gold","Member"))`. Kéo xuống.',
        ],
        insight_en="Do Platinum members pay higher nightly rates on average? Is the tier rewarding the right guests?",
        insight_vi="Thành viên Platinum có trả giá phòng trung bình cao hơn không? Hệ thống hạng có đang thưởng đúng khách không?",
        required_functions=["DATEDIF"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-607-arrival-times",
        title="Arrival Date and Time",
        title_vi="Ngày và giờ khách tới",
        difficulty="medium",
        tags=["timestamps", "hour", "int"],
        build=b607,
        cols=[
            BID,
            (Col("arrival_date", "date", "Date part of arrival_at", "Phần ngày của arrival_at"), "=INT(bookings!G{r})"),
            (Col("arrival_hour", "number", "Hour of arrival_at (0-23)", "Giờ của arrival_at (0-23)"), "=HOUR(bookings!G{r})"),
            (Col("slot", "text", '"Early" (before 14:00), "Night" (22:00 or later) or "Standard"', '"Early" (trước 14:00), "Night" (từ 22:00) hoặc "Standard"'), '=IF(C{r}>=22,"Night",IF(C{r}<14,"Early","Standard"))'),
        ],
        wrong={
            "rounds_date": ("Uses ROUND -> an afternoon arrival (time > 12:00) rounds up to the next day; INT drops the time", "Dùng ROUND -> khách tới buổi chiều (sau 12:00) bị làm tròn sang ngày hôm sau; INT bỏ phần giờ", {"B": "=ROUND(bookings!G{r},0)"}),
            "fractional_hour": ("Computes MOD(time,1)*24 -> 14:30 becomes 14.5; HOUR returns the whole hour", "Tính MOD(thời_gian,1)*24 -> 14:30 thành 14.5; HOUR trả về giờ chẵn", {"C": "=MOD(bookings!G{r},1)*24"}),
            "strict_night": ("Uses > 22 -> an arrival at 22:15 (hour 22) is a night arrival", "Dùng > 22 -> khách tới lúc 22:15 (giờ 22) là tới ban đêm", {"D": '=IF(C{r}>22,"Night",IF(C{r}<14,"Early","Standard"))'}),
        },
        reference=lambda f: frame(
            f,
            arrival_date=[serial(t.date()) for t in f["bookings"].arrival_at],
            arrival_hour=[t.hour for t in f["bookings"].arrival_at],
            slot=[arrival_label(t) for t in f["bookings"].arrival_at],
        ),
        formats={"B": DATE_FMT},
        context_en=CONTEXT_EN + " A timestamp is a date number plus a fraction of a day (0.5 = 12:00). Check-in opens at 14:00 and the night desk starts at 22:00.",
        context_vi=CONTEXT_VI + " Dấu thời gian là số ngày cộng một phần của ngày (0.5 = 12:00). Nhận phòng mở lúc 14:00 và ca đêm bắt đầu lúc 22:00.",
        rules=[
            ("`arrival_date` = the date without the time: `INT(arrival_at)` (round down, never to the nearest day).", "`arrival_date` = ngày không kèm giờ: `INT(arrival_at)` (làm tròn xuống, không làm tròn tới ngày gần nhất).", "rounds_date"),
            ("`arrival_hour` = the whole hour, `HOUR(arrival_at)` (14:30 -> 14).", "`arrival_hour` = giờ chẵn, `HOUR(arrival_at)` (14:30 -> 14).", "fractional_hour"),
            ('`slot`: hour **>= 22** -> "Night", hour < 14 -> "Early", else "Standard".', '`slot`: giờ **>= 22** -> "Night", giờ < 14 -> "Early", còn lại "Standard".', "strict_night"),
        ],
        approach_en=[
            "46200.75 means day 46200 at 18:00 (0.75 of a day). `INT` keeps the day, `MOD(x,1)` keeps the time.",
            "`HOUR`, `MINUTE`, `SECOND` read the parts of a time: `=HOUR(bookings!G2)`.",
            'Reuse C2 in the slot: `=IF(C2>=22,"Night",IF(C2<14,"Early","Standard"))`. Fill B2:D2 down.',
        ],
        approach_vi=[
            "46200.75 nghĩa là ngày 46200 lúc 18:00 (0.75 của một ngày). `INT` giữ phần ngày, `MOD(x,1)` giữ phần giờ.",
            "`HOUR`, `MINUTE`, `SECOND` đọc các thành phần của thời gian: `=HOUR(bookings!G2)`.",
            'Dùng lại C2 cho slot: `=IF(C2>=22,"Night",IF(C2<14,"Early","Standard"))`. Kéo B2:D2 xuống.',
        ],
        insight_en="How many guests arrive before check-in opens? Would an early check-in fee be welcome or annoying?",
        insight_vi="Bao nhiêu khách tới trước giờ nhận phòng? Phí nhận phòng sớm sẽ được hoan nghênh hay gây khó chịu?",
        required_functions=["INT", "HOUR"],
    )
)

P.append(
    by_label(
        sheets=[BOOKINGS],
        slug="excel-608-rooms-occupied-on-date",
        title="Rooms Occupied on a Date",
        title_vi="Số phòng có khách vào một ngày",
        difficulty="hard",
        tags=["countifs", "date-ranges"],
        build=b608,
        labels=[serial(d) for d in SATURDAYS],
        label_col=Col("night_of", "date", "Night analysed (already filled in: the Saturdays of July 2026)", "Đêm được phân tích (đã điền sẵn: các Thứ Bảy của tháng 7/2026)"),
        cols=[
            (Col("rooms_occupied", "number", "Confirmed bookings in the hotel that night", "Số lượt đặt Confirmed có khách ở đêm đó"), f'=COUNTIFS(bookings!$C$2:$C${LAST},"<="&$A{{r}},bookings!$D$2:$D${LAST},">"&$A{{r}},bookings!$F$2:$F${LAST},"Confirmed")'),
        ],
        wrong={
            "arrival_excluded": ('Uses "<"&date for check_in -> guests arriving that day sleep there too', 'Dùng "<"&ngày cho check_in -> khách tới trong ngày đó cũng ngủ lại', {"B": f'=COUNTIFS(bookings!$C$2:$C${LAST},"<"&$A{{r}},bookings!$D$2:$D${LAST},">"&$A{{r}},bookings!$F$2:$F${LAST},"Confirmed")'}),
            "departure_included": ('Uses ">="&date for check_out -> guests leaving that day do not sleep there', 'Dùng ">="&ngày cho check_out -> khách trả phòng trong ngày đó không ngủ lại', {"B": f'=COUNTIFS(bookings!$C$2:$C${LAST},"<="&$A{{r}},bookings!$D$2:$D${LAST},">="&$A{{r}},bookings!$F$2:$F${LAST},"Confirmed")'}),
            "includes_cancelled": ("Counts cancelled bookings -> their rooms are empty", "Đếm cả lượt bị hủy -> phòng của họ đang trống", {"B": f'=COUNTIFS(bookings!$C$2:$C${LAST},"<="&$A{{r}},bookings!$D$2:$D${LAST},">"&$A{{r}})'}),
        },
        reference=lambda f: pd.DataFrame(
            {
                "night_of": [serial(d) for d in SATURDAYS],
                "rooms_occupied": [int(((f["bookings"].check_in <= d) & (f["bookings"].check_out > d) & (f["bookings"].status == "Confirmed")).sum()) for d in SATURDAYS],
            }
        ),
        formats={"A": DATE_FMT},
        context_en=CONTEXT_EN + " A guest occupies a room on the night of date D when `check_in` <= D < `check_out`.",
        context_vi=CONTEXT_VI + " Khách chiếm một phòng vào đêm ngày D khi `check_in` <= D < `check_out`.",
        rules=[
            ('The guest has arrived: `check_in` **<=** D (`"<="&$A2`; arriving that day counts).', 'Khách đã tới: `check_in` **<=** D (`"<="&$A2`; tới trong ngày đó vẫn tính).', "arrival_excluded"),
            ('The guest has not left: `check_out` **>** D (the departure day is not a night).', 'Khách chưa đi: `check_out` **>** D (ngày trả phòng không phải một đêm).', "departure_included"),
            ('Only `status` = "Confirmed" counts.', 'Chỉ tính `status` = "Confirmed".', "includes_cancelled"),
        ],
        approach_en=[
            "An interval contains D when it starts on or before D and ends after D: two conditions on two columns.",
            f'`=COUNTIFS(bookings!$C$2:$C${LAST},"<="&$A2,bookings!$D$2:$D${LAST},">"&$A2,bookings!$F$2:$F${LAST},"Confirmed")`.',
            "Fill down to row 5; each row reads its own date in column A.",
        ],
        approach_vi=[
            "Một khoảng chứa D khi nó bắt đầu vào hoặc trước D và kết thúc sau D: hai điều kiện trên hai cột.",
            f'`=COUNTIFS(bookings!$C$2:$C${LAST},"<="&$A2,bookings!$D$2:$D${LAST},">"&$A2,bookings!$F$2:$F${LAST},"Confirmed")`.',
            "Kéo xuống dòng 5; mỗi dòng đọc ngày của mình ở cột A.",
        ],
        insight_en="Which Saturday is the busiest? If the hotel has 12 rooms, what is the occupancy rate of each night?",
        insight_vi="Thứ Bảy nào đông nhất? Nếu khách sạn có 12 phòng, công suất phòng của từng đêm là bao nhiêu?",
        required_functions=["COUNTIFS"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-609-calendar-and-fiscal-periods",
        title="Calendar and Fiscal Periods",
        title_vi="Quý theo lịch và kỳ tài chính",
        difficulty="hard",
        tags=["roundup", "edate", "fiscal-year"],
        build=b609,
        cols=[
            BID,
            (Col("cal_quarter", "number", "Calendar quarter of check_in (1-4)", "Quý theo lịch của check_in (1-4)"), "=ROUNDUP(MONTH(bookings!C{r})/3,0)"),
            (Col("fiscal_year", "number", "Fiscal year (April-March), named by the year it ends", "Năm tài chính (tháng 4-tháng 3), đặt tên theo năm kết thúc"), "=YEAR(EDATE(bookings!C{r},9))"),
            (Col("fiscal_quarter", "number", "Fiscal quarter: April-June = 1 … January-March = 4", "Quý tài chính: tháng 4-6 = 1 … tháng 1-3 = 4"), "=ROUNDUP(MONTH(EDATE(bookings!C{r},-3))/3,0)"),
        ],
        wrong={
            "int_quarter": ("Uses INT(MONTH/3)+1 -> March, June, September and December jump to the next quarter", "Dùng INT(MONTH/3)+1 -> tháng 3, 6, 9 và 12 bị nhảy sang quý sau", {"B": "=INT(MONTH(bookings!C{r})/3)+1"}),
            "calendar_year": ("Uses YEAR(check_in) -> from April the stay belongs to the fiscal year ending next March", "Dùng YEAR(check_in) -> từ tháng 4 kỳ lưu trú thuộc năm tài chính kết thúc vào tháng 3 năm sau", {"C": "=YEAR(bookings!C{r})"}),
            "shift_wrong_way": ("Shifts the date forward 3 months -> April must become month 1, so shift back 3 months", "Dời ngày tới trước 3 tháng -> tháng 4 phải thành tháng 1, nên dời lùi 3 tháng", {"D": "=ROUNDUP(MONTH(EDATE(bookings!C{r},3))/3,0)"}),
        },
        reference=lambda f: frame(
            f,
            cal_quarter=[(d.month - 1) // 3 + 1 for d in f["bookings"].check_in],
            fiscal_year=[d.year + (d.month >= 4) for d in f["bookings"].check_in],
            fiscal_quarter=[((d.month - 4) % 12) // 3 + 1 for d in f["bookings"].check_in],
        ),
        context_en=CONTEXT_EN + " The owner's fiscal year runs from 1 April to 31 March and is named by the year it ends (April 2026 - March 2027 = 2027).",
        context_vi=CONTEXT_VI + " Năm tài chính của chủ khách sạn chạy từ 1/4 tới 31/3 và được đặt tên theo năm kết thúc (tháng 4/2026 - tháng 3/2027 = 2027).",
        rules=[
            ("`cal_quarter` = `ROUNDUP(MONTH(d)/3, 0)` (March = 1, April = 2).", "`cal_quarter` = `ROUNDUP(MONTH(d)/3, 0)` (tháng 3 = 1, tháng 4 = 2).", "int_quarter"),
            ("`fiscal_year`: April-December belong to the **next** calendar year's fiscal year: `YEAR(EDATE(d, 9))`.", "`fiscal_year`: tháng 4-12 thuộc năm tài chính của năm dương lịch **kế tiếp**: `YEAR(EDATE(d, 9))`.", "calendar_year"),
            ("`fiscal_quarter`: shift the date **back** 3 months, then take the calendar quarter: `ROUNDUP(MONTH(EDATE(d,-3))/3,0)`.", "`fiscal_quarter`: dời ngày **lùi** 3 tháng rồi lấy quý theo lịch: `ROUNDUP(MONTH(EDATE(d,-3))/3,0)`.", "shift_wrong_way"),
        ],
        approach_en=[
            "Months 1-3 -> 1, 4-6 -> 2…: `ROUNDUP(month/3, 0)` rounds 1/3, 2/3, 3/3 all up to 1.",
            "`EDATE(date, n)` moves a date by n months. Moving +9 months pushes April-December into the next year: `YEAR(EDATE(d,9))`.",
            "Moving −3 months turns April into January, so the calendar-quarter formula gives fiscal Q1.",
        ],
        approach_vi=[
            "Tháng 1-3 -> 1, 4-6 -> 2…: `ROUNDUP(tháng/3, 0)` làm tròn lên 1/3, 2/3, 3/3 thành 1.",
            "`EDATE(ngày, n)` dịch một ngày đi n tháng. Dịch +9 tháng đẩy tháng 4-12 sang năm sau: `YEAR(EDATE(d,9))`.",
            "Dịch −3 tháng biến tháng 4 thành tháng 1, nên công thức quý theo lịch cho ra quý tài chính 1.",
        ],
        insight_en="Why do companies use a fiscal year that differs from the calendar year? What would the hotel's peak season look like in each view?",
        insight_vi="Vì sao doanh nghiệp dùng năm tài chính khác năm dương lịch? Mùa cao điểm của khách sạn trông thế nào ở mỗi cách nhìn?",
        required_functions=["ROUNDUP", "EDATE"],
    )
)


def ref610(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    b = f["bookings"]
    nights = [overlap(i, o) for i, o in zip(b.check_in, b.check_out, strict=True)]
    return frame(f, nights_in_month=nights, revenue_in_month=[n * r for n, r in zip(nights, b.nightly_rate, strict=True)])


P.append(
    rowwise(
        **COMMON,
        slug="excel-610-nights-inside-a-month",
        title="Nights Inside a Month (Case Study)",
        title_vi="Số đêm nằm trong một tháng (tình huống tổng hợp)",
        difficulty="hard",
        tags=["date-ranges", "min", "max", "eomonth"],
        build=b610,
        cols=[
            BID,
            (Col("nights_in_month", "number", "Nights of the stay that fall inside the month of settings!C2", "Số đêm của kỳ ở nằm trong tháng của settings!C2"), "=MAX(0,MIN(bookings!D{r},EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C{r},settings!$C$2))"),
            (Col("revenue_in_month", "number", "nights_in_month × nightly_rate", "nights_in_month × nightly_rate"), "=B{r}*bookings!E{r}"),
        ],
        wrong={
            "start_not_clipped": ("Starts counting at check_in -> nights before the 1st of the month are counted", "Bắt đầu đếm từ check_in -> các đêm trước ngày 1 của tháng bị tính vào", {"B": "=MAX(0,MIN(bookings!D{r},EOMONTH(settings!$C$2,0)+1)-bookings!C{r})"}),
            "end_off_by_one": ("Clips at EOMONTH without +1 -> the night of the last day of the month is lost", "Cắt ở EOMONTH không cộng 1 -> mất đêm của ngày cuối tháng", {"B": "=MAX(0,MIN(bookings!D{r},EOMONTH(settings!$C$2,0))-MAX(bookings!C{r},settings!$C$2))"}),
            "no_floor": ("Has no MAX(0, …) -> stays outside the month give negative nights", "Thiếu MAX(0, …) -> kỳ ở nằm ngoài tháng cho số đêm âm", {"B": "=MIN(bookings!D{r},EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C{r},settings!$C$2)"}),
        },
        reference=ref610,
        formats={"C": {"format": "number", "decimals": 2}},
        context_en=CONTEXT_EN + " The monthly P&L counts only the nights that fall **inside** the month of `settings!C2` (August 2026); stays can start in July or end in September.",
        context_vi=CONTEXT_VI + " Báo cáo lãi lỗ tháng chỉ tính các đêm nằm **trong** tháng của `settings!C2` (tháng 8/2026); kỳ ở có thể bắt đầu từ tháng 7 hoặc kết thúc vào tháng 9.",
        rules=[
            ("The counted period starts at the **later** of `check_in` and the 1st of the month: `MAX(check_in, settings!$C$2)`.", "Giai đoạn được tính bắt đầu ở ngày **muộn hơn** giữa `check_in` và ngày 1 của tháng: `MAX(check_in, settings!$C$2)`.", "start_not_clipped"),
            ("It ends at the **earlier** of `check_out` and the 1st of the next month: `MIN(check_out, EOMONTH(settings!$C$2,0)+1)`.", "Nó kết thúc ở ngày **sớm hơn** giữa `check_out` và ngày 1 của tháng sau: `MIN(check_out, EOMONTH(settings!$C$2,0)+1)`.", "end_off_by_one"),
            ("A stay outside the month gives **0**, never a negative number: `MAX(0, end − start)`.", "Kỳ ở nằm ngoài tháng cho **0**, không bao giờ âm: `MAX(0, kết_thúc − bắt_đầu)`.", "no_floor"),
        ],
        approach_en=[
            "Overlap of two periods = (earlier end) − (later start), and 0 if that is negative.",
            "The month runs from `settings!$C$2` to `EOMONTH(settings!$C$2,0)+1` (exclusive end, like check_out).",
            "`=MAX(0,MIN(bookings!D2,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C2,settings!$C$2))`, then revenue = `B2*bookings!E2`.",
        ],
        approach_vi=[
            "Phần chồng lấn của hai giai đoạn = (ngày kết thúc sớm hơn) − (ngày bắt đầu muộn hơn), và bằng 0 nếu âm.",
            "Tháng chạy từ `settings!$C$2` tới `EOMONTH(settings!$C$2,0)+1` (điểm cuối không tính, giống check_out).",
            "`=MAX(0,MIN(bookings!D2,EOMONTH(settings!$C$2,0)+1)-MAX(bookings!C2,settings!$C$2))`, rồi doanh thu = `B2*bookings!E2`.",
        ],
        insight_en="Compare August revenue counted by check-in date with revenue counted by nights in August. Why do accountants prefer the second?",
        insight_vi="So doanh thu tháng 8 tính theo ngày nhận phòng với doanh thu tính theo số đêm trong tháng 8. Vì sao kế toán thích cách thứ hai?",
        required_functions=["MAX", "MIN", "EOMONTH"],
    )
)


if __name__ == "__main__":
    raise SystemExit(main(TOPIC["slug"], TOPIC, P))
