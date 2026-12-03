# scripts/authoring/gen_stats_course.py
"""Generate the python problems of the Statistics course (problems/stats-*/python-9TN-*).

    python scripts/authoring/gen_stats_course.py --root problems          # write + check every problem
    python scripts/authoring/gen_stats_course.py --root problems --only python-911-cups-mean-median-mode
    python scripts/authoring/gen_stats_course.py --root problems --more        # the 19 problems added 2026-12-02

Numbering: python-9TN (T = topic position 1-9 in the course, N = problem in the topic).
Datasets are fictional and seeded (stats_authoring.make_data); never edit the CSVs by hand.
Run with packages/grader on PYTHONPATH (the check step grades every file with grader.local).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stats_authoring import Col, OutCol, Problem, Table, Wrong, check_problem, code, write_problem  # noqa: E402

TOPICS = {
    "stats-central-tendency": ("Central Tendency", "Xu hướng trung tâm"),
    "stats-dispersion-outliers": ("Spread & Outliers", "Độ phân tán & outlier"),
    "stats-distributions": ("Distributions", "Phân phối"),
    "stats-probability": ("Probability Basics", "Xác suất cơ bản"),
    "stats-random-variables": ("Random Variables & Common Distributions", "Biến ngẫu nhiên & phân phối thường gặp"),
    "stats-sampling-estimation": ("Sampling & Estimation", "Chọn mẫu & ước lượng"),
    "stats-hypothesis-testing": ("Hypothesis Testing", "Kiểm định giả thuyết"),
    "stats-correlation-regression": ("Correlation & Linear Regression", "Tương quan & hồi quy tuyến tính"),
    "stats-ab-testing": ("Applied A/B Testing", "A/B testing ứng dụng"),
}

SIZE = {"visible": 0, "sample_2": 2, "sample_3": 1, "hidden_1": 1}  # relative size of each test's data


def days(n: int, start: str = "2026-03-01") -> pd.DatetimeIndex:
    return pd.date_range(start, periods=n, freq="D")


# ---------------------------------------------------------------- T1 central tendency
def make_911(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    stores = ["Ben Thanh", "Thao Dien", "Phu My Hung", "Go Vap"][: 3 + (SIZE[test] > 0)]
    n_days = [8, 12, 10, 14][SIZE[test] + (test == "hidden_1")]
    rows = []
    for k, store in enumerate(stores):
        lo = 18 + 6 * k
        for d in days(n_days):
            rows.append({"day": d, "store": store, "cups": int(rng.integers(lo, lo + 9))})
    return {"daily_sales": pd.DataFrame(rows)}


P911 = Problem(
    slug="python-911-cups-mean-median-mode",
    topic="stats-central-tendency",
    title="Cups per Day: Mean, Median and Mode",
    title_vi="Số ly mỗi ngày: mean, median và mode",
    difficulty="easy",
    tags=["mean", "median", "mode", "groupby"],
    tables=[
        Table(
            "daily_sales",
            [
                Col("day", "DATE", "Sales day", "Ngày bán"),
                Col("store", "TEXT", "Kiosk name", "Tên kiosk"),
                Col("cups", "INTEGER", "Cups sold that day", "Số ly bán trong ngày"),
            ],
        )
    ],
    make=make_911,
    context_en="You are a Data Analyst at **BeanBox**, a (fictional) chain of coffee kiosks in Ho Chi Minh City. "
    "`daily_sales` has one row per kiosk per day. Before planning stock, the operations team wants the three "
    "measures of a typical day for each kiosk.",
    context_vi="Bạn là Data Analyst tại **BeanBox**, một chuỗi kiosk cà phê (hư cấu) ở TP.HCM. `daily_sales` có "
    "mỗi kiosk mỗi ngày một dòng. Trước khi lên kế hoạch nhập hàng, team vận hành muốn biết ba thước đo "
    "của một ngày điển hình ở từng kiosk.",
    req_en=[
        "One row per `store`.",
        "`mean_cups` = average cups per day, rounded to **2 decimals**.",
        "`median_cups` = median of the daily cups (with an even number of days it is the average of the two middle values).",
        "`mode_cups` = the most frequent daily value; when several values tie, keep the **smallest**.",
    ],
    req_vi=[
        "Mỗi `store` một dòng.",
        "`mean_cups` = số ly trung bình mỗi ngày, làm tròn **2 chữ số thập phân**.",
        "`median_cups` = trung vị số ly mỗi ngày (số ngày chẵn thì là trung bình của hai giá trị ở giữa).",
        "`mode_cups` = giá trị xuất hiện nhiều nhất; nếu nhiều giá trị bằng số lần, lấy giá trị **nhỏ nhất**.",
    ],
    output=[
        OutCol("store", "Kiosk", "Kiosk"),
        OutCol("mean_cups", "Mean cups per day, 2 decimals", "Số ly trung bình, 2 chữ số thập phân"),
        OutCol("median_cups", "Median cups per day", "Trung vị số ly mỗi ngày"),
        OutCol("mode_cups", "Most frequent value (smallest on ties)", "Giá trị phổ biến nhất (bằng nhau thì lấy nhỏ nhất)"),
    ],
    sort_en="`store` A → Z",
    sort_vi="`store` A → Z",
    solution=code(
        """
        def solve(daily_sales):
            g = daily_sales.groupby("store")["cups"]
            out = pd.DataFrame(
                {
                    "mean_cups": g.mean().round(2),
                    "median_cups": g.median(),
                    "mode_cups": g.agg(lambda s: s.mode().min()),
                }
            ).reset_index()
            return out.sort_values("store")
        """
    ),
    wrongs=[
        Wrong(
            "mode_first_seen",
            "Takes the first value of `value_counts()` as the mode -> on ties it is not the smallest value",
            "Lấy giá trị đầu tiên của `value_counts()` làm mode -> khi bằng nhau thì không phải giá trị nhỏ nhất",
            code(
                """
                def solve(daily_sales):
                    g = daily_sales.groupby("store")["cups"]
                    out = pd.DataFrame(
                        {
                            "mean_cups": g.mean().round(2),
                            "median_cups": g.median(),
                            "mode_cups": g.agg(lambda s: s.value_counts().index[0]),
                        }
                    ).reset_index()
                    return out.sort_values("store")
                """
            ),
        ),
        Wrong(
            "median_upper_middle",
            "Picks the element at position n // 2 of the sorted values -> wrong median when the number of days is even",
            "Lấy phần tử ở vị trí n // 2 của dãy đã sắp -> sai trung vị khi số ngày chẵn",
            code(
                """
                def solve(daily_sales):
                    g = daily_sales.groupby("store")["cups"]
                    out = pd.DataFrame(
                        {
                            "mean_cups": g.mean().round(2),
                            "median_cups": g.agg(lambda s: s.sort_values().iloc[len(s) // 2]),
                            "mode_cups": g.agg(lambda s: s.mode().min()),
                        }
                    ).reset_index()
                    return out.sort_values("store")
                """
            ),
        ),
    ],
    approach_en=[
        "Group by `store` and select `cups`.",
        "`mean()` and `median()` give the first two measures; `median()` already averages the two middle values.",
        "`Series.mode()` returns every most frequent value in ascending order, so `.mode().min()` keeps the smallest on ties.",
        "Round the mean, put the group key back as a column and sort by store.",
    ],
    approach_vi=[
        "Nhóm theo `store` và chọn cột `cups`.",
        "`mean()` và `median()` cho hai thước đo đầu; `median()` đã tự lấy trung bình hai giá trị ở giữa.",
        "`Series.mode()` trả về mọi giá trị phổ biến nhất theo thứ tự tăng dần, nên `.mode().min()` giữ giá trị nhỏ nhất khi bằng nhau.",
        "Làm tròn mean, đưa khóa nhóm về thành cột và sắp theo store.",
    ],
    seed=11,
)


def make_912(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    channels = ["App", "Web", "Marketplace", "Social"][: 3 + (SIZE[test] > 0)]
    n_months = [6, 9, 12, 8][SIZE[test] + (test == "hidden_1")]
    months = pd.date_range("2025-07-01", periods=n_months, freq="MS")
    rows = []
    for ch in channels:
        for m in months:
            rows.append(
                {
                    "month": m,
                    "channel": ch,
                    "orders": int(rng.integers(40, 3200)),
                    "aov": round(float(rng.uniform(150, 460)), 2),
                }
            )
    return {"channel_months": pd.DataFrame(rows)}


P912 = Problem(
    slug="python-912-weighted-aov-by-channel",
    topic="stats-central-tendency",
    title="Weighted AOV by Channel",
    title_vi="AOV có trọng số theo kênh",
    difficulty="medium",
    tags=["weighted-average", "mean", "groupby"],
    tables=[
        Table(
            "channel_months",
            [
                Col("month", "DATE", "First day of the month", "Ngày đầu tháng"),
                Col("channel", "TEXT", "Sales channel", "Kênh bán"),
                Col("orders", "INTEGER", "Orders in that month", "Số đơn trong tháng"),
                Col("aov", "NUMERIC", "Average order value of that month (thousand VND)", "Giá trị đơn trung bình của tháng (nghìn đồng)"),
            ],
        )
    ],
    make=make_912,
    context_en="**ShopSphere** (fictional) reports one average order value (AOV) per channel per month in "
    "`channel_months`. A manager averaged the monthly AOVs and got a number that does not match finance. "
    "Show both the simple average and the correct order-weighted AOV for each channel.",
    context_vi="**ShopSphere** (hư cấu) báo cáo mỗi kênh mỗi tháng một giá trị đơn trung bình (AOV) trong "
    "`channel_months`. Một quản lý lấy trung bình các AOV theo tháng và ra con số không khớp với bộ phận tài "
    "chính. Hãy đưa ra cả trung bình đơn giản lẫn AOV có trọng số theo số đơn cho từng kênh.",
    req_en=[
        "One row per `channel`.",
        "`simple_avg_aov` = plain average of the monthly `aov` values, rounded to **2 decimals**.",
        "`weighted_aov` = total revenue / total orders = `sum(orders × aov) / sum(orders)`, rounded to **2 decimals**.",
        "Sort by `weighted_aov` from high to low.",
    ],
    req_vi=[
        "Mỗi `channel` một dòng.",
        "`simple_avg_aov` = trung bình cộng các giá trị `aov` theo tháng, làm tròn **2 chữ số thập phân**.",
        "`weighted_aov` = tổng doanh thu / tổng số đơn = `sum(orders × aov) / sum(orders)`, làm tròn **2 chữ số thập phân**.",
        "Sắp theo `weighted_aov` từ cao xuống thấp.",
    ],
    output=[
        OutCol("channel", "Channel", "Kênh"),
        OutCol("simple_avg_aov", "Average of monthly AOVs, 2 decimals", "Trung bình AOV các tháng, 2 chữ số thập phân"),
        OutCol("weighted_aov", "Order-weighted AOV, 2 decimals", "AOV có trọng số theo số đơn, 2 chữ số thập phân"),
    ],
    sort_en="`weighted_aov` descending",
    sort_vi="`weighted_aov` giảm dần",
    solution=code(
        """
        def solve(channel_months):
            df = channel_months.assign(revenue=channel_months["orders"] * channel_months["aov"])
            g = df.groupby("channel", as_index=False).agg(
                simple_avg_aov=("aov", "mean"), revenue=("revenue", "sum"), orders=("orders", "sum")
            )
            g["weighted_aov"] = g["revenue"] / g["orders"]
            out = g[["channel", "simple_avg_aov", "weighted_aov"]].round(2)
            return out.sort_values("weighted_aov", ascending=False)
        """
    ),
    wrongs=[
        Wrong(
            "simple_as_weighted",
            "Uses the plain average of monthly AOVs as the weighted AOV -> months with few orders count as much as busy months",
            "Dùng trung bình cộng AOV các tháng làm AOV có trọng số -> tháng ít đơn được tính nặng ngang tháng nhiều đơn",
            code(
                """
                def solve(channel_months):
                    g = channel_months.groupby("channel", as_index=False)["aov"].mean()
                    g["simple_avg_aov"] = g["aov"].round(2)
                    g["weighted_aov"] = g["aov"].round(2)
                    return g[["channel", "simple_avg_aov", "weighted_aov"]].sort_values("weighted_aov", ascending=False)
                """
            ),
        ),
        Wrong(
            "divides_by_months",
            "Divides total revenue by the number of months instead of the number of orders",
            "Chia tổng doanh thu cho số tháng thay vì cho tổng số đơn",
            code(
                """
                def solve(channel_months):
                    df = channel_months.assign(revenue=channel_months["orders"] * channel_months["aov"])
                    g = df.groupby("channel", as_index=False).agg(
                        simple_avg_aov=("aov", "mean"), revenue=("revenue", "sum"), months=("month", "count")
                    )
                    g["weighted_aov"] = g["revenue"] / g["months"]
                    out = g[["channel", "simple_avg_aov", "weighted_aov"]].round(2)
                    return out.sort_values("weighted_aov", ascending=False)
                """
            ),
        ),
    ],
    approach_en=[
        "Revenue of a month = `orders × aov`; add it as a column.",
        "Group by channel: mean of `aov`, sum of revenue, sum of orders.",
        "Weighted AOV = summed revenue / summed orders, so a busy month weighs more than a quiet one.",
        "Round both averages and sort by `weighted_aov` descending.",
    ],
    approach_vi=[
        "Doanh thu một tháng = `orders × aov`; thêm thành một cột.",
        "Nhóm theo kênh: trung bình `aov`, tổng doanh thu, tổng số đơn.",
        "AOV có trọng số = tổng doanh thu / tổng số đơn, nên tháng đông đơn nặng ký hơn tháng vắng.",
        "Làm tròn cả hai giá trị trung bình và sắp `weighted_aov` giảm dần.",
    ],
    seed=12,
)


# ---------------------------------------------------------------- T2 spread & outliers
def make_921(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    stores = ["District 1", "District 3", "Binh Thanh", "Thu Duc"][: 3 + (SIZE[test] > 0)]
    n_days = [8, 10, 14, 12][SIZE[test] + (test == "hidden_1")]
    rows = []
    for store in stores:
        mean = float(rng.uniform(900, 9000))
        sd = mean * float(rng.uniform(0.05, 0.35))
        for d in days(n_days):
            rows.append({"day": d, "store": store, "revenue": round(max(50.0, float(rng.normal(mean, sd))), 2)})
    return {"daily_revenue": pd.DataFrame(rows)}


P921 = Problem(
    slug="python-921-revenue-stability-sd-cv",
    topic="stats-dispersion-outliers",
    title="Which Store Has the Most Stable Revenue?",
    title_vi="Cửa hàng nào có doanh thu ổn định nhất?",
    difficulty="easy",
    tags=["standard-deviation", "coefficient-of-variation", "groupby"],
    tables=[
        Table(
            "daily_revenue",
            [
                Col("day", "DATE", "Sales day", "Ngày bán"),
                Col("store", "TEXT", "Store", "Cửa hàng"),
                Col("revenue", "NUMERIC", "Revenue that day (USD)", "Doanh thu trong ngày (USD)"),
            ],
        )
    ],
    make=make_921,
    context_en="**FreshMart** (fictional) runs stores of very different sizes. The finance team wants to know "
    "which store has the most **stable** daily revenue. Comparing standard deviations is unfair when means "
    "differ, so they also want the coefficient of variation (CV).",
    context_vi="**FreshMart** (hư cấu) có các cửa hàng quy mô rất khác nhau. Team tài chính muốn biết cửa hàng "
    "nào có doanh thu hằng ngày **ổn định** nhất. So độ lệch chuẩn là không công bằng khi mean khác nhau, nên "
    "cần thêm hệ số biến thiên (CV).",
    req_en=[
        "One row per `store`.",
        "`sd_revenue` is the **sample** standard deviation (divide by n − 1, the pandas default).",
        "`cv_pct` = sd / mean × 100, computed from the unrounded values.",
        "Round `mean_revenue`, `sd_revenue` and `cv_pct` to **2 decimals**; sort by `cv_pct` from low to high (most stable first).",
    ],
    req_vi=[
        "Mỗi `store` một dòng.",
        "`sd_revenue` là độ lệch chuẩn **mẫu** (chia cho n − 1, mặc định của pandas).",
        "`cv_pct` = sd / mean × 100, tính từ giá trị chưa làm tròn.",
        "Làm tròn `mean_revenue`, `sd_revenue` và `cv_pct` **2 chữ số thập phân**; sắp `cv_pct` từ thấp đến cao (ổn định nhất lên đầu).",
    ],
    output=[
        OutCol("store", "Store", "Cửa hàng"),
        OutCol("mean_revenue", "Mean daily revenue, 2 decimals", "Doanh thu trung bình mỗi ngày, 2 chữ số"),
        OutCol("sd_revenue", "Sample standard deviation, 2 decimals", "Độ lệch chuẩn mẫu, 2 chữ số"),
        OutCol("cv_pct", "Coefficient of variation in %, 2 decimals", "Hệ số biến thiên (%), 2 chữ số"),
    ],
    sort_en="`cv_pct` ascending",
    sort_vi="`cv_pct` tăng dần",
    solution=code(
        """
        def solve(daily_revenue):
            g = daily_revenue.groupby("store", as_index=False)["revenue"].agg(mean_revenue="mean", sd_revenue="std")
            g["cv_pct"] = g["sd_revenue"] / g["mean_revenue"] * 100
            return g.round(2).sort_values("cv_pct")
        """
    ),
    wrongs=[
        Wrong(
            "population_sd",
            "Uses the population standard deviation (ddof=0, like `np.std`) instead of the sample one",
            "Dùng độ lệch chuẩn tổng thể (ddof=0, như `np.std`) thay vì độ lệch chuẩn mẫu",
            code(
                """
                def solve(daily_revenue):
                    g = daily_revenue.groupby("store", as_index=False)["revenue"].agg(
                        mean_revenue="mean", sd_revenue=lambda s: np.std(s)
                    )
                    g["cv_pct"] = g["sd_revenue"] / g["mean_revenue"] * 100
                    return g.round(2).sort_values("cv_pct")
                """
            ),
        ),
        Wrong(
            "sort_by_sd",
            "Ranks stability by the standard deviation instead of the CV -> big stores always look less stable",
            "Xếp độ ổn định theo độ lệch chuẩn thay vì CV -> cửa hàng lớn luôn trông kém ổn định",
            code(
                """
                def solve(daily_revenue):
                    g = daily_revenue.groupby("store", as_index=False)["revenue"].agg(mean_revenue="mean", sd_revenue="std")
                    g["cv_pct"] = g["sd_revenue"] / g["mean_revenue"] * 100
                    return g.round(2).sort_values("sd_revenue")
                """
            ),
        ),
    ],
    approach_en=[
        "Group by store and aggregate `revenue` with `mean` and `std` (pandas `std` uses n − 1).",
        "CV = sd / mean × 100 puts stores of different sizes on the same scale.",
        "Round and sort by `cv_pct` ascending.",
    ],
    approach_vi=[
        "Nhóm theo store và tổng hợp `revenue` bằng `mean` và `std` (`std` của pandas chia cho n − 1).",
        "CV = sd / mean × 100 đưa các cửa hàng quy mô khác nhau về cùng một thang đo.",
        "Làm tròn và sắp `cv_pct` tăng dần.",
    ],
    seed=21,
)


def make_922(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    n = [24, 40, 32, 36][SIZE[test] + (test == "hidden_1")]
    base = np.round(rng.normal(32, 5, n), 1)
    extra = [round(float(rng.uniform(55, 75)), 1), round(float(rng.uniform(4, 9)), 1)]
    values = np.concatenate([base, extra])
    # a borderline value whose sample z-score is just under 2.5 (population z just over it)
    for cand in np.arange(values.mean() + 2 * values.std(ddof=1), values.mean() + 4 * values.std(ddof=1), 0.1):
        arr = np.append(values, round(float(cand), 1))
        z1 = (arr[-1] - arr.mean()) / arr.std(ddof=1)
        z0 = (arr[-1] - arr.mean()) / arr.std(ddof=0)
        if 2.44 < z1 < 2.5 and z0 > 2.5:
            values = arr
            break
    rng.shuffle(values)
    ids = np.arange(5001, 5001 + len(values))
    return {"deliveries": pd.DataFrame({"order_id": ids, "minutes": values})}


P922 = Problem(
    slug="python-922-delivery-outliers-iqr-z",
    topic="stats-dispersion-outliers",
    title="Flag Delivery Outliers with IQR and z-score",
    title_vi="Gắn cờ outlier thời gian giao bằng IQR và z-score",
    difficulty="medium",
    tags=["outliers", "iqr", "z-score", "quantile"],
    tables=[
        Table(
            "deliveries",
            [
                Col("order_id", "INTEGER", "Order ID (unique)", "Mã đơn (duy nhất)"),
                Col("minutes", "NUMERIC", "Delivery time in minutes", "Thời gian giao (phút)"),
            ],
        )
    ],
    make=make_922,
    context_en="**GoFood** (fictional) wants to review unusual deliveries before the weekly ops meeting. Flag every "
    "order that is an outlier by the IQR rule, by the z-score rule, or both.",
    context_vi="**GoFood** (hư cấu) muốn xem lại các đơn giao bất thường trước buổi họp vận hành tuần. Hãy gắn cờ "
    "mọi đơn là outlier theo quy tắc IQR, theo z-score, hoặc cả hai.",
    req_en=[
        "IQR rule: Q1 and Q3 with pandas `quantile` (default linear interpolation); an outlier is below "
        "Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR.",
        "z-score rule: z = (minutes − mean) / sample sd (n − 1); an outlier has |z| > 2.5. Mean and sd use every order.",
        "Return only orders flagged by **at least one** rule, with `iqr_flag` and `z_flag` as 1 / 0, sorted by `order_id`.",
    ],
    req_vi=[
        "Quy tắc IQR: Q1 và Q3 bằng `quantile` của pandas (nội suy tuyến tính mặc định); outlier nằm dưới "
        "Q1 − 1.5 × IQR hoặc trên Q3 + 1.5 × IQR.",
        "Quy tắc z-score: z = (minutes − mean) / sd mẫu (n − 1); outlier có |z| > 2.5. Mean và sd tính trên mọi đơn.",
        "Chỉ trả về các đơn bị gắn cờ bởi **ít nhất một** quy tắc, `iqr_flag` và `z_flag` là 1 / 0, sắp theo `order_id`.",
    ],
    output=[
        OutCol("order_id", "Order ID", "Mã đơn"),
        OutCol("minutes", "Delivery minutes", "Số phút giao"),
        OutCol("iqr_flag", "1 if outside the IQR fences, else 0", "1 nếu nằm ngoài hàng rào IQR, ngược lại 0"),
        OutCol("z_flag", "1 if |z| > 2.5, else 0", "1 nếu |z| > 2.5, ngược lại 0"),
    ],
    sort_en="`order_id` ascending",
    sort_vi="`order_id` tăng dần",
    solution=code(
        """
        def solve(deliveries):
            m = deliveries["minutes"]
            q1, q3 = m.quantile(0.25), m.quantile(0.75)
            iqr = q3 - q1
            z = (m - m.mean()) / m.std()
            out = deliveries.assign(
                iqr_flag=((m < q1 - 1.5 * iqr) | (m > q3 + 1.5 * iqr)).astype(int),
                z_flag=(z.abs() > 2.5).astype(int),
            )
            out = out[(out["iqr_flag"] == 1) | (out["z_flag"] == 1)]
            return out[["order_id", "minutes", "iqr_flag", "z_flag"]].sort_values("order_id")
        """
    ),
    wrongs=[
        Wrong(
            "z_population_sd",
            "Computes z with the population sd (ddof=0) -> borderline orders get flagged by mistake",
            "Tính z bằng sd tổng thể (ddof=0) -> các đơn sát ngưỡng bị gắn cờ nhầm",
            code(
                """
                def solve(deliveries):
                    m = deliveries["minutes"]
                    q1, q3 = m.quantile(0.25), m.quantile(0.75)
                    iqr = q3 - q1
                    z = (m - m.mean()) / m.std(ddof=0)
                    out = deliveries.assign(
                        iqr_flag=((m < q1 - 1.5 * iqr) | (m > q3 + 1.5 * iqr)).astype(int),
                        z_flag=(z.abs() > 2.5).astype(int),
                    )
                    out = out[(out["iqr_flag"] == 1) | (out["z_flag"] == 1)]
                    return out[["order_id", "minutes", "iqr_flag", "z_flag"]].sort_values("order_id")
                """
            ),
        ),
        Wrong(
            "both_instead_of_either",
            "Keeps only orders flagged by both rules (AND) instead of at least one (OR)",
            "Chỉ giữ đơn bị cả hai quy tắc gắn cờ (AND) thay vì ít nhất một quy tắc (OR)",
            code(
                """
                def solve(deliveries):
                    m = deliveries["minutes"]
                    q1, q3 = m.quantile(0.25), m.quantile(0.75)
                    iqr = q3 - q1
                    z = (m - m.mean()) / m.std()
                    out = deliveries.assign(
                        iqr_flag=((m < q1 - 1.5 * iqr) | (m > q3 + 1.5 * iqr)).astype(int),
                        z_flag=(z.abs() > 2.5).astype(int),
                    )
                    out = out[(out["iqr_flag"] == 1) & (out["z_flag"] == 1)]
                    return out[["order_id", "minutes", "iqr_flag", "z_flag"]].sort_values("order_id")
                """
            ),
        ),
    ],
    approach_en=[
        "Compute Q1, Q3 and IQR = Q3 − Q1 on `minutes`, then the two fences.",
        "Compute z with the mean and the sample sd (`Series.std()` already uses n − 1).",
        "Turn both conditions into 1 / 0 columns with `.astype(int)`.",
        "Keep rows where either flag is 1 (`|`), select the columns and sort.",
    ],
    approach_vi=[
        "Tính Q1, Q3 và IQR = Q3 − Q1 trên `minutes`, rồi hai hàng rào.",
        "Tính z bằng mean và sd mẫu (`Series.std()` đã chia cho n − 1).",
        "Đổi hai điều kiện thành cột 1 / 0 bằng `.astype(int)`.",
        "Giữ các dòng có ít nhất một cờ bằng 1 (`|`), chọn cột và sắp xếp.",
    ],
    seed=22,
)


# ---------------------------------------------------------------- T3 distributions
BANDS = ["0-99", "100-199", "200-299", "300-399", "400-499", "500+"]


def make_931(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    n = [26, 60, 40, 48][SIZE[test] + (test == "hidden_1")]
    prices = np.round(rng.gamma(2.2, 90, n), 2)
    if test == "visible":
        prices = prices[(prices < 400) | (prices >= 500)]  # one empty band
        prices = np.concatenate([prices, [100.0, 300.0, 200.0]])  # values exactly on band edges
    else:
        prices = np.concatenate([prices, [float(rng.choice([100, 200, 300, 400]))]])
    prices = np.clip(prices, 1, None)
    return {"products": pd.DataFrame({"product_id": np.arange(301, 301 + len(prices)), "price": prices})}


P931 = Problem(
    slug="python-931-price-band-frequency",
    topic="stats-distributions",
    title="Frequency Table of Price Bands",
    title_vi="Bảng tần suất theo khoảng giá",
    difficulty="easy",
    tags=["histogram", "bins", "frequency", "pd-cut"],
    tables=[
        Table(
            "products",
            [
                Col("product_id", "INTEGER", "Product ID", "Mã sản phẩm"),
                Col("price", "NUMERIC", "Price (thousand VND)", "Giá (nghìn đồng)"),
            ],
        )
    ],
    make=make_931,
    context_en="The merchandising team at **HomeNest** (fictional) wants the frequency table behind a price "
    "histogram: how many products fall into each 100-thousand-VND band.",
    context_vi="Team ngành hàng của **HomeNest** (hư cấu) muốn có bảng tần suất phía sau biểu đồ histogram giá: "
    "bao nhiêu sản phẩm rơi vào mỗi khoảng 100 nghìn đồng.",
    req_en=[
        "Bands: `0-99`, `100-199`, `200-299`, `300-399`, `400-499`, `500+`. A band includes its lower edge "
        "and excludes its upper edge, so a price of exactly 100 is in `100-199`.",
        "Return **all six bands in this order**, with 0 for an empty band.",
        "`share_pct` = products in the band / all products × 100, rounded to **2 decimals**.",
    ],
    req_vi=[
        "Các khoảng: `0-99`, `100-199`, `200-299`, `300-399`, `400-499`, `500+`. Mỗi khoảng gồm cận dưới và "
        "không gồm cận trên, nên giá đúng bằng 100 thuộc `100-199`.",
        "Trả về **đủ sáu khoảng theo đúng thứ tự này**, khoảng rỗng ghi 0.",
        "`share_pct` = số sản phẩm trong khoảng / tổng số sản phẩm × 100, làm tròn **2 chữ số thập phân**.",
    ],
    output=[
        OutCol("price_band", "Band label", "Nhãn khoảng giá"),
        OutCol("products", "Number of products", "Số sản phẩm"),
        OutCol("share_pct", "Share of all products in %, 2 decimals", "Tỷ trọng trên tổng sản phẩm (%), 2 chữ số"),
    ],
    sort_en="bands from the cheapest to `500+`",
    sort_vi="các khoảng từ rẻ nhất đến `500+`",
    solution=code(
        """
        LABELS = ["0-99", "100-199", "200-299", "300-399", "400-499", "500+"]


        def solve(products):
            band = pd.cut(
                products["price"], bins=[0, 100, 200, 300, 400, 500, np.inf], right=False, labels=LABELS
            )
            counts = band.value_counts().reindex(LABELS, fill_value=0)
            out = pd.DataFrame({"price_band": LABELS, "products": counts.to_numpy()})
            out["share_pct"] = (out["products"] / len(products) * 100).round(2)
            return out
        """
    ),
    wrongs=[
        Wrong(
            "right_closed_bins",
            "Uses `pd.cut` with the default `right=True` -> a price of exactly 100, 200… lands in the band below",
            "Dùng `pd.cut` với mặc định `right=True` -> giá đúng bằng 100, 200… rơi vào khoảng bên dưới",
            code(
                """
                LABELS = ["0-99", "100-199", "200-299", "300-399", "400-499", "500+"]


                def solve(products):
                    band = pd.cut(products["price"], bins=[0, 100, 200, 300, 400, 500, np.inf], labels=LABELS)
                    counts = band.value_counts().reindex(LABELS, fill_value=0)
                    out = pd.DataFrame({"price_band": LABELS, "products": counts.to_numpy()})
                    out["share_pct"] = (out["products"] / len(products) * 100).round(2)
                    return out
                """
            ),
        ),
        Wrong(
            "skips_empty_bands",
            "Drops bands with no products instead of showing them with 0",
            "Bỏ mất các khoảng không có sản phẩm thay vì hiện với giá trị 0",
            code(
                """
                LABELS = ["0-99", "100-199", "200-299", "300-399", "400-499", "500+"]


                def solve(products):
                    band = pd.cut(
                        products["price"], bins=[0, 100, 200, 300, 400, 500, np.inf], right=False, labels=LABELS
                    )
                    counts = band.value_counts().reindex(LABELS)
                    counts = counts[counts > 0]
                    out = pd.DataFrame({"price_band": counts.index.astype(str), "products": counts.to_numpy()})
                    out["share_pct"] = (out["products"] / len(products) * 100).round(2)
                    return out
                """
            ),
        ),
    ],
    approach_en=[
        "`pd.cut(..., bins=[0, 100, …, 500, np.inf], right=False, labels=…)` puts each price in a band that "
        "includes its lower edge.",
        "`value_counts().reindex(LABELS, fill_value=0)` keeps every band, in order, even when it is empty.",
        "Divide by the number of products for the share and round.",
    ],
    approach_vi=[
        "`pd.cut(..., bins=[0, 100, …, 500, np.inf], right=False, labels=…)` đưa mỗi giá vào khoảng có chứa cận dưới.",
        "`value_counts().reindex(LABELS, fill_value=0)` giữ đủ mọi khoảng theo thứ tự, kể cả khoảng rỗng.",
        "Chia cho tổng số sản phẩm để ra tỷ trọng rồi làm tròn.",
    ],
    seed=31,
)


def make_932(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    cities = ["Hanoi", "HCMC", "Da Nang", "Can Tho"][: 3 + (SIZE[test] > 0)]
    per_city = [18, 30, 24, 26][SIZE[test] + (test == "hidden_1")]
    rows = []
    oid = 70001
    for k, city in enumerate(cities):
        for _ in range(per_city + int(rng.integers(0, 5))):
            rows.append({"order_id": oid, "city": city, "minutes": round(float(rng.lognormal(3.3 + 0.1 * k, 0.4)), 1)})
            oid += 1
    return {"deliveries": pd.DataFrame(rows)}


P932 = Problem(
    slug="python-932-delivery-time-percentiles",
    topic="stats-distributions",
    title="P50, P90 and P99 Delivery Time by City",
    title_vi="P50, P90 và P99 thời gian giao theo thành phố",
    difficulty="medium",
    tags=["percentile", "quantile", "skewed-distribution", "groupby"],
    tables=[
        Table(
            "deliveries",
            [
                Col("order_id", "INTEGER", "Order ID", "Mã đơn"),
                Col("city", "TEXT", "City", "Thành phố"),
                Col("minutes", "NUMERIC", "Delivery time in minutes", "Thời gian giao (phút)"),
            ],
        )
    ],
    make=make_932,
    context_en="Delivery times at **GoFood** (fictional) are right-skewed: most orders are quick, a few take very "
    "long. The service-level agreement is written with percentiles, not the mean.",
    context_vi="Thời gian giao của **GoFood** (hư cấu) bị lệch phải: phần lớn đơn giao nhanh, một số ít rất lâu. "
    "Cam kết chất lượng dịch vụ (SLA) được viết bằng percentile chứ không bằng mean.",
    req_en=[
        "One row per `city` with the number of `orders`.",
        "`p50`, `p90`, `p99` = the 50th, 90th and 99th percentiles of `minutes` in the city, using pandas "
        "`quantile` with its default linear interpolation.",
        "Round the three percentiles to **1 decimal**; sort by `city` A → Z.",
    ],
    req_vi=[
        "Mỗi `city` một dòng, kèm số đơn `orders`.",
        "`p50`, `p90`, `p99` = percentile thứ 50, 90 và 99 của `minutes` trong thành phố, dùng `quantile` của "
        "pandas với nội suy tuyến tính mặc định.",
        "Làm tròn ba percentile **1 chữ số thập phân**; sắp `city` A → Z.",
    ],
    output=[
        OutCol("city", "City", "Thành phố"),
        OutCol("orders", "Number of orders", "Số đơn"),
        OutCol("p50", "Median delivery minutes, 1 decimal", "Trung vị số phút giao, 1 chữ số"),
        OutCol("p90", "90th percentile, 1 decimal", "Percentile 90, 1 chữ số"),
        OutCol("p99", "99th percentile, 1 decimal", "Percentile 99, 1 chữ số"),
    ],
    sort_en="`city` A → Z",
    sort_vi="`city` A → Z",
    solution=code(
        """
        def solve(deliveries):
            g = deliveries.groupby("city")["minutes"]
            out = pd.DataFrame(
                {
                    "orders": g.size(),
                    "p50": g.quantile(0.5),
                    "p90": g.quantile(0.9),
                    "p99": g.quantile(0.99),
                }
            ).reset_index()
            out[["p50", "p90", "p99"]] = out[["p50", "p90", "p99"]].round(1)
            return out.sort_values("city")
        """
    ),
    wrongs=[
        Wrong(
            "lower_interpolation",
            "Uses `interpolation='lower'` (nearest rank below) instead of the default linear interpolation",
            "Dùng `interpolation='lower'` (lấy hạng gần nhất bên dưới) thay vì nội suy tuyến tính mặc định",
            code(
                """
                def solve(deliveries):
                    g = deliveries.groupby("city")["minutes"]
                    out = pd.DataFrame(
                        {
                            "orders": g.size(),
                            "p50": g.quantile(0.5, interpolation="lower"),
                            "p90": g.quantile(0.9, interpolation="lower"),
                            "p99": g.quantile(0.99, interpolation="lower"),
                        }
                    ).reset_index()
                    out[["p50", "p90", "p99"]] = out[["p50", "p90", "p99"]].round(1)
                    return out.sort_values("city")
                """
            ),
        ),
        Wrong(
            "percentiles_of_all_cities",
            "Computes the percentiles on all orders and repeats them for every city",
            "Tính percentile trên toàn bộ đơn rồi lặp lại cho mọi thành phố",
            code(
                """
                def solve(deliveries):
                    m = deliveries["minutes"]
                    out = deliveries.groupby("city", as_index=False).size().rename(columns={"size": "orders"})
                    out["p50"] = round(m.quantile(0.5), 1)
                    out["p90"] = round(m.quantile(0.9), 1)
                    out["p99"] = round(m.quantile(0.99), 1)
                    return out.sort_values("city")
                """
            ),
        ),
    ],
    approach_en=[
        "Group by city and select `minutes`.",
        "`size()` counts orders; `quantile(0.5)`, `quantile(0.9)`, `quantile(0.99)` give the percentiles per city.",
        "Round the percentile columns to 1 decimal and sort by city.",
    ],
    approach_vi=[
        "Nhóm theo city và chọn cột `minutes`.",
        "`size()` đếm số đơn; `quantile(0.5)`, `quantile(0.9)`, `quantile(0.99)` cho percentile của từng thành phố.",
        "Làm tròn các cột percentile 1 chữ số và sắp theo city.",
    ],
    seed=32,
)


# ---------------------------------------------------------------- T4 probability
def make_941(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    n_cust = [20, 45, 30, 38][SIZE[test] + (test == "hidden_1")]
    rows = []
    oid = 1
    for c in range(n_cust):
        k = int(rng.choice([1, 1, 1, 2, 2, 3, 4]))
        for _ in range(k):
            rows.append({"order_id": oid, "customer_id": 800 + c, "order_date": pd.Timestamp("2026-01-01") + pd.Timedelta(days=int(rng.integers(0, 90)))})
            oid += 1
    df = pd.DataFrame(rows).sample(frac=1, random_state=int(rng.integers(0, 10_000))).reset_index(drop=True)
    return {"orders": df}


P941 = Problem(
    slug="python-941-repeat-purchase-probability",
    topic="stats-probability",
    title="Probability That a Customer Buys Again",
    title_vi="Xác suất khách hàng mua lại",
    difficulty="easy",
    tags=["probability", "groupby", "nunique"],
    tables=[
        Table(
            "orders",
            [
                Col("order_id", "INTEGER", "Order ID", "Mã đơn"),
                Col("customer_id", "INTEGER", "Customer ID", "Mã khách hàng"),
                Col("order_date", "DATE", "Order date", "Ngày đặt"),
            ],
        )
    ],
    make=make_941,
    context_en="**PetPal** (fictional) wants a simple estimate: if we pick one customer at random, what is the "
    "probability that they ordered more than once this quarter?",
    context_vi="**PetPal** (hư cấu) muốn một ước lượng đơn giản: nếu chọn ngẫu nhiên một khách hàng, xác suất "
    "người đó đặt hàng nhiều hơn một lần trong quý là bao nhiêu?",
    req_en=[
        "`customers` = number of distinct customers.",
        "`repeat_customers` = customers with **2 or more** orders.",
        "`repeat_rate` = repeat_customers / customers, rounded to **4 decimals**. Return one row.",
    ],
    req_vi=[
        "`customers` = số khách hàng khác nhau.",
        "`repeat_customers` = số khách có **từ 2 đơn trở lên**.",
        "`repeat_rate` = repeat_customers / customers, làm tròn **4 chữ số thập phân**. Trả về một dòng.",
    ],
    output=[
        OutCol("customers", "Distinct customers", "Số khách hàng khác nhau"),
        OutCol("repeat_customers", "Customers with 2+ orders", "Số khách có từ 2 đơn"),
        OutCol("repeat_rate", "Probability of a repeat customer, 4 decimals", "Xác suất là khách mua lại, 4 chữ số"),
    ],
    sort_en="one row",
    sort_vi="một dòng",
    solution=code(
        """
        def solve(orders):
            per_customer = orders.groupby("customer_id")["order_id"].count()
            customers = len(per_customer)
            repeat = int((per_customer >= 2).sum())
            return pd.DataFrame(
                {"customers": [customers], "repeat_customers": [repeat], "repeat_rate": [round(repeat / customers, 4)]}
            )
        """
    ),
    wrongs=[
        Wrong(
            "orders_as_denominator",
            "Divides by the number of orders instead of the number of customers",
            "Chia cho số đơn thay vì số khách hàng",
            code(
                """
                def solve(orders):
                    per_customer = orders.groupby("customer_id")["order_id"].count()
                    repeat = int((per_customer >= 2).sum())
                    return pd.DataFrame(
                        {
                            "customers": [len(per_customer)],
                            "repeat_customers": [repeat],
                            "repeat_rate": [round(repeat / len(orders), 4)],
                        }
                    )
                """
            ),
        ),
        Wrong(
            "more_than_two",
            "Counts customers with more than 2 orders (> 2) instead of 2 or more",
            "Đếm khách có nhiều hơn 2 đơn (> 2) thay vì từ 2 đơn trở lên",
            code(
                """
                def solve(orders):
                    per_customer = orders.groupby("customer_id")["order_id"].count()
                    repeat = int((per_customer > 2).sum())
                    return pd.DataFrame(
                        {
                            "customers": [len(per_customer)],
                            "repeat_customers": [repeat],
                            "repeat_rate": [round(repeat / len(per_customer), 4)],
                        }
                    )
                """
            ),
        ),
    ],
    approach_en=[
        "Count orders per customer with `groupby('customer_id')`.",
        "The sample space is the set of customers, so the denominator is the number of customers.",
        "Count customers with 2+ orders, divide and round.",
    ],
    approach_vi=[
        "Đếm số đơn của từng khách bằng `groupby('customer_id')`.",
        "Không gian mẫu là tập khách hàng, nên mẫu số là số khách hàng.",
        "Đếm số khách có từ 2 đơn, chia và làm tròn.",
    ],
    seed=41,
)


def make_942(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    n = [60, 160, 110, 130][SIZE[test] + (test == "hidden_1")]
    promo = (rng.random(n) < float(rng.uniform(0.2, 0.4))).astype(int)
    p = np.where(promo == 1, rng.uniform(0.18, 0.32), rng.uniform(0.06, 0.14))
    bought = (rng.random(n) < p).astype(int)
    return {"sessions": pd.DataFrame({"session_id": np.arange(1, n + 1), "saw_promo": promo, "purchased": bought})}


P942 = Problem(
    slug="python-942-purchase-given-promo",
    topic="stats-probability",
    title="P(Purchase | Saw the Promo) vs P(Saw the Promo | Purchase)",
    title_vi="P(mua | xem khuyến mãi) và P(xem khuyến mãi | mua)",
    difficulty="medium",
    tags=["conditional-probability", "contingency-table", "groupby"],
    tables=[
        Table(
            "sessions",
            [
                Col("session_id", "INTEGER", "Session ID", "Mã phiên"),
                Col("saw_promo", "INTEGER", "1 if the promo banner was shown, else 0", "1 nếu phiên có thấy banner khuyến mãi, ngược lại 0"),
                Col("purchased", "INTEGER", "1 if the session ended with a purchase, else 0", "1 nếu phiên kết thúc bằng một lần mua, ngược lại 0"),
            ],
        )
    ],
    make=make_942,
    context_en="The growth team at **ShopSphere** (fictional) keeps mixing up two numbers: the purchase rate of "
    "people who saw the promo, and the share of buyers who had seen it. Build the table that shows both.",
    context_vi="Team growth của **ShopSphere** (hư cấu) hay nhầm hai con số: tỷ lệ mua của người đã xem khuyến "
    "mãi, và tỷ trọng người mua đã từng xem khuyến mãi. Hãy dựng bảng thể hiện cả hai.",
    req_en=[
        "One row per group: `group` = `'promo'` when `saw_promo == 1`, else `'no_promo'`; order `no_promo` then `promo`.",
        "`p_purchase_given_group` = purchases in the group / sessions in the group.",
        "`share_of_purchases` = purchases in the group / all purchases (this is P(group | purchase)).",
        "Round both probabilities to **4 decimals**.",
    ],
    req_vi=[
        "Mỗi nhóm một dòng: `group` = `'promo'` khi `saw_promo == 1`, ngược lại `'no_promo'`; thứ tự `no_promo` rồi `promo`.",
        "`p_purchase_given_group` = số lần mua trong nhóm / số phiên của nhóm.",
        "`share_of_purchases` = số lần mua trong nhóm / tổng số lần mua (đây là P(nhóm | mua)).",
        "Làm tròn hai xác suất **4 chữ số thập phân**.",
    ],
    output=[
        OutCol("group", "`no_promo` or `promo`", "`no_promo` hoặc `promo`"),
        OutCol("sessions", "Sessions in the group", "Số phiên của nhóm"),
        OutCol("purchases", "Purchases in the group", "Số lần mua của nhóm"),
        OutCol("p_purchase_given_group", "P(purchase | group), 4 decimals", "P(mua | nhóm), 4 chữ số"),
        OutCol("share_of_purchases", "P(group | purchase), 4 decimals", "P(nhóm | mua), 4 chữ số"),
    ],
    sort_en="`no_promo` then `promo`",
    sort_vi="`no_promo` rồi `promo`",
    solution=code(
        """
        def solve(sessions):
            df = sessions.assign(group=np.where(sessions["saw_promo"] == 1, "promo", "no_promo"))
            g = df.groupby("group", as_index=False).agg(sessions=("session_id", "count"), purchases=("purchased", "sum"))
            g["p_purchase_given_group"] = (g["purchases"] / g["sessions"]).round(4)
            g["share_of_purchases"] = (g["purchases"] / g["purchases"].sum()).round(4)
            return g.sort_values("group")
        """
    ),
    wrongs=[
        Wrong(
            "swapped_conditional",
            "Puts P(group | purchase) in the purchase-rate column -> confuses P(A | B) with P(B | A)",
            "Đưa P(nhóm | mua) vào cột tỷ lệ mua -> nhầm P(A | B) với P(B | A)",
            code(
                """
                def solve(sessions):
                    df = sessions.assign(group=np.where(sessions["saw_promo"] == 1, "promo", "no_promo"))
                    g = df.groupby("group", as_index=False).agg(sessions=("session_id", "count"), purchases=("purchased", "sum"))
                    g["p_purchase_given_group"] = (g["purchases"] / g["purchases"].sum()).round(4)
                    g["share_of_purchases"] = (g["purchases"] / g["sessions"]).round(4)
                    return g.sort_values("group")
                """
            ),
        ),
        Wrong(
            "divides_by_all_sessions",
            "Divides each group's purchases by all sessions -> a joint probability, not a conditional one",
            "Chia số lần mua của mỗi nhóm cho tổng số phiên -> ra xác suất đồng thời chứ không phải có điều kiện",
            code(
                """
                def solve(sessions):
                    df = sessions.assign(group=np.where(sessions["saw_promo"] == 1, "promo", "no_promo"))
                    g = df.groupby("group", as_index=False).agg(sessions=("session_id", "count"), purchases=("purchased", "sum"))
                    g["p_purchase_given_group"] = (g["purchases"] / len(sessions)).round(4)
                    g["share_of_purchases"] = (g["purchases"] / g["purchases"].sum()).round(4)
                    return g.sort_values("group")
                """
            ),
        ),
    ],
    approach_en=[
        "Label each session `promo` / `no_promo` with `np.where`.",
        "Group by the label: count sessions, sum `purchased`.",
        "P(purchase | group) divides by the group's sessions; P(group | purchase) divides by all purchases.",
        "Round and sort (alphabetical order puts `no_promo` first).",
    ],
    approach_vi=[
        "Gắn nhãn mỗi phiên `promo` / `no_promo` bằng `np.where`.",
        "Nhóm theo nhãn: đếm số phiên, cộng cột `purchased`.",
        "P(mua | nhóm) chia cho số phiên của nhóm; P(nhóm | mua) chia cho tổng số lần mua.",
        "Làm tròn và sắp xếp (thứ tự chữ cái đưa `no_promo` lên trước).",
    ],
    seed=42,
)


# ---------------------------------------------------------------- T5 random variables
def make_951(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    campaigns = ["Free shipping", "10% off", "Buy 1 get 1", "Cashback 50k"][: 3 + (SIZE[test] > 0)]
    rows = []
    for c in campaigns:
        probs = np.round(rng.dirichlet([2, 3, 6]), 2)
        probs[-1] = round(1 - probs[:-1].sum(), 2)
        outcomes = [
            ("redeem_and_buy", round(float(rng.uniform(40, 140)), 2)),
            ("redeem_no_profit", -round(float(rng.uniform(10, 45)), 2)),
            ("ignore", 0.0),
        ]
        for (name, profit), p in zip(outcomes, probs, strict=True):
            rows.append({"campaign": c, "outcome": name, "probability": float(p), "profit": profit})
    return {"outcomes": pd.DataFrame(rows)}


P951 = Problem(
    slug="python-951-voucher-expected-profit",
    topic="stats-random-variables",
    title="Expected Profit of Each Voucher Campaign",
    title_vi="Lợi nhuận kỳ vọng của từng chiến dịch voucher",
    difficulty="hard",
    tags=["expected-value", "random-variable", "groupby"],
    tables=[
        Table(
            "outcomes",
            [
                Col("campaign", "TEXT", "Voucher campaign", "Chiến dịch voucher"),
                Col("outcome", "TEXT", "What a targeted customer does", "Hành vi của một khách được nhắm tới"),
                Col("probability", "NUMERIC", "Probability of the outcome (sums to 1 per campaign)", "Xác suất của hành vi (tổng bằng 1 trong mỗi chiến dịch)"),
                Col("profit", "NUMERIC", "Profit per customer for that outcome (thousand VND, can be negative)", "Lợi nhuận trên mỗi khách với hành vi đó (nghìn đồng, có thể âm)"),
            ],
        )
    ],
    make=make_951,
    context_en="The CRM team at **ShopSphere** (fictional) must pick one voucher campaign. For each campaign they "
    "estimated the probability of every customer outcome and its profit. Profit per customer is a random "
    "variable: compare campaigns by its **expected value**.",
    context_vi="Team CRM của **ShopSphere** (hư cấu) phải chọn một chiến dịch voucher. Với mỗi chiến dịch, họ đã "
    "ước lượng xác suất của từng hành vi khách hàng và lợi nhuận tương ứng. Lợi nhuận trên mỗi khách là một "
    "biến ngẫu nhiên: hãy so các chiến dịch bằng **giá trị kỳ vọng** của nó.",
    req_en=[
        "`expected_profit` = Σ probability × profit over the outcomes of the campaign, rounded to **2 decimals**.",
        "Keep negative outcomes: they are part of the expected value.",
        "Sort by `expected_profit` from high to low.",
    ],
    req_vi=[
        "`expected_profit` = Σ probability × profit trên các hành vi của chiến dịch, làm tròn **2 chữ số thập phân**.",
        "Giữ các hành vi lỗ: chúng là một phần của giá trị kỳ vọng.",
        "Sắp `expected_profit` từ cao xuống thấp.",
    ],
    output=[
        OutCol("campaign", "Campaign", "Chiến dịch"),
        OutCol("expected_profit", "Expected profit per customer, 2 decimals", "Lợi nhuận kỳ vọng mỗi khách, 2 chữ số"),
    ],
    sort_en="`expected_profit` descending",
    sort_vi="`expected_profit` giảm dần",
    solution=code(
        """
        def solve(outcomes):
            df = outcomes.assign(weighted=outcomes["probability"] * outcomes["profit"])
            out = df.groupby("campaign", as_index=False)["weighted"].sum().rename(columns={"weighted": "expected_profit"})
            out["expected_profit"] = out["expected_profit"].round(2)
            return out.sort_values("expected_profit", ascending=False)
        """
    ),
    wrongs=[
        Wrong(
            "mean_of_profits",
            "Averages the profits of the outcomes without weighting them by their probability",
            "Lấy trung bình lợi nhuận các hành vi mà không nhân với xác suất",
            code(
                """
                def solve(outcomes):
                    out = outcomes.groupby("campaign", as_index=False)["profit"].mean().rename(columns={"profit": "expected_profit"})
                    out["expected_profit"] = out["expected_profit"].round(2)
                    return out.sort_values("expected_profit", ascending=False)
                """
            ),
        ),
        Wrong(
            "drops_losses",
            "Leaves out outcomes with a negative profit -> the voucher cost disappears from the expected value",
            "Bỏ các hành vi có lợi nhuận âm -> chi phí voucher biến mất khỏi giá trị kỳ vọng",
            code(
                """
                def solve(outcomes):
                    df = outcomes[outcomes["profit"] >= 0]
                    df = df.assign(weighted=df["probability"] * df["profit"])
                    out = df.groupby("campaign", as_index=False)["weighted"].sum().rename(columns={"weighted": "expected_profit"})
                    out["expected_profit"] = out["expected_profit"].round(2)
                    return out.sort_values("expected_profit", ascending=False)
                """
            ),
        ),
    ],
    approach_en=[
        "E[X] = Σ p(x) × x: multiply each outcome's profit by its probability.",
        "Sum the products per campaign.",
        "Round and sort descending: the first row is the campaign to pick.",
    ],
    approach_vi=[
        "E[X] = Σ p(x) × x: nhân lợi nhuận của mỗi hành vi với xác suất của nó.",
        "Cộng các tích theo từng chiến dịch.",
        "Làm tròn và sắp giảm dần: dòng đầu là chiến dịch nên chọn.",
    ],
    seed=51,
)


# ---------------------------------------------------------------- T6 sampling & estimation
def make_orders(rng: np.random.Generator, n: int, shuffle: bool = False) -> pd.DataFrame:
    amounts = np.round(rng.gamma(3.0, 95, n), 2)
    df = pd.DataFrame({"order_id": np.arange(10001, 10001 + n), "amount": amounts})
    if shuffle:
        df = df.sample(frac=1, random_state=int(rng.integers(0, 10_000))).reset_index(drop=True)
    return df


def make_961(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    return {"orders": make_orders(rng, [30, 80, 55, 64][SIZE[test] + (test == "hidden_1")])}


P961 = Problem(
    slug="python-961-aov-confidence-interval",
    topic="stats-sampling-estimation",
    title="Standard Error and 95% CI of the AOV",
    title_vi="Sai số chuẩn và khoảng tin cậy 95% của AOV",
    difficulty="medium",
    tags=["confidence-interval", "standard-error", "mean"],
    tables=[Table("orders", [Col("order_id", "INTEGER", "Order ID", "Mã đơn"), Col("amount", "NUMERIC", "Order value (thousand VND)", "Giá trị đơn (nghìn đồng)")])],
    make=make_961,
    context_en="**BeanBox** (fictional) sampled some delivery orders from last month. Report the average order "
    "value (AOV) with its uncertainty: the standard error and a 95% confidence interval.",
    context_vi="**BeanBox** (hư cấu) lấy mẫu một số đơn giao hàng của tháng trước. Hãy báo cáo giá trị đơn trung "
    "bình (AOV) kèm độ bất định: sai số chuẩn và khoảng tin cậy 95%.",
    req_en=[
        "`sd` = sample standard deviation (n − 1); `se` = sd / √n.",
        "95% CI = mean ± 1.96 × se (use the unrounded values).",
        "Round `mean`, `sd`, `se`, `ci_low`, `ci_high` to **2 decimals**. Return one row.",
    ],
    req_vi=[
        "`sd` = độ lệch chuẩn mẫu (n − 1); `se` = sd / √n.",
        "Khoảng tin cậy 95% = mean ± 1.96 × se (dùng giá trị chưa làm tròn).",
        "Làm tròn `mean`, `sd`, `se`, `ci_low`, `ci_high` **2 chữ số thập phân**. Trả về một dòng.",
    ],
    output=[
        OutCol("n", "Number of orders", "Số đơn"),
        OutCol("mean", "Mean order value, 2 decimals", "Giá trị đơn trung bình, 2 chữ số"),
        OutCol("sd", "Sample standard deviation, 2 decimals", "Độ lệch chuẩn mẫu, 2 chữ số"),
        OutCol("se", "Standard error of the mean, 2 decimals", "Sai số chuẩn của mean, 2 chữ số"),
        OutCol("ci_low", "Lower bound of the 95% CI, 2 decimals", "Cận dưới khoảng tin cậy 95%, 2 chữ số"),
        OutCol("ci_high", "Upper bound of the 95% CI, 2 decimals", "Cận trên khoảng tin cậy 95%, 2 chữ số"),
    ],
    sort_en="one row",
    sort_vi="một dòng",
    solution=code(
        """
        def solve(orders):
            a = orders["amount"]
            n, mean, sd = len(a), a.mean(), a.std()
            se = sd / np.sqrt(n)
            out = pd.DataFrame(
                {"n": [n], "mean": [mean], "sd": [sd], "se": [se], "ci_low": [mean - 1.96 * se], "ci_high": [mean + 1.96 * se]}
            )
            return out.round(2)
        """
    ),
    wrongs=[
        Wrong(
            "se_without_sqrt",
            "Divides the sd by n instead of √n -> the interval is far too narrow",
            "Chia sd cho n thay vì √n -> khoảng tin cậy hẹp quá mức",
            code(
                """
                def solve(orders):
                    a = orders["amount"]
                    n, mean, sd = len(a), a.mean(), a.std()
                    se = sd / n
                    out = pd.DataFrame(
                        {"n": [n], "mean": [mean], "sd": [sd], "se": [se], "ci_low": [mean - 1.96 * se], "ci_high": [mean + 1.96 * se]}
                    )
                    return out.round(2)
                """
            ),
        ),
        Wrong(
            "population_sd",
            "Uses the population sd (ddof=0) for a sample",
            "Dùng sd tổng thể (ddof=0) cho một mẫu",
            code(
                """
                def solve(orders):
                    a = orders["amount"]
                    n, mean, sd = len(a), a.mean(), a.std(ddof=0)
                    se = sd / np.sqrt(n)
                    out = pd.DataFrame(
                        {"n": [n], "mean": [mean], "sd": [sd], "se": [se], "ci_low": [mean - 1.96 * se], "ci_high": [mean + 1.96 * se]}
                    )
                    return out.round(2)
                """
            ),
        ),
    ],
    approach_en=[
        "Compute n, the mean and the sample sd of `amount`.",
        "se = sd / √n measures how much the sample mean would move between samples.",
        "The 95% interval is mean ± 1.96 × se; round only at the end.",
    ],
    approach_vi=[
        "Tính n, mean và sd mẫu của `amount`.",
        "se = sd / √n đo mức dao động của mean giữa các lần lấy mẫu.",
        "Khoảng 95% là mean ± 1.96 × se; chỉ làm tròn ở bước cuối.",
    ],
    seed=61,
)


def make_962(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    channels = ["Organic", "Paid search", "Social", "Email"][: 3 + (SIZE[test] > 0)]
    n_days = [7, 14, 10, 12][SIZE[test] + (test == "hidden_1")]
    rows = []
    for ch in channels:
        rate = float(rng.uniform(0.015, 0.06))
        for d in days(n_days):
            s = int(rng.integers(80, 2500))
            rows.append({"day": d, "channel": ch, "sessions": s, "conversions": int(rng.binomial(s, rate))})
    return {"daily_traffic": pd.DataFrame(rows)}


P962 = Problem(
    slug="python-962-conversion-rate-ci",
    topic="stats-sampling-estimation",
    title="95% Confidence Interval of the Conversion Rate",
    title_vi="Khoảng tin cậy 95% của tỷ lệ chuyển đổi",
    difficulty="medium",
    tags=["confidence-interval", "proportion", "groupby"],
    tables=[
        Table(
            "daily_traffic",
            [
                Col("day", "DATE", "Day", "Ngày"),
                Col("channel", "TEXT", "Traffic channel", "Kênh truy cập"),
                Col("sessions", "INTEGER", "Sessions that day", "Số phiên trong ngày"),
                Col("conversions", "INTEGER", "Sessions that converted", "Số phiên có chuyển đổi"),
            ],
        )
    ],
    make=make_962,
    context_en="The marketing team at **LearnLoop** (fictional) wants each channel's conversion rate with a 95% "
    "confidence interval, so they stop over-reading small differences.",
    context_vi="Team marketing của **LearnLoop** (hư cấu) muốn có tỷ lệ chuyển đổi của từng kênh kèm khoảng tin cậy "
    "95%, để không suy diễn quá mức từ những chênh lệch nhỏ.",
    req_en=[
        "Per `channel`: total `sessions` and conversion_rate = total conversions / total sessions.",
        "se = √(p × (1 − p) / n) with n = total sessions of the channel; CI = p ± 1.96 × se.",
        "Round `conversion_rate`, `ci_low`, `ci_high` to **4 decimals**; sort by `conversion_rate` from high to low.",
    ],
    req_vi=[
        "Theo `channel`: tổng `sessions` và conversion_rate = tổng conversions / tổng sessions.",
        "se = √(p × (1 − p) / n) với n = tổng số phiên của kênh; khoảng tin cậy = p ± 1.96 × se.",
        "Làm tròn `conversion_rate`, `ci_low`, `ci_high` **4 chữ số thập phân**; sắp `conversion_rate` từ cao xuống thấp.",
    ],
    output=[
        OutCol("channel", "Channel", "Kênh"),
        OutCol("sessions", "Total sessions", "Tổng số phiên"),
        OutCol("conversion_rate", "Pooled conversion rate, 4 decimals", "Tỷ lệ chuyển đổi gộp, 4 chữ số"),
        OutCol("ci_low", "Lower bound of the 95% CI, 4 decimals", "Cận dưới khoảng tin cậy 95%, 4 chữ số"),
        OutCol("ci_high", "Upper bound of the 95% CI, 4 decimals", "Cận trên khoảng tin cậy 95%, 4 chữ số"),
    ],
    sort_en="`conversion_rate` descending",
    sort_vi="`conversion_rate` giảm dần",
    solution=code(
        """
        def solve(daily_traffic):
            g = daily_traffic.groupby("channel", as_index=False)[["sessions", "conversions"]].sum()
            p = g["conversions"] / g["sessions"]
            se = np.sqrt(p * (1 - p) / g["sessions"])
            out = pd.DataFrame(
                {
                    "channel": g["channel"],
                    "sessions": g["sessions"],
                    "conversion_rate": p.round(4),
                    "ci_low": (p - 1.96 * se).round(4),
                    "ci_high": (p + 1.96 * se).round(4),
                }
            )
            return out.sort_values("conversion_rate", ascending=False)
        """
    ),
    wrongs=[
        Wrong(
            "mean_of_daily_rates",
            "Averages the daily conversion rates -> a quiet day weighs as much as a busy one",
            "Lấy trung bình tỷ lệ chuyển đổi các ngày -> ngày vắng nặng ký ngang ngày đông",
            code(
                """
                def solve(daily_traffic):
                    df = daily_traffic.assign(rate=daily_traffic["conversions"] / daily_traffic["sessions"])
                    g = df.groupby("channel", as_index=False).agg(sessions=("sessions", "sum"), p=("rate", "mean"))
                    se = np.sqrt(g["p"] * (1 - g["p"]) / g["sessions"])
                    out = pd.DataFrame(
                        {
                            "channel": g["channel"],
                            "sessions": g["sessions"],
                            "conversion_rate": g["p"].round(4),
                            "ci_low": (g["p"] - 1.96 * se).round(4),
                            "ci_high": (g["p"] + 1.96 * se).round(4),
                        }
                    )
                    return out.sort_values("conversion_rate", ascending=False)
                """
            ),
        ),
        Wrong(
            "n_is_days",
            "Uses the number of days as n in the standard error instead of the number of sessions",
            "Dùng số ngày làm n trong sai số chuẩn thay vì số phiên",
            code(
                """
                def solve(daily_traffic):
                    g = daily_traffic.groupby("channel", as_index=False).agg(
                        sessions=("sessions", "sum"), conversions=("conversions", "sum"), days=("day", "count")
                    )
                    p = g["conversions"] / g["sessions"]
                    se = np.sqrt(p * (1 - p) / g["days"])
                    out = pd.DataFrame(
                        {
                            "channel": g["channel"],
                            "sessions": g["sessions"],
                            "conversion_rate": p.round(4),
                            "ci_low": (p - 1.96 * se).round(4),
                            "ci_high": (p + 1.96 * se).round(4),
                        }
                    )
                    return out.sort_values("conversion_rate", ascending=False)
                """
            ),
        ),
    ],
    approach_en=[
        "Sum sessions and conversions per channel first, then divide: that is the pooled rate.",
        "The standard error of a proportion is √(p(1 − p) / n), where n counts sessions.",
        "Build the interval, round and sort.",
    ],
    approach_vi=[
        "Cộng sessions và conversions theo kênh trước rồi mới chia: đó là tỷ lệ gộp.",
        "Sai số chuẩn của một tỷ lệ là √(p(1 − p) / n), trong đó n là số phiên.",
        "Dựng khoảng tin cậy, làm tròn và sắp xếp.",
    ],
    seed=62,
)


def make_963(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    return {"orders": make_orders(rng, [140, 260, 180, 220][SIZE[test] + (test == "hidden_1")], shuffle=True)}


P963 = Problem(
    slug="python-963-ci-width-vs-sample-size",
    topic="stats-sampling-estimation",
    title="Bigger Sample, Narrower Interval",
    title_vi="Mẫu càng lớn, khoảng tin cậy càng hẹp",
    difficulty="medium",
    tags=["confidence-interval", "sample-size", "standard-error"],
    tables=[Table("orders", [Col("order_id", "INTEGER", "Order ID (rows are not sorted)", "Mã đơn (các dòng chưa được sắp)"), Col("amount", "NUMERIC", "Order value (thousand VND)", "Giá trị đơn (nghìn đồng)")])],
    make=make_963,
    context_en="To show the team why a pilot with 25 orders is not enough, compare the 95% confidence interval of "
    "the AOV for three sample sizes taken from the same order log at **BeanBox** (fictional).",
    context_vi="Để cho team thấy vì sao thử nghiệm với 25 đơn là chưa đủ, hãy so khoảng tin cậy 95% của AOV ở ba cỡ "
    "mẫu lấy từ cùng một nhật ký đơn hàng của **BeanBox** (hư cấu).",
    req_en=[
        "Samples: the first **25**, the first **100**, and **all** orders, taking orders by `order_id` ascending "
        "(the rows are shuffled, sort them first).",
        "For each sample: `mean` and `ci_width` = 2 × 1.96 × sd / √n, with the sample sd (n − 1) of that sample.",
        "Round `mean` and `ci_width` to **2 decimals**; one row per sample, `sample_size` ascending.",
    ],
    req_vi=[
        "Các mẫu: **25** đơn đầu, **100** đơn đầu, và **toàn bộ** đơn, lấy theo `order_id` tăng dần (các dòng đang "
        "bị xáo trộn, hãy sắp trước).",
        "Với mỗi mẫu: `mean` và `ci_width` = 2 × 1.96 × sd / √n, với sd mẫu (n − 1) của chính mẫu đó.",
        "Làm tròn `mean` và `ci_width` **2 chữ số thập phân**; mỗi mẫu một dòng, `sample_size` tăng dần.",
    ],
    output=[
        OutCol("sample_size", "Number of orders in the sample", "Số đơn trong mẫu"),
        OutCol("mean", "Mean order value, 2 decimals", "Giá trị đơn trung bình, 2 chữ số"),
        OutCol("ci_width", "Full width of the 95% CI, 2 decimals", "Độ rộng toàn phần của khoảng tin cậy 95%, 2 chữ số"),
    ],
    sort_en="`sample_size` ascending",
    sort_vi="`sample_size` tăng dần",
    solution=code(
        """
        def solve(orders):
            a = orders.sort_values("order_id")["amount"]
            rows = []
            for n in [25, 100, len(a)]:
                s = a.head(n)
                rows.append({"sample_size": n, "mean": s.mean(), "ci_width": 2 * 1.96 * s.std() / np.sqrt(n)})
            return pd.DataFrame(rows).round(2)
        """
    ),
    wrongs=[
        Wrong(
            "unsorted_first_rows",
            "Takes the first rows as they come instead of the first orders by `order_id`",
            "Lấy các dòng đầu theo thứ tự trong bảng thay vì các đơn đầu theo `order_id`",
            code(
                """
                def solve(orders):
                    a = orders["amount"]
                    rows = []
                    for n in [25, 100, len(a)]:
                        s = a.head(n)
                        rows.append({"sample_size": n, "mean": s.mean(), "ci_width": 2 * 1.96 * s.std() / np.sqrt(n)})
                    return pd.DataFrame(rows).round(2)
                """
            ),
        ),
        Wrong(
            "half_width",
            "Reports the margin of error (1.96 × se) as the width -> forgets that the interval spans both sides of the mean",
            "Báo cáo biên sai số (1.96 × se) làm độ rộng -> quên rằng khoảng tin cậy trải ra cả hai phía của mean",
            code(
                """
                def solve(orders):
                    a = orders.sort_values("order_id")["amount"]
                    rows = []
                    for n in [25, 100, len(a)]:
                        s = a.head(n)
                        rows.append({"sample_size": n, "mean": s.mean(), "ci_width": 1.96 * s.std() / np.sqrt(n)})
                    return pd.DataFrame(rows).round(2)
                """
            ),
        ),
    ],
    approach_en=[
        "Sort by `order_id` and keep the `amount` Series.",
        "Loop over the three sizes; `head(n)` takes the first n orders.",
        "Width = 2 × 1.96 × sd / √n: it shrinks roughly with √n, so 4× the data halves the width.",
    ],
    approach_vi=[
        "Sắp theo `order_id` và giữ Series `amount`.",
        "Lặp qua ba cỡ mẫu; `head(n)` lấy n đơn đầu.",
        "Độ rộng = 2 × 1.96 × sd / √n: giảm theo √n, nên dữ liệu gấp 4 lần thì độ rộng giảm một nửa.",
    ],
    seed=63,
)


# ---------------------------------------------------------------- T7 hypothesis testing
def make_971(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    na = [24, 60, 40, 48][SIZE[test] + (test == "hidden_1")]
    nb = na + int(rng.integers(5, 25))
    gap = float(rng.choice([0.0, 18.0, 35.0]))
    a = np.round(rng.normal(250 + gap, 45, na), 2)
    b = np.round(rng.normal(250, 75, nb), 2)
    df = pd.DataFrame(
        {"order_id": np.arange(1, na + nb + 1), "store": ["A"] * na + ["B"] * nb, "amount": np.concatenate([a, b])}
    )
    return {"orders": df.sample(frac=1, random_state=int(rng.integers(0, 10_000))).reset_index(drop=True)}


P971 = Problem(
    slug="python-971-welch-t-test-two-stores",
    topic="stats-hypothesis-testing",
    title="Do Two Stores Really Have Different AOVs? (Welch t-test)",
    title_vi="Hai cửa hàng có AOV khác nhau thật không? (Welch t-test)",
    difficulty="medium",
    tags=["t-test", "welch", "hypothesis-testing"],
    tables=[
        Table(
            "orders",
            [
                Col("order_id", "INTEGER", "Order ID", "Mã đơn"),
                Col("store", "TEXT", "`'A'` or `'B'`", "`'A'` hoặc `'B'`"),
                Col("amount", "NUMERIC", "Order value (thousand VND)", "Giá trị đơn (nghìn đồng)"),
            ],
        )
    ],
    make=make_971,
    context_en="Store A of **BeanBox** (fictional) seems to have a higher AOV than store B. Before anyone copies "
    "store A's menu, test H0: mean_A = mean_B with Welch's t-test (variances are not assumed equal).",
    context_vi="Cửa hàng A của **BeanBox** (hư cấu) có vẻ có AOV cao hơn cửa hàng B. Trước khi ai đó sao chép thực "
    "đơn của A, hãy kiểm định H0: mean_A = mean_B bằng Welch t-test (không giả định phương sai bằng nhau).",
    req_en=[
        "With sample variances s² (n − 1): t = (mean_A − mean_B) / √(s²_A / n_A + s²_B / n_B).",
        "Welch degrees of freedom: df = (s²_A/n_A + s²_B/n_B)² / ((s²_A/n_A)² / (n_A − 1) + (s²_B/n_B)² / (n_B − 1)).",
        "`significant` = `'yes'` when |t| > 1.96 (large-sample 5% level), else `'no'`.",
        "Round means to **2**, `t_stat` to **3** and `df` to **1** decimal. Return one row.",
    ],
    req_vi=[
        "Với phương sai mẫu s² (n − 1): t = (mean_A − mean_B) / √(s²_A / n_A + s²_B / n_B).",
        "Bậc tự do Welch: df = (s²_A/n_A + s²_B/n_B)² / ((s²_A/n_A)² / (n_A − 1) + (s²_B/n_B)² / (n_B − 1)).",
        "`significant` = `'yes'` khi |t| > 1.96 (mức 5% với mẫu lớn), ngược lại `'no'`.",
        "Làm tròn mean **2**, `t_stat` **3** và `df` **1** chữ số thập phân. Trả về một dòng.",
    ],
    output=[
        OutCol("n_a", "Orders of store A", "Số đơn của A"),
        OutCol("n_b", "Orders of store B", "Số đơn của B"),
        OutCol("mean_a", "Mean of A, 2 decimals", "Mean của A, 2 chữ số"),
        OutCol("mean_b", "Mean of B, 2 decimals", "Mean của B, 2 chữ số"),
        OutCol("t_stat", "Welch t statistic, 3 decimals", "Thống kê t Welch, 3 chữ số"),
        OutCol("df", "Welch degrees of freedom, 1 decimal", "Bậc tự do Welch, 1 chữ số"),
        OutCol("significant", "`'yes'` or `'no'`", "`'yes'` hoặc `'no'`"),
    ],
    sort_en="one row",
    sort_vi="một dòng",
    solution=code(
        """
        def solve(orders):
            a = orders.loc[orders["store"] == "A", "amount"]
            b = orders.loc[orders["store"] == "B", "amount"]
            va, vb = a.var() / len(a), b.var() / len(b)
            t = (a.mean() - b.mean()) / np.sqrt(va + vb)
            df = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))
            return pd.DataFrame(
                {
                    "n_a": [len(a)],
                    "n_b": [len(b)],
                    "mean_a": [round(a.mean(), 2)],
                    "mean_b": [round(b.mean(), 2)],
                    "t_stat": [round(t, 3)],
                    "df": [round(df, 1)],
                    "significant": ["yes" if abs(t) > 1.96 else "no"],
                }
            )
        """
    ),
    wrongs=[
        Wrong(
            "student_df",
            "Uses n_A + n_B − 2 degrees of freedom (Student's test) instead of the Welch formula",
            "Dùng bậc tự do n_A + n_B − 2 (kiểm định Student) thay vì công thức Welch",
            code(
                """
                def solve(orders):
                    a = orders.loc[orders["store"] == "A", "amount"]
                    b = orders.loc[orders["store"] == "B", "amount"]
                    va, vb = a.var() / len(a), b.var() / len(b)
                    t = (a.mean() - b.mean()) / np.sqrt(va + vb)
                    return pd.DataFrame(
                        {
                            "n_a": [len(a)],
                            "n_b": [len(b)],
                            "mean_a": [round(a.mean(), 2)],
                            "mean_b": [round(b.mean(), 2)],
                            "t_stat": [round(t, 3)],
                            "df": [float(len(a) + len(b) - 2)],
                            "significant": ["yes" if abs(t) > 1.96 else "no"],
                        }
                    )
                """
            ),
        ),
        Wrong(
            "population_variance",
            "Uses population variances (ddof=0) in the t statistic",
            "Dùng phương sai tổng thể (ddof=0) trong thống kê t",
            code(
                """
                def solve(orders):
                    a = orders.loc[orders["store"] == "A", "amount"]
                    b = orders.loc[orders["store"] == "B", "amount"]
                    va, vb = a.var(ddof=0) / len(a), b.var(ddof=0) / len(b)
                    t = (a.mean() - b.mean()) / np.sqrt(va + vb)
                    df = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))
                    return pd.DataFrame(
                        {
                            "n_a": [len(a)],
                            "n_b": [len(b)],
                            "mean_a": [round(a.mean(), 2)],
                            "mean_b": [round(b.mean(), 2)],
                            "t_stat": [round(t, 3)],
                            "df": [round(df, 1)],
                            "significant": ["yes" if abs(t) > 1.96 else "no"],
                        }
                    )
                """
            ),
        ),
    ],
    approach_en=[
        "Split `amount` by store.",
        "`Series.var()` is the sample variance; divide by n to get each squared standard error.",
        "t is the difference in means over the combined standard error; df follows the Welch formula.",
        "Compare |t| with 1.96 and round at the end.",
    ],
    approach_vi=[
        "Tách `amount` theo cửa hàng.",
        "`Series.var()` là phương sai mẫu; chia cho n để ra bình phương sai số chuẩn của từng nhóm.",
        "t là chênh lệch mean chia cho sai số chuẩn gộp; df theo công thức Welch.",
        "So |t| với 1.96 và làm tròn ở bước cuối.",
    ],
    seed=71,
)


# ---------------------------------------------------------------- T8 correlation & regression
def make_981(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    channels = ["Facebook", "Google", "TikTok", "Zalo"][: 3 + (SIZE[test] > 0)]
    n_weeks = [10, 16, 12, 14][SIZE[test] + (test == "hidden_1")]
    weeks = pd.date_range("2026-01-05", periods=n_weeks, freq="7D")
    rows = []
    for ch in channels:
        slope = float(rng.uniform(-1.0, 4.0))
        noise = float(rng.uniform(50, 400))
        for w in weeks:
            spend = round(float(rng.uniform(100, 600)), 2)
            rows.append({"week": w, "channel": ch, "ad_spend": spend, "revenue": round(800 + slope * spend + float(rng.normal(0, noise)), 2)})
    return {"weekly_marketing": pd.DataFrame(rows)}


P981 = Problem(
    slug="python-981-ad-spend-revenue-correlation",
    topic="stats-correlation-regression",
    title="Pearson Correlation of Ad Spend and Revenue by Channel",
    title_vi="Tương quan Pearson giữa chi phí quảng cáo và doanh thu theo kênh",
    difficulty="easy",
    tags=["correlation", "pearson", "groupby"],
    tables=[
        Table(
            "weekly_marketing",
            [
                Col("week", "DATE", "Week start", "Ngày đầu tuần"),
                Col("channel", "TEXT", "Ad channel", "Kênh quảng cáo"),
                Col("ad_spend", "NUMERIC", "Ad spend that week (million VND)", "Chi phí quảng cáo trong tuần (triệu đồng)"),
                Col("revenue", "NUMERIC", "Revenue attributed that week (million VND)", "Doanh thu ghi nhận trong tuần (triệu đồng)"),
            ],
        )
    ],
    make=make_981,
    context_en="**TrailNest** (fictional) wants to know on which channels revenue moves with ad spend. Compute the "
    "Pearson correlation for each channel and how much of the revenue variation it explains (r²).",
    context_vi="**TrailNest** (hư cấu) muốn biết ở kênh nào doanh thu biến động cùng chi phí quảng cáo. Hãy tính tương "
    "quan Pearson của từng kênh và tỷ lệ biến động doanh thu nó giải thích được (r²).",
    req_en=[
        "One row per `channel` with the number of `weeks`.",
        "`pearson_r` = Pearson correlation between `ad_spend` and `revenue` within the channel; `r_squared` = r².",
        "Round both to **4 decimals** (r² from the unrounded r); sort by `pearson_r` from high to low.",
    ],
    req_vi=[
        "Mỗi `channel` một dòng, kèm số tuần `weeks`.",
        "`pearson_r` = tương quan Pearson giữa `ad_spend` và `revenue` trong kênh; `r_squared` = r².",
        "Làm tròn cả hai **4 chữ số thập phân** (r² tính từ r chưa làm tròn); sắp `pearson_r` từ cao xuống thấp.",
    ],
    output=[
        OutCol("channel", "Channel", "Kênh"),
        OutCol("weeks", "Number of weeks", "Số tuần"),
        OutCol("pearson_r", "Pearson r, 4 decimals", "Hệ số Pearson r, 4 chữ số"),
        OutCol("r_squared", "r², 4 decimals", "r², 4 chữ số"),
    ],
    sort_en="`pearson_r` descending",
    sort_vi="`pearson_r` giảm dần",
    solution=code(
        """
        def solve(weekly_marketing):
            rows = []
            for channel, g in weekly_marketing.groupby("channel"):
                r = g["ad_spend"].corr(g["revenue"])
                rows.append({"channel": channel, "weeks": len(g), "pearson_r": round(r, 4), "r_squared": round(r**2, 4)})
            return pd.DataFrame(rows).sort_values("pearson_r", ascending=False)
        """
    ),
    wrongs=[
        Wrong(
            "spearman_instead",
            "Uses the Spearman rank correlation instead of Pearson",
            "Dùng tương quan hạng Spearman thay vì Pearson",
            code(
                """
                def solve(weekly_marketing):
                    rows = []
                    for channel, g in weekly_marketing.groupby("channel"):
                        r = g["ad_spend"].rank().corr(g["revenue"].rank())
                        rows.append({"channel": channel, "weeks": len(g), "pearson_r": round(r, 4), "r_squared": round(r**2, 4)})
                    return pd.DataFrame(rows).sort_values("pearson_r", ascending=False)
                """
            ),
        ),
        Wrong(
            "pooled_all_channels",
            "Computes one correlation on all channels together and repeats it for every channel",
            "Tính một hệ số tương quan trên mọi kênh gộp lại rồi lặp lại cho từng kênh",
            code(
                """
                def solve(weekly_marketing):
                    r = weekly_marketing["ad_spend"].corr(weekly_marketing["revenue"])
                    out = weekly_marketing.groupby("channel", as_index=False).size().rename(columns={"size": "weeks"})
                    out["pearson_r"] = round(r, 4)
                    out["r_squared"] = round(r**2, 4)
                    return out.sort_values("pearson_r", ascending=False)
                """
            ),
        ),
    ],
    approach_en=[
        "Loop over `groupby('channel')` (or use `apply`).",
        "`Series.corr` computes Pearson's r by default.",
        "Square the unrounded r for r², round both, then sort.",
    ],
    approach_vi=[
        "Lặp qua `groupby('channel')` (hoặc dùng `apply`).",
        "`Series.corr` mặc định tính hệ số Pearson r.",
        "Bình phương r chưa làm tròn để ra r², làm tròn cả hai rồi sắp xếp.",
    ],
    seed=81,
)


def make_982(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    n = [14, 24, 18, 20][SIZE[test] + (test == "hidden_1")]
    staff = rng.integers(3, 10, n)
    revenue = np.round(120 + 35 * staff + rng.normal(0, 40, n), 2)
    big = int(rng.integers(0, n))
    revenue[big] = round(float(revenue.max() * rng.uniform(4, 6)), 2)
    staff[big] = int(rng.integers(3, 6))  # a small team with a huge outlier revenue
    return {"stores": pd.DataFrame({"store_id": np.arange(1, n + 1), "staff": staff, "revenue": revenue})}


P982 = Problem(
    slug="python-982-pearson-vs-spearman-outlier",
    topic="stats-correlation-regression",
    title="Pearson or Spearman When There Is an Outlier",
    title_vi="Pearson hay Spearman khi dữ liệu có outlier",
    difficulty="medium",
    tags=["correlation", "spearman", "outliers", "rank"],
    tables=[
        Table(
            "stores",
            [
                Col("store_id", "INTEGER", "Store ID", "Mã cửa hàng"),
                Col("staff", "INTEGER", "Number of staff (many stores share the same value)", "Số nhân viên (nhiều cửa hàng trùng giá trị)"),
                Col("revenue", "NUMERIC", "Monthly revenue (million VND)", "Doanh thu tháng (triệu đồng)"),
            ],
        )
    ],
    make=make_982,
    context_en="One **FreshMart** (fictional) store inside an airport earns several times more than the others with a "
    "small team. Compare Pearson's r with Spearman's rank correlation between `staff` and `revenue`.",
    context_vi="Một cửa hàng **FreshMart** (hư cấu) trong sân bay có doanh thu gấp nhiều lần các cửa hàng khác dù ít "
    "nhân viên. Hãy so hệ số Pearson r với tương quan hạng Spearman giữa `staff` và `revenue`.",
    req_en=[
        "Two rows: `method` = `'pearson'` then `'spearman'`, with the correlation `r` between `staff` and `revenue`.",
        "Spearman = Pearson correlation of the ranks, where tied values get their **average** rank "
        "(`x.rank().corr(y.rank())` does exactly this: `rank()` gives average ranks by default).",
        "Round `r` to **4 decimals**.",
    ],
    req_vi=[
        "Hai dòng: `method` = `'pearson'` rồi `'spearman'`, kèm hệ số tương quan `r` giữa `staff` và `revenue`.",
        "Spearman = tương quan Pearson trên hạng, trong đó các giá trị bằng nhau nhận hạng **trung bình** "
        "(`x.rank().corr(y.rank())` làm đúng như vậy: `rank()` mặc định cho hạng trung bình).",
        "Làm tròn `r` **4 chữ số thập phân**.",
    ],
    output=[
        OutCol("method", "`pearson` or `spearman`", "`pearson` hoặc `spearman`"),
        OutCol("r", "Correlation, 4 decimals", "Hệ số tương quan, 4 chữ số"),
    ],
    sort_en="`pearson` then `spearman`",
    sort_vi="`pearson` rồi `spearman`",
    solution=code(
        """
        def solve(stores):
            return pd.DataFrame(
                {
                    "method": ["pearson", "spearman"],
                    "r": [
                        round(stores["staff"].corr(stores["revenue"]), 4),
                        round(stores["staff"].rank().corr(stores["revenue"].rank()), 4),
                    ],
                }
            )
        """
    ),
    wrongs=[
        Wrong(
            "ranks_first_seen",
            "Ranks with `method='first'` before Pearson -> tied staff counts get different ranks",
            "Xếp hạng bằng `method='first'` trước khi tính Pearson -> các cửa hàng cùng số nhân viên nhận hạng khác nhau",
            code(
                """
                def solve(stores):
                    rx = stores["staff"].rank(method="first")
                    ry = stores["revenue"].rank(method="first")
                    return pd.DataFrame(
                        {"method": ["pearson", "spearman"], "r": [round(stores["staff"].corr(stores["revenue"]), 4), round(rx.corr(ry), 4)]}
                    )
                """
            ),
        ),
        Wrong(
            "ranks_dense",
            "Ranks with `method='dense'` -> ties are not given their average rank",
            "Xếp hạng bằng `method='dense'` -> giá trị bằng nhau không nhận hạng trung bình",
            code(
                """
                def solve(stores):
                    rx = stores["staff"].rank(method="dense")
                    ry = stores["revenue"].rank(method="dense")
                    return pd.DataFrame(
                        {"method": ["pearson", "spearman"], "r": [round(stores["staff"].corr(stores["revenue"]), 4), round(rx.corr(ry), 4)]}
                    )
                """
            ),
        ),
    ],
    approach_en=[
        "Pearson: `stores['staff'].corr(stores['revenue'])`. The outlier pulls it far from the typical pattern.",
        "Spearman: rank both columns with `rank()` (average ranks for ties), then take the Pearson correlation of the ranks. Ranks cap the outlier's influence.",
        "Put both in a two-row DataFrame and round.",
    ],
    approach_vi=[
        "Pearson: `stores['staff'].corr(stores['revenue'])`. Outlier kéo hệ số lệch xa quy luật chung.",
        "Spearman: xếp hạng hai cột bằng `rank()` (hạng trung bình cho giá trị bằng nhau), rồi tính tương quan Pearson trên hạng. Dùng hạng giúp hạn chế ảnh hưởng của outlier.",
        "Đưa cả hai vào DataFrame hai dòng và làm tròn.",
    ],
    seed=82,
)


def make_983(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    n = [10, 18, 12, 15][SIZE[test] + (test == "hidden_1")]
    months = pd.date_range("2025-01-01", periods=n, freq="MS")
    budget = np.round(rng.uniform(50, 300, n), 2)
    slope = float(rng.uniform(2.0, 5.0))
    revenue = np.round(400 + slope * budget + rng.normal(0, 90, n), 2)
    plan = pd.DataFrame({"next_budget": [round(float(budget.max() * rng.uniform(1.05, 1.2)), 2)]})
    return {"monthly": pd.DataFrame({"month": months, "budget": budget, "revenue": revenue}), "plan": plan}


P983 = Problem(
    slug="python-983-simple-linear-regression-forecast",
    topic="stats-correlation-regression",
    title="Simple Linear Regression: Revenue vs Marketing Budget",
    title_vi="Hồi quy tuyến tính đơn: doanh thu theo ngân sách marketing",
    difficulty="medium",
    tags=["linear-regression", "slope", "forecast", "r-squared"],
    tables=[
        Table(
            "monthly",
            [
                Col("month", "DATE", "Month", "Tháng"),
                Col("budget", "NUMERIC", "Marketing budget (million VND)", "Ngân sách marketing (triệu đồng)"),
                Col("revenue", "NUMERIC", "Revenue (million VND)", "Doanh thu (triệu đồng)"),
            ],
        ),
        Table("plan", [Col("next_budget", "NUMERIC", "Budget planned for next month (one row)", "Ngân sách dự kiến tháng tới (một dòng)")]),
    ],
    make=make_983,
    context_en="**LearnLoop** (fictional) wants a first, simple model: revenue = intercept + slope × budget, fitted by "
    "least squares on past months, then a forecast for next month's planned budget.",
    context_vi="**LearnLoop** (hư cấu) muốn một mô hình đầu tiên, đơn giản: doanh thu = hệ số chặn + độ dốc × ngân sách, "
    "ước lượng bằng bình phương tối thiểu trên các tháng đã qua, rồi dự báo cho ngân sách dự kiến tháng tới.",
    req_en=[
        "x = `budget`, y = `revenue`. slope = cov(x, y) / var(x); intercept = mean(y) − slope × mean(x).",
        "`r_squared` = (Pearson r between x and y)².",
        "`forecast` = intercept + slope × `plan.next_budget` (unrounded slope and intercept).",
        "Round `slope` and `r_squared` to **4**, `intercept` and `forecast` to **2** decimals. Return one row.",
    ],
    req_vi=[
        "x = `budget`, y = `revenue`. slope = cov(x, y) / var(x); intercept = mean(y) − slope × mean(x).",
        "`r_squared` = (hệ số Pearson r giữa x và y)².",
        "`forecast` = intercept + slope × `plan.next_budget` (slope và intercept chưa làm tròn).",
        "Làm tròn `slope` và `r_squared` **4**, `intercept` và `forecast` **2** chữ số thập phân. Trả về một dòng.",
    ],
    output=[
        OutCol("slope", "Extra revenue per extra million of budget, 4 decimals", "Doanh thu tăng thêm cho mỗi triệu ngân sách, 4 chữ số"),
        OutCol("intercept", "Revenue at budget 0, 2 decimals", "Doanh thu khi ngân sách bằng 0, 2 chữ số"),
        OutCol("r_squared", "Share of revenue variance explained, 4 decimals", "Tỷ lệ biến động doanh thu được giải thích, 4 chữ số"),
        OutCol("forecast", "Forecast revenue for next month, 2 decimals", "Doanh thu dự báo tháng tới, 2 chữ số"),
    ],
    sort_en="one row",
    sort_vi="một dòng",
    solution=code(
        """
        def solve(monthly, plan):
            x, y = monthly["budget"], monthly["revenue"]
            slope = x.cov(y) / x.var()
            intercept = y.mean() - slope * x.mean()
            r2 = x.corr(y) ** 2
            forecast = intercept + slope * plan["next_budget"].iloc[0]
            return pd.DataFrame(
                {
                    "slope": [round(slope, 4)],
                    "intercept": [round(intercept, 2)],
                    "r_squared": [round(r2, 4)],
                    "forecast": [round(forecast, 2)],
                }
            )
        """
    ),
    wrongs=[
        Wrong(
            "swapped_axes",
            "Regresses budget on revenue (x and y swapped) -> the slope answers a different question",
            "Hồi quy ngân sách theo doanh thu (đổi chỗ x và y) -> độ dốc trả lời một câu hỏi khác",
            code(
                """
                def solve(monthly, plan):
                    x, y = monthly["revenue"], monthly["budget"]
                    slope = x.cov(y) / x.var()
                    intercept = y.mean() - slope * x.mean()
                    r2 = x.corr(y) ** 2
                    forecast = intercept + slope * plan["next_budget"].iloc[0]
                    return pd.DataFrame(
                        {"slope": [round(slope, 4)], "intercept": [round(intercept, 2)], "r_squared": [round(r2, 4)], "forecast": [round(forecast, 2)]}
                    )
                """
            ),
        ),
        Wrong(
            "slope_equals_r",
            "Uses the correlation r as the slope -> forgets to rescale by sd(y) / sd(x)",
            "Dùng hệ số tương quan r làm độ dốc -> quên nhân với sd(y) / sd(x)",
            code(
                """
                def solve(monthly, plan):
                    x, y = monthly["budget"], monthly["revenue"]
                    slope = x.corr(y)
                    intercept = y.mean() - slope * x.mean()
                    r2 = x.corr(y) ** 2
                    forecast = intercept + slope * plan["next_budget"].iloc[0]
                    return pd.DataFrame(
                        {"slope": [round(slope, 4)], "intercept": [round(intercept, 2)], "r_squared": [round(r2, 4)], "forecast": [round(forecast, 2)]}
                    )
                """
            ),
        ),
    ],
    approach_en=[
        "Least squares slope = cov(x, y) / var(x); pandas `cov` and `var` both use n − 1, so the ratio is exact.",
        "The line passes through (mean x, mean y), which gives the intercept.",
        "In simple regression r² equals the squared Pearson correlation.",
        "Forecast with the unrounded coefficients, then round.",
    ],
    approach_vi=[
        "Độ dốc bình phương tối thiểu = cov(x, y) / var(x); `cov` và `var` của pandas cùng chia cho n − 1 nên tỷ số chính xác.",
        "Đường hồi quy đi qua điểm (mean x, mean y), từ đó suy ra hệ số chặn.",
        "Trong hồi quy đơn, r² bằng bình phương hệ số Pearson.",
        "Dự báo bằng hệ số chưa làm tròn, rồi mới làm tròn.",
    ],
    seed=83,
)


# ---------------------------------------------------------------- T9 A/B testing
def make_991(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    n = [700, 2400, 1400, 1800][SIZE[test] + (test == "hidden_1")]
    variant = rng.choice(["A", "B"], n)
    base = float(rng.uniform(0.05, 0.1))
    lift = float(rng.choice([1.0, 1.25, 1.45]))
    p = np.where(variant == "A", base, base * lift)
    return {"ab_users": pd.DataFrame({"user_id": np.arange(1, n + 1), "variant": variant, "converted": (rng.random(n) < p).astype(int)})}


AB_SOLUTION = code(
    """
    def solve(ab_users):
        g = ab_users.groupby("variant")["converted"].agg(["count", "sum"])
        na, nb = g.loc["A", "count"], g.loc["B", "count"]
        pa, pb = g.loc["A", "sum"] / na, g.loc["B", "sum"] / nb
        pooled = (g.loc["A", "sum"] + g.loc["B", "sum"]) / (na + nb)
        z = (pb - pa) / np.sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
        return pd.DataFrame(
            {
                "users_a": [int(na)],
                "users_b": [int(nb)],
                "cr_a": [round(pa, 4)],
                "cr_b": [round(pb, 4)],
                "uplift_pct": [round((pb / pa - 1) * 100, 2)],
                "z_stat": [round(z, 3)],
                "significant": ["yes" if abs(z) > 1.96 else "no"],
            }
        )
    """
)

P991 = Problem(
    slug="python-991-ab-test-uplift-z-test",
    topic="stats-ab-testing",
    title="A/B Test: Uplift and Two-Proportion z-test",
    title_vi="A/B test: uplift và z-test hai tỷ lệ",
    difficulty="medium",
    tags=["ab-testing", "z-test", "proportion", "uplift"],
    tables=[
        Table(
            "ab_users",
            [
                Col("user_id", "INTEGER", "User ID", "Mã người dùng"),
                Col("variant", "TEXT", "`'A'` (control) or `'B'` (new checkout)", "`'A'` (đối chứng) hoặc `'B'` (trang thanh toán mới)"),
                Col("converted", "INTEGER", "1 if the user paid, else 0", "1 nếu người dùng đã thanh toán, ngược lại 0"),
            ],
        )
    ],
    make=make_991,
    context_en="**PayLite** (fictional) tested a new checkout page (B) against the current one (A). Report the "
    "conversion rates, the relative uplift and a two-proportion z-test.",
    context_vi="**PayLite** (hư cấu) thử nghiệm trang thanh toán mới (B) so với trang hiện tại (A). Hãy báo cáo tỷ lệ "
    "chuyển đổi, uplift tương đối và z-test hai tỷ lệ.",
    req_en=[
        "`cr_a`, `cr_b` = converted users / users of each variant.",
        "`uplift_pct` = (cr_b / cr_a − 1) × 100 (relative uplift, not percentage points).",
        "z = (cr_b − cr_a) / √(p̂ (1 − p̂) (1/n_A + 1/n_B)) with the **pooled** rate p̂ = all conversions / all users.",
        "`significant` = `'yes'` when |z| > 1.96. Round rates to **4**, uplift to **2**, z to **3** decimals.",
    ],
    req_vi=[
        "`cr_a`, `cr_b` = số người chuyển đổi / số người dùng của từng biến thể.",
        "`uplift_pct` = (cr_b / cr_a − 1) × 100 (uplift tương đối, không phải điểm phần trăm).",
        "z = (cr_b − cr_a) / √(p̂ (1 − p̂) (1/n_A + 1/n_B)) với tỷ lệ **gộp** p̂ = tổng chuyển đổi / tổng người dùng.",
        "`significant` = `'yes'` khi |z| > 1.96. Làm tròn tỷ lệ **4**, uplift **2**, z **3** chữ số thập phân.",
    ],
    output=[
        OutCol("users_a", "Users in A", "Số người dùng nhóm A"),
        OutCol("users_b", "Users in B", "Số người dùng nhóm B"),
        OutCol("cr_a", "Conversion rate of A, 4 decimals", "Tỷ lệ chuyển đổi của A, 4 chữ số"),
        OutCol("cr_b", "Conversion rate of B, 4 decimals", "Tỷ lệ chuyển đổi của B, 4 chữ số"),
        OutCol("uplift_pct", "Relative uplift of B over A in %, 2 decimals", "Uplift tương đối của B so với A (%), 2 chữ số"),
        OutCol("z_stat", "Pooled two-proportion z, 3 decimals", "Thống kê z hai tỷ lệ (gộp), 3 chữ số"),
        OutCol("significant", "`'yes'` or `'no'`", "`'yes'` hoặc `'no'`"),
    ],
    sort_en="one row",
    sort_vi="một dòng",
    solution=AB_SOLUTION,
    wrongs=[
        Wrong(
            "absolute_uplift",
            "Reports the difference in percentage points (cr_b − cr_a) × 100 as the uplift",
            "Báo cáo chênh lệch điểm phần trăm (cr_b − cr_a) × 100 làm uplift",
            AB_SOLUTION.replace('round((pb / pa - 1) * 100, 2)', "round((pb - pa) * 100, 2)"),
        ),
        Wrong(
            "unpooled_se",
            "Uses the unpooled standard error √(p_A(1−p_A)/n_A + p_B(1−p_B)/n_B) instead of the pooled one",
            "Dùng sai số chuẩn không gộp √(p_A(1−p_A)/n_A + p_B(1−p_B)/n_B) thay vì sai số chuẩn gộp",
            AB_SOLUTION.replace(
                "z = (pb - pa) / np.sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))",
                "z = (pb - pa) / np.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)",
            ),
        ),
    ],
    approach_en=[
        "Count users and conversions per variant with `groupby('variant')['converted'].agg(['count', 'sum'])`.",
        "Under H0 both variants share one rate, so the z-test uses the pooled rate in the standard error.",
        "Relative uplift divides by the control rate; compare |z| with 1.96 for the 5% level.",
    ],
    approach_vi=[
        "Đếm người dùng và số chuyển đổi theo biến thể bằng `groupby('variant')['converted'].agg(['count', 'sum'])`.",
        "Theo H0 hai biến thể có chung một tỷ lệ, nên z-test dùng tỷ lệ gộp trong sai số chuẩn.",
        "Uplift tương đối chia cho tỷ lệ của nhóm đối chứng; so |z| với 1.96 cho mức 5%.",
    ],
    seed=91,
)


def make_992(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    n_days = [10, 21, 14, 16][SIZE[test] + (test == "hidden_1")]
    scenario = {"visible": "guardrail", "sample_2": "rollout", "sample_3": "flat", "hidden_1": str(rng.choice(["guardrail", "rollout"]))}[test]
    base = float(rng.uniform(0.04, 0.07))
    lift = 1.0 if scenario == "flat" else float(rng.uniform(1.25, 1.4))
    refund_a = float(rng.uniform(0.04, 0.07))
    refund_b = refund_a * (float(rng.uniform(1.6, 2.0)) if scenario == "guardrail" else float(rng.uniform(0.85, 1.05)))
    rows = []
    for d in days(n_days, "2026-04-01"):
        for v, p, r in (("A", base, refund_a), ("B", base * lift, refund_b)):
            users = int(rng.integers(300, 3000))
            conv = int(rng.binomial(users, p))
            rows.append({"day": d, "variant": v, "users": users, "conversions": conv, "refunds": int(rng.binomial(conv, r))})
    return {"ab_daily": pd.DataFrame(rows)}


P992 = Problem(
    slug="python-992-rollout-decision-with-guardrail",
    topic="stats-ab-testing",
    title="Roll Out or Hold? A/B Decision with a Guardrail Metric",
    title_vi="Rollout hay chờ? Quyết định A/B có guardrail metric",
    difficulty="hard",
    tags=["ab-testing", "guardrail-metric", "z-test", "decision"],
    tables=[
        Table(
            "ab_daily",
            [
                Col("day", "DATE", "Day", "Ngày"),
                Col("variant", "TEXT", "`'A'` or `'B'`", "`'A'` hoặc `'B'`"),
                Col("users", "INTEGER", "Users exposed that day", "Số người dùng tham gia trong ngày"),
                Col("conversions", "INTEGER", "Users who paid", "Số người đã thanh toán"),
                Col("refunds", "INTEGER", "Paid orders refunded later", "Số đơn đã thanh toán bị hoàn tiền sau đó"),
            ],
        )
    ],
    make=make_992,
    context_en="**PayLite** (fictional) wants an automatic recommendation for its experiment dashboard. A higher "
    "conversion rate is not enough: the refund rate is a **guardrail metric** that must not get worse by more "
    "than 10%.",
    context_vi="**PayLite** (hư cấu) muốn có đề xuất tự động trên dashboard thử nghiệm. Tỷ lệ chuyển đổi cao hơn là "
    "chưa đủ: tỷ lệ hoàn tiền là **guardrail metric** và không được xấu đi quá 10%.",
    req_en=[
        "Use totals over all days: `cr` = conversions / users, `refund_rate` = refunds / conversions, per variant.",
        "`z_stat` = pooled two-proportion z of the conversion rates of B vs A (as in the previous problem).",
        "`decision` = `'rollout'` only if z_stat > 1.96 **and** refund_rate_b ≤ 1.10 × refund_rate_a; otherwise `'hold'`.",
        "Round rates to **4** and z to **3** decimals. Return one row.",
    ],
    req_vi=[
        "Dùng tổng của mọi ngày: `cr` = conversions / users, `refund_rate` = refunds / conversions, cho từng biến thể.",
        "`z_stat` = thống kê z hai tỷ lệ (gộp) của tỷ lệ chuyển đổi B so với A (như bài trước).",
        "`decision` = `'rollout'` chỉ khi z_stat > 1.96 **và** refund_rate_b ≤ 1.10 × refund_rate_a; ngược lại `'hold'`.",
        "Làm tròn tỷ lệ **4** và z **3** chữ số thập phân. Trả về một dòng.",
    ],
    output=[
        OutCol("cr_a", "Conversion rate of A, 4 decimals", "Tỷ lệ chuyển đổi của A, 4 chữ số"),
        OutCol("cr_b", "Conversion rate of B, 4 decimals", "Tỷ lệ chuyển đổi của B, 4 chữ số"),
        OutCol("z_stat", "Pooled z of B vs A, 3 decimals", "Thống kê z gộp của B so với A, 3 chữ số"),
        OutCol("refund_rate_a", "Refunds / conversions of A, 4 decimals", "Hoàn tiền / chuyển đổi của A, 4 chữ số"),
        OutCol("refund_rate_b", "Refunds / conversions of B, 4 decimals", "Hoàn tiền / chuyển đổi của B, 4 chữ số"),
        OutCol("decision", "`'rollout'` or `'hold'`", "`'rollout'` hoặc `'hold'`"),
    ],
    sort_en="one row",
    sort_vi="một dòng",
    solution=code(
        """
        def solve(ab_daily):
            t = ab_daily.groupby("variant")[["users", "conversions", "refunds"]].sum()
            cr = t["conversions"] / t["users"]
            refund = t["refunds"] / t["conversions"]
            pooled = t["conversions"].sum() / t["users"].sum()
            z = (cr["B"] - cr["A"]) / np.sqrt(pooled * (1 - pooled) * (1 / t.loc["A", "users"] + 1 / t.loc["B", "users"]))
            ok = z > 1.96 and refund["B"] <= 1.10 * refund["A"]
            return pd.DataFrame(
                {
                    "cr_a": [round(cr["A"], 4)],
                    "cr_b": [round(cr["B"], 4)],
                    "z_stat": [round(z, 3)],
                    "refund_rate_a": [round(refund["A"], 4)],
                    "refund_rate_b": [round(refund["B"], 4)],
                    "decision": ["rollout" if ok else "hold"],
                }
            )
        """
    ),
    wrongs=[
        Wrong(
            "ignores_guardrail",
            "Decides from the z-test alone -> rolls out a variant that makes refunds much worse",
            "Quyết định chỉ dựa vào z-test -> rollout một biến thể làm tỷ lệ hoàn tiền tệ hơn nhiều",
            code(
                """
                def solve(ab_daily):
                    t = ab_daily.groupby("variant")[["users", "conversions", "refunds"]].sum()
                    cr = t["conversions"] / t["users"]
                    refund = t["refunds"] / t["conversions"]
                    pooled = t["conversions"].sum() / t["users"].sum()
                    z = (cr["B"] - cr["A"]) / np.sqrt(pooled * (1 - pooled) * (1 / t.loc["A", "users"] + 1 / t.loc["B", "users"]))
                    return pd.DataFrame(
                        {
                            "cr_a": [round(cr["A"], 4)],
                            "cr_b": [round(cr["B"], 4)],
                            "z_stat": [round(z, 3)],
                            "refund_rate_a": [round(refund["A"], 4)],
                            "refund_rate_b": [round(refund["B"], 4)],
                            "decision": ["rollout" if z > 1.96 else "hold"],
                        }
                    )
                """
            ),
        ),
        Wrong(
            "mean_of_daily_rates",
            "Averages daily conversion and refund rates instead of dividing the totals",
            "Lấy trung bình tỷ lệ chuyển đổi và hoàn tiền theo ngày thay vì chia trên tổng",
            code(
                """
                def solve(ab_daily):
                    d = ab_daily.assign(
                        cr=ab_daily["conversions"] / ab_daily["users"], refund=ab_daily["refunds"] / ab_daily["conversions"]
                    )
                    m = d.groupby("variant")[["cr", "refund"]].mean()
                    t = ab_daily.groupby("variant")[["users", "conversions"]].sum()
                    cr, refund = m["cr"], m["refund"]
                    pooled = t["conversions"].sum() / t["users"].sum()
                    z = (cr["B"] - cr["A"]) / np.sqrt(pooled * (1 - pooled) * (1 / t.loc["A", "users"] + 1 / t.loc["B", "users"]))
                    ok = z > 1.96 and refund["B"] <= 1.10 * refund["A"]
                    return pd.DataFrame(
                        {
                            "cr_a": [round(cr["A"], 4)],
                            "cr_b": [round(cr["B"], 4)],
                            "z_stat": [round(z, 3)],
                            "refund_rate_a": [round(refund["A"], 4)],
                            "refund_rate_b": [round(refund["B"], 4)],
                            "decision": ["rollout" if ok else "hold"],
                        }
                    )
                """
            ),
        ),
    ],
    approach_en=[
        "Sum users, conversions and refunds per variant over every day.",
        "Compute both rates per variant and the pooled z for conversion.",
        "Roll out only when the primary metric wins **and** the guardrail holds; one condition is not enough.",
    ],
    approach_vi=[
        "Cộng users, conversions và refunds theo biến thể trên mọi ngày.",
        "Tính hai tỷ lệ cho từng biến thể và z gộp cho tỷ lệ chuyển đổi.",
        "Chỉ rollout khi chỉ số chính thắng **và** guardrail vẫn giữ được; một điều kiện là chưa đủ.",
    ],
    seed=92,
)

from stats_problems_extra import EXTRA_PROBLEMS  # noqa: E402  (stat-104/202/304/404/502/503/703/903, added 2026-11-25)
from stats_problems_more import MORE_PROBLEMS  # noqa: E402  (two more per topic, added 2026-12-02)

PROBLEMS = sorted(
    [P911, P912, P921, P922, P931, P932, P941, P942, P951, P961, P962, P963, P971, P981, P982, P983, P991, P992, *EXTRA_PROBLEMS, *MORE_PROBLEMS],
    key=lambda p: p.slug,
)


def main(argv: list[str] | None = None) -> int:
    # The python sandbox has pandas + numpy only: make any scipy import fail here too, so a solution that
    # needs it (e.g. Series.corr(method="spearman")) is caught at authoring time, not in update_local.cmd.
    sys.modules["scipy"] = None  # type: ignore[assignment]
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path("problems"))
    parser.add_argument("--only", nargs="+", metavar="SLUG")
    parser.add_argument("--no-check", action="store_true", help="write files without grading them")
    parser.add_argument("--more", action="store_true", help="only the problems of stats_problems_more.py (added 2026-12-02)")
    args = parser.parse_args(argv)
    failed = False
    for p in PROBLEMS:
        if args.only and p.slug not in args.only:
            continue
        if args.more and p not in MORE_PROBLEMS:
            continue
        folder = write_problem(p, args.root, TOPICS)
        errors = [] if args.no_check else check_problem(folder)
        print(f"{'OK  ' if not errors else 'FAIL'} {p.slug}" + "".join(f"\n     - {e}" for e in errors))
        failed |= bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
