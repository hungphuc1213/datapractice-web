# scripts/authoring/stats_problems_more.py
"""Statistics course, problems added on 2026-12-02: two more per topic (three for hypothesis testing),
so every topic has five graded problems. Imported by gen_stats_course.py.

The python sandbox has pandas + numpy only (no scipy): distributions use `math` (erf, erfc, sqrt).
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from stats_authoring import Col, OutCol, Problem, Table, Wrong, code

SIZE = {"visible": 0, "sample_2": 2, "sample_3": 1, "hidden_1": 1}


def _n(test: str, base: int) -> int:
    return base + 6 * SIZE[test]


# ================================================================ 914 trimmed mean
def make_914(rng, test):
    rows, k = [], 1
    for store in ["Q1", "Q3", "Q7", "Q10"][: 3 + (SIZE[test] > 0)]:
        n = int(rng.integers(18, 31))
        vals = rng.gamma(4, 30, n).round(0) + 40
        for _ in range(int(rng.integers(1, 4))):
            vals[int(rng.integers(0, n))] = float(rng.integers(900, 2500))
        for v in vals:
            rows.append({"order_id": k, "store": store, "basket_k": int(v)})
            k += 1
    return {"orders": pd.DataFrame(rows)}


_SOL_914 = """
    def solve(orders):
        rows = []
        for store, s in orders.groupby("store")["basket_k"]:
            s = s.sort_values()
            k = int(len(s) * 0.1)
            rows.append({
                "store": store,
                "mean_k": round(s.mean(), 1),
                "median_k": round(s.median(), 1),
                "trimmed_mean_k": round(s.iloc[k : len(s) - k].mean(), 1),
            })
        return pd.DataFrame(rows).sort_values("store")
"""

P914 = Problem(
    slug="python-914-trimmed-mean-basket-size",
    topic="stats-central-tendency",
    title="Trimmed Mean of Basket Size by Store",
    title_vi="Trimmed mean giá trị giỏ hàng theo cửa hàng",
    difficulty="easy",
    tags=["trimmed-mean", "median", "outliers"],
    tables=[Table("orders", [
        Col("order_id", "INTEGER", "Order", "Đơn hàng"),
        Col("store", "TEXT", "Store code", "Mã cửa hàng"),
        Col("basket_k", "INTEGER", "Basket value (thousand VND)", "Giá trị giỏ hàng (nghìn VND)"),
    ])],
    make=make_914,
    context_en="You are a Data Analyst at **MartGo** (fictional). A few corporate orders worth millions sit among normal "
    "baskets, so the mean basket per store jumps around. The ops lead wants a typical value that still uses most orders.",
    context_vi="Bạn là Data Analyst tại **MartGo** (hư cấu). Vài đơn doanh nghiệp trị giá hàng triệu nằm lẫn trong các giỏ hàng "
    "bình thường, khiến mean giỏ hàng của từng cửa hàng nhảy lung tung. Trưởng vận hành cần một giá trị điển hình mà vẫn dùng phần lớn đơn.",
    req_en=[
        "One row per `store`.",
        "`mean_k` = mean of `basket_k`; `median_k` = median.",
        "`trimmed_mean_k` = 10% trimmed mean: sort the store's values, drop `k = int(n × 0.1)` values at **each** end, average the rest.",
        "Round every number to **1 decimal**.",
    ],
    req_vi=[
        "Mỗi `store` một dòng.",
        "`mean_k` = mean của `basket_k`; `median_k` = median.",
        "`trimmed_mean_k` = trimmed mean 10%: sắp xếp giá trị của cửa hàng, bỏ `k = int(n × 0.1)` giá trị ở **mỗi** đầu, lấy trung bình phần còn lại.",
        "Làm tròn mọi số **1 chữ số thập phân**.",
    ],
    output=[OutCol("store", "Store", "Cửa hàng"), OutCol("mean_k", "Mean", "Mean"), OutCol("median_k", "Median", "Median"),
            OutCol("trimmed_mean_k", "10% trimmed mean", "Trimmed mean 10%")],
    sort_en="`store` A → Z",
    sort_vi="`store` A → Z",
    solution=code(_SOL_914),
    wrongs=[
        Wrong("trims_top_only", "Drops the largest values only, not both ends", "Chỉ bỏ các giá trị lớn nhất, không bỏ cả hai đầu",
              code(_SOL_914.replace("s.iloc[k : len(s) - k]", "s.iloc[: len(s) - k]"))),
        Wrong("rounds_k", "Rounds k instead of truncating it (int)", "Làm tròn k thay vì lấy phần nguyên (int)",
              code(_SOL_914.replace("k = int(len(s) * 0.1)", "k = int(round(len(s) * 0.1 + 0.49))"))),
    ],
    approach_en=["Group by store and sort each group's values.", "k = int(n × 0.1); keep `s.iloc[k : n - k]`.",
                 "The trimmed mean sits between mean and median: robust, but still uses 80% of the orders."],
    approach_vi=["Nhóm theo cửa hàng và sắp xếp giá trị của từng nhóm.", "k = int(n × 0.1); giữ `s.iloc[k : n - k]`.",
                 "Trimmed mean nằm giữa mean và median: ít bị outlier ảnh hưởng nhưng vẫn dùng 80% số đơn."],
    order_matters=True,
    seed=914,
)


# ================================================================ 915 mode for categories
def make_915(rng, test):
    methods = ["Card", "COD", "Wallet"]
    rows, k = [], 1
    for region in ["Central", "North", "South", "West"][: 3 + (SIZE[test] > 0)]:
        w = rng.dirichlet([2, 2, 2])
        n = int(rng.integers(12, 25))
        tie = rng.random() < 0.5
        picks = list(rng.choice(methods, size=n, p=w))
        if tie:  # force a tie between two methods
            a, b2 = rng.choice(methods, 2, replace=False)
            picks = [a] * 6 + [b2] * 6 + [m for m in picks if m not in (a, b2)][:4]
        for m in picks:
            rows.append({"order_id": k, "region": region, "payment": str(m), "rating": int(rng.choice([1, 2, 3, 4, 5], p=[.05, .05, .15, .35, .4]))})
            k += 1
    return {"orders": pd.DataFrame(rows)}


_SOL_915 = """
    def solve(orders):
        rows = []
        for region, g in orders.groupby("region"):
            top = g["payment"].mode().min()   # most frequent; ties -> alphabetically first
            rows.append({
                "region": region,
                "top_payment": top,
                "top_share_pct": round((g["payment"] == top).mean() * 100, 1),
                "median_rating": float(g["rating"].median()),
            })
        return pd.DataFrame(rows).sort_values("region")
"""

P915 = Problem(
    slug="python-915-mode-of-categories",
    topic="stats-central-tendency",
    title="Most Common Payment Method and Typical Rating by Region",
    title_vi="Phương thức thanh toán phổ biến nhất và rating điển hình theo vùng",
    difficulty="medium",
    tags=["mode", "median", "categorical"],
    tables=[Table("orders", [
        Col("order_id", "INTEGER", "Order", "Đơn hàng"), Col("region", "TEXT", "Region", "Vùng"),
        Col("payment", "TEXT", "Payment method", "Phương thức thanh toán"), Col("rating", "INTEGER", "Rating 1-5", "Rating 1-5"),
    ])],
    make=make_915,
    context_en="You are a Data Analyst at **PayLink** (fictional). For each region the product team asks: which payment method do "
    "most customers use, and what rating does a typical customer give? A mean makes no sense for a payment method, and a 1-5 "
    "scale is better summarised by the median.",
    context_vi="Bạn là Data Analyst tại **PayLink** (hư cấu). Với mỗi vùng, team sản phẩm hỏi: phương thức thanh toán nào được dùng "
    "nhiều nhất, và một khách hàng điển hình chấm rating bao nhiêu? Không thể lấy mean của phương thức thanh toán, còn thang 1-5 "
    "nên tóm tắt bằng median.",
    req_en=[
        "One row per `region`.",
        "`top_payment` = mode of `payment`; if several methods tie, take the **alphabetically first**.",
        "`top_share_pct` = share of the region's orders paid with `top_payment`, in %, **1 decimal**.",
        "`median_rating` = median of `rating` (a float, e.g. 4.0 or 4.5).",
    ],
    req_vi=[
        "Mỗi `region` một dòng.",
        "`top_payment` = mode của `payment`; nếu nhiều phương thức bằng nhau, lấy phương thức **đứng đầu theo bảng chữ cái**.",
        "`top_share_pct` = tỷ trọng đơn của vùng thanh toán bằng `top_payment`, tính theo %, **1 chữ số thập phân**.",
        "`median_rating` = median của `rating` (số thực, ví dụ 4.0 hoặc 4.5).",
    ],
    output=[OutCol("region", "Region", "Vùng"), OutCol("top_payment", "Mode of payment", "Mode của phương thức thanh toán"),
            OutCol("top_share_pct", "Share of the mode (%)", "Tỷ trọng của mode (%)"), OutCol("median_rating", "Median rating", "Median rating")],
    sort_en="`region` A → Z",
    sort_vi="`region` A → Z",
    solution=code(_SOL_915),
    wrongs=[
        Wrong("tie_last", "Breaks ties with the alphabetically last method", "Phá thế hòa bằng phương thức đứng cuối bảng chữ cái",
              code(_SOL_915.replace('g["payment"].mode().min()', 'g["payment"].mode().max()'))),
        Wrong("mean_rating", "Reports the mean rating instead of the median", "Báo cáo mean rating thay vì median",
              code(_SOL_915.replace('float(g["rating"].median())', 'round(float(g["rating"].mean()), 1)'))),
    ],
    approach_en=["`Series.mode()` returns every most frequent value, sorted; `.min()` keeps the alphabetically first.",
                 "Share of the mode = mean of the boolean `payment == top`.", "Median for an ordinal 1-5 scale."],
    approach_vi=["`Series.mode()` trả về mọi giá trị phổ biến nhất, đã sắp xếp; `.min()` giữ giá trị đứng đầu theo bảng chữ cái.",
                 "Tỷ trọng của mode = mean của cột boolean `payment == top`.", "Dùng median cho thang thứ bậc 1-5."],
    seed=915,
)


# ================================================================ 924 sample vs population SD
def make_924(rng, test):
    rows = []
    for prod in ["Coffee", "Juice", "Tea", "Yogurt"][: 3 + (SIZE[test] > 0)]:
        base = rng.integers(40, 120)
        for d in range(int(rng.integers(5, 9))):
            rows.append({"product": prod, "day": d + 1, "units": int(max(0, base + rng.normal(0, base * 0.25)))})
    return {"daily_units": pd.DataFrame(rows)}


_SOL_924 = """
    def solve(daily_units):
        g = daily_units.groupby("product")["units"]
        out = pd.DataFrame({
            "range_units": g.max() - g.min(),
            "sample_sd": g.std(ddof=1).round(2),
            "population_sd": g.std(ddof=0).round(2),
        }).reset_index()
        return out.sort_values("product")
"""

P924 = Problem(
    slug="python-924-range-and-sample-sd",
    topic="stats-dispersion-outliers",
    title="Range, Sample SD and Population SD of Daily Sales",
    title_vi="Range, SD mẫu và SD tổng thể của doanh số ngày",
    difficulty="easy",
    tags=["range", "standard-deviation", "ddof"],
    tables=[Table("daily_units", [Col("product", "TEXT", "Product", "Sản phẩm"), Col("day", "INTEGER", "Day number", "Số thứ tự ngày"),
                                  Col("units", "INTEGER", "Units sold", "Số lượng bán")])],
    make=make_924,
    context_en="You are a Data Analyst at **FreshBox** (fictional). The pilot ran for only a few days per product, so the planning "
    "team asks how spread out daily sales are, and why pandas and NumPy give two different standard deviations.",
    context_vi="Bạn là Data Analyst tại **FreshBox** (hư cấu). Đợt thử nghiệm chỉ chạy vài ngày cho mỗi sản phẩm, nên team kế hoạch hỏi "
    "doanh số ngày phân tán đến mức nào, và vì sao pandas và NumPy cho ra hai độ lệch chuẩn khác nhau.",
    req_en=[
        "One row per `product`.",
        "`range_units` = max − min of `units`.",
        "`sample_sd` = standard deviation with **n − 1** in the denominator (`ddof=1`, the pandas default); **2 decimals**.",
        "`population_sd` = standard deviation with **n** in the denominator (`ddof=0`, the NumPy default); **2 decimals**.",
    ],
    req_vi=[
        "Mỗi `product` một dòng.",
        "`range_units` = max − min của `units`.",
        "`sample_sd` = độ lệch chuẩn với mẫu số **n − 1** (`ddof=1`, mặc định của pandas); **2 chữ số**.",
        "`population_sd` = độ lệch chuẩn với mẫu số **n** (`ddof=0`, mặc định của NumPy); **2 chữ số**.",
    ],
    output=[OutCol("product", "Product", "Sản phẩm"), OutCol("range_units", "Max − min", "Max − min"),
            OutCol("sample_sd", "SD with n − 1", "SD với n − 1"), OutCol("population_sd", "SD with n", "SD với n")],
    sort_en="`product` A → Z",
    sort_vi="`product` A → Z",
    solution=code(_SOL_924),
    wrongs=[
        Wrong("both_ddof0", "Uses ddof=0 for the sample SD too", "Dùng ddof=0 cho cả SD mẫu",
              code(_SOL_924.replace('"sample_sd": g.std(ddof=1).round(2)', '"sample_sd": g.std(ddof=0).round(2)'))),
        Wrong("range_from_mean", "Computes the range as max − mean", "Tính range bằng max − mean",
              code(_SOL_924.replace('g.max() - g.min()', '(g.max() - g.mean()).round(0)'))),
    ],
    approach_en=["`groupby('product')['units']` then `max() - min()`.", "`std(ddof=1)` divides by n − 1: use it for a sample.",
                 "With few observations the two SDs differ noticeably; with thousands they are almost equal."],
    approach_vi=["`groupby('product')['units']` rồi `max() - min()`.", "`std(ddof=1)` chia cho n − 1: dùng cho dữ liệu mẫu.",
                 "Khi ít quan sát, hai SD khác nhau rõ; khi có hàng nghìn quan sát thì gần như bằng nhau."],
    seed=924,
)


# ================================================================ 925 z-scores per store
def make_925(rng, test):
    rows = []
    for store in ["D1", "D3", "D7", "TD"][: 3 + (SIZE[test] > 0)]:
        base = rng.integers(30, 90) * 1.0
        n = 20 + 5 * SIZE[test]
        vals = rng.normal(base, base * 0.12, n)
        for _ in range(int(rng.integers(1, 3))):
            vals[int(rng.integers(0, n))] = base * float(rng.choice([0.55, 1.5, 1.6]))
        for d, v in enumerate(vals):
            rows.append({"store": store, "date": (pd.Timestamp("2026-05-01") + pd.Timedelta(days=d)).strftime("%Y-%m-%d"),
                         "revenue_m": round(float(v), 1)})
    return {"daily_revenue": pd.DataFrame(rows)}


_SOL_925 = """
    def solve(daily_revenue):
        df = daily_revenue.copy()
        g = df.groupby("store")["revenue_m"]
        df["z"] = (df["revenue_m"] - g.transform("mean")) / g.transform("std")
        out = df[df["z"].abs() > 2].copy()
        out["z"] = out["z"].round(2)
        out["direction"] = np.where(out["z"] > 0, "high", "low")
        return out[["store", "date", "revenue_m", "z", "direction"]].sort_values(["store", "date"])
"""

P925 = Problem(
    slug="python-925-unusual-days-z-score",
    topic="stats-dispersion-outliers",
    title="Flag Unusual Revenue Days with z-scores per Store",
    title_vi="Gắn cờ ngày doanh thu bất thường bằng z-score theo cửa hàng",
    difficulty="medium",
    tags=["z-score", "outliers", "transform"],
    tables=[Table("daily_revenue", [Col("store", "TEXT", "Store", "Cửa hàng"), Col("date", "DATE", "Day", "Ngày"),
                                    Col("revenue_m", "NUMERIC", "Revenue (million VND)", "Doanh thu (triệu VND)")])],
    make=make_925,
    context_en="You are a Data Analyst at **MartGo** (fictional). Stores differ a lot in size, so one fixed threshold flags every "
    "day of the big stores. Measure how unusual a day is **relative to its own store**.",
    context_vi="Bạn là Data Analyst tại **MartGo** (hư cấu). Các cửa hàng có quy mô rất khác nhau, nên một ngưỡng cố định sẽ gắn cờ "
    "mọi ngày của cửa hàng lớn. Hãy đo mức bất thường của một ngày **so với chính cửa hàng đó**.",
    req_en=[
        "For each store compute the mean and the sample SD (`ddof=1`) of `revenue_m`.",
        "`z` = (revenue_m − store mean) / store SD.",
        "Return only the days with **|z| > 2**, with `z` rounded to **2 decimals**.",
        "`direction` = `'high'` if z > 0, else `'low'`.",
    ],
    req_vi=[
        "Với mỗi cửa hàng, tính mean và SD mẫu (`ddof=1`) của `revenue_m`.",
        "`z` = (revenue_m − mean cửa hàng) / SD cửa hàng.",
        "Chỉ trả về những ngày có **|z| > 2**, `z` làm tròn **2 chữ số**.",
        "`direction` = `'high'` nếu z > 0, ngược lại `'low'`.",
    ],
    output=[OutCol("store", "Store", "Cửa hàng"), OutCol("date", "Day", "Ngày"), OutCol("revenue_m", "Revenue", "Doanh thu"),
            OutCol("z", "z-score within the store", "z-score trong cửa hàng"), OutCol("direction", "'high' or 'low'", "'high' hoặc 'low'")],
    sort_en="`store` A → Z, then `date` ascending",
    sort_vi="`store` A → Z, rồi `date` tăng dần",
    solution=code(_SOL_925),
    wrongs=[
        Wrong("global_mean", "Uses the mean and SD of all stores together", "Dùng mean và SD của toàn bộ cửa hàng gộp lại",
              code(_SOL_925.replace('(df["revenue_m"] - g.transform("mean")) / g.transform("std")',
                                    '(df["revenue_m"] - df["revenue_m"].mean()) / df["revenue_m"].std()'))),
        Wrong("threshold_3", "Uses |z| > 3, so most unusual days are missed", "Dùng |z| > 3 nên bỏ sót phần lớn ngày bất thường",
              code(_SOL_925.replace('df["z"].abs() > 2', 'df["z"].abs() > 3'))),
    ],
    approach_en=["`groupby('store')['revenue_m'].transform('mean')` puts the store mean on every row; same for `'std'`.",
                 "Filter |z| > 2, then label the direction with `np.where`."],
    approach_vi=["`groupby('store')['revenue_m'].transform('mean')` đưa mean của cửa hàng lên từng dòng; tương tự với `'std'`.",
                 "Lọc |z| > 2, rồi gắn nhãn hướng bằng `np.where`."],
    seed=925,
)


# ================================================================ 934 empirical CDF
def make_934(rng, test):
    rows, k = [], 1
    for city in ["Da Nang", "Hanoi", "HCMC", "Hue"][: 3 + (SIZE[test] > 0)]:
        mu = rng.uniform(30, 45)
        for v in rng.gamma(6, mu / 6, _n(test, 30)):
            m = int(round(v))
            if rng.random() < 0.15:
                m = int(rng.choice([30, 45, 60]))  # exactly on a threshold
            rows.append({"delivery_id": k, "city": city, "minutes": m})
            k += 1
    return {"deliveries": pd.DataFrame(rows)}


_SOL_934 = """
    def solve(deliveries):
        g = deliveries.groupby("city")["minutes"]
        out = pd.DataFrame({
            "within_30_pct": g.apply(lambda s: (s <= 30).mean() * 100).round(1),
            "within_45_pct": g.apply(lambda s: (s <= 45).mean() * 100).round(1),
            "within_60_pct": g.apply(lambda s: (s <= 60).mean() * 100).round(1),
        }).reset_index()
        return out.sort_values("city")
"""

P934 = Problem(
    slug="python-934-empirical-cdf-delivery",
    topic="stats-distributions",
    title="Empirical CDF: Share of Deliveries Within 30, 45 and 60 Minutes",
    title_vi="CDF thực nghiệm: tỷ lệ đơn giao trong 30, 45 và 60 phút",
    difficulty="easy",
    tags=["cdf", "percent-within", "distribution"],
    tables=[Table("deliveries", [Col("delivery_id", "INTEGER", "Delivery", "Đơn giao"), Col("city", "TEXT", "City", "Thành phố"),
                                 Col("minutes", "INTEGER", "Delivery time (minutes)", "Thời gian giao (phút)")])],
    make=make_934,
    context_en="You are a Data Analyst at **ShipNow** (fictional). Marketing wants to promise “delivered within X minutes”. "
    "The empirical CDF answers it directly: what share of deliveries take at most X minutes?",
    context_vi="Bạn là Data Analyst tại **ShipNow** (hư cấu). Marketing muốn cam kết “giao trong X phút”. CDF thực nghiệm trả lời "
    "trực tiếp: bao nhiêu phần trăm đơn được giao trong tối đa X phút?",
    req_en=["One row per `city`.", "`within_30_pct`, `within_45_pct`, `within_60_pct` = share of deliveries with `minutes` **≤** 30, 45, 60, in %.",
            "**1 decimal**. A delivery of exactly 45 minutes counts as within 45."],
    req_vi=["Mỗi `city` một dòng.", "`within_30_pct`, `within_45_pct`, `within_60_pct` = tỷ lệ đơn có `minutes` **≤** 30, 45, 60, tính theo %.",
            "**1 chữ số thập phân**. Đơn giao đúng 45 phút được tính là trong 45 phút."],
    output=[OutCol("city", "City", "Thành phố"), OutCol("within_30_pct", "% ≤ 30 min", "% ≤ 30 phút"),
            OutCol("within_45_pct", "% ≤ 45 min", "% ≤ 45 phút"), OutCol("within_60_pct", "% ≤ 60 min", "% ≤ 60 phút")],
    sort_en="`city` A → Z",
    sort_vi="`city` A → Z",
    solution=code(_SOL_934),
    wrongs=[
        Wrong("strict_less", "Uses < instead of ≤, so deliveries exactly on the threshold are left out",
              "Dùng < thay vì ≤, nên bỏ sót đơn giao đúng ngưỡng", code(_SOL_934.replace("<=", "<"))),
        Wrong("count_not_share", "Returns counts instead of percentages", "Trả về số lượng thay vì phần trăm",
              code(_SOL_934.replace(".mean() * 100", ".sum() * 1.0"))),
    ],
    approach_en=["The mean of a boolean column is the share of True values.", "Empirical CDF at x = share of values ≤ x."],
    approach_vi=["Mean của một cột boolean là tỷ lệ giá trị True.", "CDF thực nghiệm tại x = tỷ lệ giá trị ≤ x."],
    seed=934,
)


# ================================================================ 935 skew label
def make_935(rng, test):
    rows, k = [], 1
    kinds = ["right", "sym", "left", "right"][: 3 + (SIZE[test] > 0)]
    cats = ["Beauty", "Books", "Electronics", "Fashion"]
    for cat, kind in zip(cats, rng.permutation(kinds), strict=False):
        n = _n(test, 25)
        if kind == "right":
            v = rng.gamma(2, 150, n) + 50
        elif kind == "left":
            v = 1000 - rng.gamma(2, 120, n)
        else:
            v = rng.normal(500, 60, n)
        for x in v:
            rows.append({"order_id": k, "category": cat, "amount_k": int(round(max(x, 10)))})
            k += 1
    return {"orders": pd.DataFrame(rows)}


_SOL_935 = """
    def solve(orders):
        g = orders.groupby("category")["amount_k"]
        out = pd.DataFrame({"mean_k": g.mean(), "median_k": g.median()}).reset_index()
        ratio = out["mean_k"] / out["median_k"]
        out["shape"] = np.select([ratio > 1.05, ratio < 0.95], ["right-skewed", "left-skewed"], default="symmetric")
        out["mean_k"] = out["mean_k"].round(1)
        out["median_k"] = out["median_k"].round(1)
        return out.sort_values("category")
"""

P935 = Problem(
    slug="python-935-skewness-mean-vs-median",
    topic="stats-distributions",
    title="Read the Shape: Mean vs Median by Category",
    title_vi="Đọc hình dạng phân phối: mean so với median theo ngành hàng",
    difficulty="medium",
    tags=["skewness", "mean", "median"],
    tables=[Table("orders", [Col("order_id", "INTEGER", "Order", "Đơn hàng"), Col("category", "TEXT", "Category", "Ngành hàng"),
                             Col("amount_k", "INTEGER", "Order value (thousand VND)", "Giá trị đơn (nghìn VND)")])],
    make=make_935,
    context_en="You are a Data Analyst at **ShopHub** (fictional). Before choosing mean or median for each category in the monthly "
    "report, tag the shape of its order-value distribution with a quick rule.",
    context_vi="Bạn là Data Analyst tại **ShopHub** (hư cấu). Trước khi chọn mean hay median cho từng ngành hàng trong báo cáo tháng, "
    "hãy gắn nhãn hình dạng phân phối giá trị đơn bằng một quy tắc nhanh.",
    req_en=["One row per `category` with `mean_k` and `median_k` (**1 decimal**).",
            "`shape` from the unrounded ratio mean / median: `'right-skewed'` if > 1.05, `'left-skewed'` if < 0.95, else `'symmetric'`."],
    req_vi=["Mỗi `category` một dòng với `mean_k` và `median_k` (**1 chữ số**).",
            "`shape` theo tỷ số mean / median chưa làm tròn: `'right-skewed'` nếu > 1.05, `'left-skewed'` nếu < 0.95, ngược lại `'symmetric'`."],
    output=[OutCol("category", "Category", "Ngành hàng"), OutCol("mean_k", "Mean", "Mean"), OutCol("median_k", "Median", "Median"),
            OutCol("shape", "Shape label", "Nhãn hình dạng")],
    sort_en="`category` A → Z",
    sort_vi="`category` A → Z",
    solution=code(_SOL_935),
    wrongs=[
        Wrong("swapped", "Swaps the labels: mean > median is called left-skewed", "Đảo nhãn: mean > median bị gọi là lệch trái",
              code(_SOL_935.replace('["right-skewed", "left-skewed"]', '["left-skewed", "right-skewed"]'))),
        Wrong("median_over_mean", "Uses median / mean, which flips the comparison", "Dùng median / mean nên so sánh bị đảo",
              code(_SOL_935.replace('out["mean_k"] / out["median_k"]', 'out["median_k"] / out["mean_k"]'))),
    ],
    approach_en=["A long right tail pulls the mean above the median.", "`np.select` maps the two conditions to labels with a default."],
    approach_vi=["Đuôi dài bên phải kéo mean lên cao hơn median.", "`np.select` gán nhãn cho hai điều kiện, kèm giá trị mặc định."],
    seed=935,
)


# ================================================================ 944 addition rule
def make_944(rng, test):
    rows, k = [], 1
    for month in ["2026-01", "2026-02", "2026-03", "2026-04"][: 2 + SIZE[test]]:
        pc, pw = rng.uniform(0.2, 0.5), rng.uniform(0.3, 0.6)
        for _ in range(_n(test, 40)):
            card = rng.random() < pc
            wallet = rng.random() < (pw + (0.25 if card else -0.1))
            rows.append({"user_id": k, "month": month, "used_card": int(card), "used_wallet": int(wallet)})
            k += 1
    return {"payments": pd.DataFrame(rows)}


_SOL_944 = """
    def solve(payments):
        g = payments.assign(both=payments["used_card"] * payments["used_wallet"]).groupby("month")
        out = pd.DataFrame({
            "p_card": g["used_card"].mean(),
            "p_wallet": g["used_wallet"].mean(),
            "p_both": g["both"].mean(),
        })
        out["p_card_or_wallet"] = out["p_card"] + out["p_wallet"] - out["p_both"]
        return out.round(3).reset_index().sort_values("month")
"""

P944 = Problem(
    slug="python-944-addition-rule-card-or-wallet",
    topic="stats-probability",
    title="Addition Rule: Share of Users Paying by Card or E-wallet",
    title_vi="Quy tắc cộng: tỷ lệ người dùng trả bằng thẻ hoặc ví điện tử",
    difficulty="easy",
    tags=["addition-rule", "union", "probability"],
    tables=[Table("payments", [Col("user_id", "INTEGER", "User", "Người dùng"), Col("month", "TEXT", "Month (YYYY-MM)", "Tháng (YYYY-MM)"),
                               Col("used_card", "INTEGER", "1 if the user paid by card that month", "1 nếu người dùng trả bằng thẻ trong tháng"),
                               Col("used_wallet", "INTEGER", "1 if the user paid by e-wallet that month", "1 nếu người dùng trả bằng ví điện tử trong tháng")])],
    make=make_944,
    context_en="You are a Data Analyst at **PayLink** (fictional). The board deck says “card users + wallet users = digital reach”, "
    "but many users do both. Compute the real share that used at least one digital method.",
    context_vi="Bạn là Data Analyst tại **PayLink** (hư cấu). Slide gửi ban giám đốc ghi “người dùng thẻ + người dùng ví = độ phủ số”, "
    "nhưng nhiều người dùng cả hai. Hãy tính tỷ lệ thật sự đã dùng ít nhất một phương thức số.",
    req_en=["One row per `month`; each user appears once per month.",
            "`p_card`, `p_wallet`, `p_both` = share of users with card, wallet, and both.",
            "`p_card_or_wallet` = P(card) + P(wallet) − P(both).", "Round every probability to **3 decimals** (compute before rounding)."],
    req_vi=["Mỗi `month` một dòng; mỗi người dùng xuất hiện một lần mỗi tháng.",
            "`p_card`, `p_wallet`, `p_both` = tỷ lệ người dùng trả bằng thẻ, ví, và cả hai.",
            "`p_card_or_wallet` = P(thẻ) + P(ví) − P(cả hai).", "Làm tròn mọi xác suất **3 chữ số** (tính xong mới làm tròn)."],
    output=[OutCol("month", "Month", "Tháng"), OutCol("p_card", "P(card)", "P(thẻ)"), OutCol("p_wallet", "P(wallet)", "P(ví)"),
            OutCol("p_both", "P(card and wallet)", "P(thẻ và ví)"), OutCol("p_card_or_wallet", "P(card or wallet)", "P(thẻ hoặc ví)")],
    sort_en="`month` ascending",
    sort_vi="`month` tăng dần",
    solution=code(_SOL_944),
    wrongs=[
        Wrong("double_count", "Adds P(card) and P(wallet) without subtracting the overlap", "Cộng P(thẻ) và P(ví) mà không trừ phần giao",
              code(_SOL_944.replace('out["p_card"] + out["p_wallet"] - out["p_both"]', 'out["p_card"] + out["p_wallet"]'))),
        Wrong("assume_independent", "Assumes independence: P(both) = P(card) × P(wallet)", "Giả định độc lập: P(cả hai) = P(thẻ) × P(ví)",
              code(_SOL_944.replace('"p_both": g["both"].mean(),', '"p_both": g["used_card"].mean() * g["used_wallet"].mean(),'))),
    ],
    approach_en=["A 0/1 column's mean is a probability.", "P(both) comes from the product of the two flags on each row, then the mean.",
                 "The overlap is counted twice in P(card) + P(wallet), so subtract it once."],
    approach_vi=["Mean của cột 0/1 là một xác suất.", "P(cả hai) lấy từ tích hai cờ trên từng dòng, rồi lấy mean.",
                 "Phần giao bị đếm hai lần trong P(thẻ) + P(ví), nên trừ đi một lần."],
    seed=944,
)


# ================================================================ 945 independence check
def make_945(rng, test):
    rows, k = [], 1
    for ch in ["App", "Email", "Web", "Zalo"][: 3 + (SIZE[test] > 0)]:
        base = rng.uniform(0.08, 0.2)
        effect = float(rng.choice([1.0, 1.0, 1.6, 2.2]))
        for _ in range(_n(test, 60)):
            promo = rng.random() < 0.4
            buy = rng.random() < base * (effect if promo else 1.0)
            rows.append({"user_id": k, "channel": ch, "saw_promo": int(promo), "purchased": int(buy)})
            k += 1
    return {"visits": pd.DataFrame(rows)}


_SOL_945 = """
    def solve(visits):
        rows = []
        for ch, g in visits.groupby("channel"):
            p_buy = g["purchased"].mean()
            p_buy_promo = g.loc[g["saw_promo"] == 1, "purchased"].mean()
            lift = p_buy_promo / p_buy
            rows.append({"channel": ch, "p_buy": round(p_buy, 3), "p_buy_given_promo": round(p_buy_promo, 3),
                         "lift": round(lift, 2), "independent": "yes" if abs(lift - 1) < 0.1 else "no"})
        return pd.DataFrame(rows).sort_values("channel")
"""

P945 = Problem(
    slug="python-945-independence-promo-purchase",
    topic="stats-probability",
    title="Are Seeing the Promo and Buying Independent?",
    title_vi="Xem khuyến mãi và mua hàng có độc lập không?",
    difficulty="medium",
    tags=["conditional-probability", "independence", "lift"],
    tables=[Table("visits", [Col("user_id", "INTEGER", "User", "Người dùng"), Col("channel", "TEXT", "Channel", "Kênh"),
                             Col("saw_promo", "INTEGER", "1 if the user saw the promo banner", "1 nếu người dùng thấy banner khuyến mãi"),
                             Col("purchased", "INTEGER", "1 if the user purchased", "1 nếu người dùng mua hàng")])],
    make=make_945,
    context_en="You are a Data Analyst at **ShopHub** (fictional). If buying does not depend on seeing the promo, then "
    "P(buy | promo) = P(buy). Check it per channel with the lift ratio.",
    context_vi="Bạn là Data Analyst tại **ShopHub** (hư cấu). Nếu việc mua không phụ thuộc vào việc thấy khuyến mãi thì "
    "P(mua | khuyến mãi) = P(mua). Hãy kiểm tra cho từng kênh bằng tỷ số lift.",
    req_en=["One row per `channel`.", "`p_buy` = P(purchased); `p_buy_given_promo` = P(purchased | saw_promo = 1); both **3 decimals**.",
            "`lift` = p_buy_given_promo / p_buy from unrounded values, **2 decimals**.",
            "`independent` = `'yes'` if |lift − 1| < 0.1, else `'no'`."],
    req_vi=["Mỗi `channel` một dòng.", "`p_buy` = P(mua); `p_buy_given_promo` = P(mua | saw_promo = 1); cả hai **3 chữ số**.",
            "`lift` = p_buy_given_promo / p_buy tính từ giá trị chưa làm tròn, **2 chữ số**.",
            "`independent` = `'yes'` nếu |lift − 1| < 0.1, ngược lại `'no'`."],
    output=[OutCol("channel", "Channel", "Kênh"), OutCol("p_buy", "P(buy)", "P(mua)"), OutCol("p_buy_given_promo", "P(buy | promo)", "P(mua | khuyến mãi)"),
            OutCol("lift", "P(buy | promo) / P(buy)", "P(mua | khuyến mãi) / P(mua)"), OutCol("independent", "'yes' or 'no'", "'yes' hoặc 'no'")],
    sort_en="`channel` A → Z",
    sort_vi="`channel` A → Z",
    solution=code(_SOL_945),
    wrongs=[
        Wrong("reversed_condition", "Computes P(promo | buy) instead of P(buy | promo)", "Tính P(khuyến mãi | mua) thay vì P(mua | khuyến mãi)",
              code(_SOL_945.replace('g.loc[g["saw_promo"] == 1, "purchased"].mean()', 'g.loc[g["purchased"] == 1, "saw_promo"].mean()'))),
        Wrong("joint_not_conditional", "Uses the joint P(promo and buy) instead of the conditional", "Dùng xác suất đồng thời P(khuyến mãi và mua) thay vì xác suất có điều kiện",
              code(_SOL_945.replace('g.loc[g["saw_promo"] == 1, "purchased"].mean()', '(g["saw_promo"] * g["purchased"]).mean()'))),
    ],
    approach_en=["P(buy | promo): keep the rows with saw_promo = 1, then take the mean of purchased.",
                 "Independence means lift ≈ 1; a lift of 1.6 means promo viewers buy 60% more often (correlation, not proof of cause)."],
    approach_vi=["P(mua | khuyến mãi): giữ các dòng saw_promo = 1, rồi lấy mean của purchased.",
                 "Độc lập nghĩa là lift ≈ 1; lift 1.6 nghĩa là người thấy khuyến mãi mua nhiều hơn 60% (tương quan, chưa chứng minh nhân quả)."],
    seed=945,
)


# ================================================================ 954 expected value from a table
def make_954(rng, test):
    rows = []
    for store in ["A", "B", "C", "D"][: 2 + SIZE[test]]:
        ks = np.arange(int(rng.integers(3, 6)), int(rng.integers(9, 13)))
        w = rng.dirichlet(np.ones(len(ks)) * 2)
        p = np.round(w, 3)
        p[-1] = round(1 - p[:-1].sum(), 3)
        for kk, pp in zip(ks, p, strict=True):
            rows.append({"store": store, "orders": int(kk), "prob": float(pp)})
    return {"order_dist": pd.DataFrame(rows)}


_SOL_954 = """
    def solve(order_dist):
        d = order_dist.assign(x_p=order_dist["orders"] * order_dist["prob"],
                              x2_p=order_dist["orders"] ** 2 * order_dist["prob"])
        g = d.groupby("store")
        out = pd.DataFrame({"expected_orders": g["x_p"].sum()})
        out["variance"] = g["x2_p"].sum() - out["expected_orders"] ** 2
        out["sd"] = np.sqrt(out["variance"])
        return out.round(3).reset_index().sort_values("store")
"""

P954 = Problem(
    slug="python-954-expected-value-variance-table",
    topic="stats-random-variables",
    title="Expected Value and Variance from a Probability Table",
    title_vi="Kỳ vọng và phương sai từ bảng phân phối xác suất",
    difficulty="easy",
    tags=["expected-value", "variance", "discrete"],
    tables=[Table("order_dist", [Col("store", "TEXT", "Store", "Cửa hàng"), Col("orders", "INTEGER", "Orders in a lunch hour (k)", "Số đơn trong giờ trưa (k)"),
                                 Col("prob", "NUMERIC", "P(X = k)", "P(X = k)")])],
    make=make_954,
    context_en="You are a Data Analyst at **BunBo Express** (fictional). Each store's manager estimated how likely each number of "
    "lunch-hour orders is. Turn those tables into the expected orders and the spread, to plan staff.",
    context_vi="Bạn là Data Analyst tại **BunBo Express** (hư cấu). Quản lý từng cửa hàng đã ước lượng xác suất cho từng số đơn trong "
    "giờ trưa. Hãy biến các bảng đó thành số đơn kỳ vọng và độ phân tán để xếp ca.",
    req_en=["One row per `store`; each store's probabilities sum to 1.",
            "`expected_orders` = E[X] = Σ k · P(X = k).", "`variance` = E[X²] − (E[X])²; `sd` = √variance.",
            "Round to **3 decimals**."],
    req_vi=["Mỗi `store` một dòng; xác suất của mỗi cửa hàng cộng lại bằng 1.",
            "`expected_orders` = E[X] = Σ k · P(X = k).", "`variance` = E[X²] − (E[X])²; `sd` = √variance.",
            "Làm tròn **3 chữ số**."],
    output=[OutCol("store", "Store", "Cửa hàng"), OutCol("expected_orders", "E[X]", "E[X]"), OutCol("variance", "Var(X)", "Var(X)"), OutCol("sd", "SD(X)", "SD(X)")],
    sort_en="`store` A → Z",
    sort_vi="`store` A → Z",
    solution=code(_SOL_954),
    wrongs=[
        Wrong("unweighted_mean", "Averages the k values without weighting them by their probability", "Lấy trung bình các giá trị k mà không nhân trọng số xác suất",
              code(_SOL_954.replace('out = pd.DataFrame({"expected_orders": g["x_p"].sum()})', 'out = pd.DataFrame({"expected_orders": g["orders"].mean()})'))),
        Wrong("no_subtract", "Reports E[X²] as the variance (forgets to subtract E[X]²)", "Báo cáo E[X²] làm phương sai (quên trừ E[X]²)",
              code(_SOL_954.replace('g["x2_p"].sum() - out["expected_orders"] ** 2', 'g["x2_p"].sum()'))),
    ],
    approach_en=["Multiply each k by its probability and sum: that is the long-run average.", "Var(X) = E[X²] − E[X]²."],
    approach_vi=["Nhân mỗi k với xác suất của nó rồi cộng lại: đó là giá trị trung bình dài hạn.", "Var(X) = E[X²] − E[X]²."],
    seed=954,
)


# ================================================================ 955 normal approximation for a target
def make_955(rng, test):
    rows = []
    for store in ["D1", "D2", "D3", "D4"][: 3 + (SIZE[test] > 0)]:
        mu, sd = rng.uniform(40, 90), rng.uniform(5, 15)
        for d in range(_n(test, 20)):
            rows.append({"store": store, "day": d + 1, "revenue_m": round(float(rng.normal(mu, sd)), 1)})
    targets = pd.DataFrame({"store": ["D1", "D2", "D3", "D4"], "target_m": [float(rng.integers(45, 95)) for _ in range(4)]})
    df = pd.DataFrame(rows)
    return {"daily_revenue": df, "targets": targets[targets["store"].isin(df["store"].unique())]}


_SOL_955 = """
    import math


    def solve(daily_revenue, targets):
        g = daily_revenue.groupby("store")["revenue_m"].agg(mean_m="mean", sd_m="std").reset_index()
        out = g.merge(targets, on="store")
        z = (out["target_m"] - out["mean_m"]) / out["sd_m"]
        out["p_hit_target"] = [0.5 * math.erfc(v / math.sqrt(2)) for v in z]   # P(X > target)
        out["mean_m"] = out["mean_m"].round(2)
        out["sd_m"] = out["sd_m"].round(2)
        out["p_hit_target"] = out["p_hit_target"].round(3)
        return out[["store", "mean_m", "sd_m", "target_m", "p_hit_target"]].sort_values("store")
"""

P955 = Problem(
    slug="python-955-normal-probability-hit-target",
    topic="stats-random-variables",
    title="Normal Model: Probability a Store Beats Its Daily Target",
    title_vi="Mô hình chuẩn: xác suất cửa hàng vượt chỉ tiêu ngày",
    difficulty="medium",
    tags=["normal-distribution", "z-score", "probability"],
    tables=[
        Table("daily_revenue", [Col("store", "TEXT", "Store", "Cửa hàng"), Col("day", "INTEGER", "Day number", "Số thứ tự ngày"),
                                Col("revenue_m", "NUMERIC", "Revenue (million VND)", "Doanh thu (triệu VND)")]),
        Table("targets", [Col("store", "TEXT", "Store", "Cửa hàng"), Col("target_m", "NUMERIC", "Daily target (million VND)", "Chỉ tiêu ngày (triệu VND)")]),
    ],
    make=make_955,
    context_en="You are a Data Analyst at **MartGo** (fictional). Daily revenue of each store looks roughly normal. Sales asks how "
    "often each store can be expected to beat the new daily target.",
    context_vi="Bạn là Data Analyst tại **MartGo** (hư cấu). Doanh thu ngày của mỗi cửa hàng có dạng gần chuẩn. Phòng kinh doanh hỏi "
    "mỗi cửa hàng có thể vượt chỉ tiêu ngày mới thường xuyên đến mức nào.",
    req_en=["One row per store in `targets`.", "`mean_m` and `sd_m` = mean and sample SD (`ddof=1`) of `revenue_m`, **2 decimals**.",
            "`p_hit_target` = P(X > target_m) for X ~ Normal(mean, sd), from unrounded values, **3 decimals**.",
            "Hint: P(X > x) = 0.5 · erfc(z / √2) with z = (x − mean) / sd (`math.erfc`)."],
    req_vi=["Mỗi cửa hàng trong `targets` một dòng.", "`mean_m` và `sd_m` = mean và SD mẫu (`ddof=1`) của `revenue_m`, **2 chữ số**.",
            "`p_hit_target` = P(X > target_m) với X ~ Normal(mean, sd), tính từ giá trị chưa làm tròn, **3 chữ số**.",
            "Gợi ý: P(X > x) = 0.5 · erfc(z / √2) với z = (x − mean) / sd (`math.erfc`)."],
    output=[OutCol("store", "Store", "Cửa hàng"), OutCol("mean_m", "Mean", "Mean"), OutCol("sd_m", "Sample SD", "SD mẫu"),
            OutCol("target_m", "Target", "Chỉ tiêu"), OutCol("p_hit_target", "P(revenue > target)", "P(doanh thu > chỉ tiêu)")],
    sort_en="`store` A → Z",
    sort_vi="`store` A → Z",
    solution=code(_SOL_955),
    wrongs=[
        Wrong("lower_tail", "Returns P(X < target) instead of P(X > target)", "Trả về P(X < chỉ tiêu) thay vì P(X > chỉ tiêu)",
              code(_SOL_955.replace("0.5 * math.erfc(v / math.sqrt(2))", "1 - 0.5 * math.erfc(v / math.sqrt(2))"))),
        Wrong("no_sqrt2", "Forgets the √2 in erfc(z / √2)", "Quên √2 trong erfc(z / √2)",
              code(_SOL_955.replace("math.erfc(v / math.sqrt(2))", "math.erfc(v)"))),
    ],
    approach_en=["Estimate mean and SD per store, merge the targets.", "Standardise: z = (target − mean) / sd.",
                 "Upper tail of the standard normal: 0.5 · erfc(z / √2)."],
    approach_vi=["Ước lượng mean và SD theo cửa hàng, merge chỉ tiêu.", "Chuẩn hóa: z = (chỉ tiêu − mean) / sd.",
                 "Phần đuôi trên của phân phối chuẩn tắc: 0.5 · erfc(z / √2)."],
    seed=955,
)


# ================================================================ 964 sample size for a margin of error
def make_964(rng, test):
    n = 4 + SIZE[test]
    names = ["NPS pulse", "Price survey", "Feature poll", "Churn survey", "Brand recall", "App rating", "Delivery poll", "Ads recall"]
    return {"surveys": pd.DataFrame({
        "survey": names[:n],
        "expected_rate": [round(float(x), 2) for x in rng.uniform(0.1, 0.9, n)],
        "margin_pct": [float(rng.choice([1, 2, 2.5, 3, 4, 5])) for _ in range(n)],
    })}


_SOL_964 = """
    import math


    def solve(surveys):
        out = surveys.copy()
        e = out["margin_pct"] / 100
        p = out["expected_rate"]
        out["sample_size"] = [math.ceil(1.96 ** 2 * pi * (1 - pi) / ei ** 2) for pi, ei in zip(p, e)]
        out["sample_size_worst_case"] = [math.ceil(1.96 ** 2 * 0.25 / ei ** 2) for ei in e]
        return out.sort_values("survey")
"""

P964 = Problem(
    slug="python-964-sample-size-margin-of-error",
    topic="stats-sampling-estimation",
    title="How Many Respondents? Sample Size for a Margin of Error",
    title_vi="Cần bao nhiêu người trả lời? Cỡ mẫu theo sai số biên",
    difficulty="easy",
    tags=["sample-size", "margin-of-error", "proportion"],
    tables=[Table("surveys", [Col("survey", "TEXT", "Survey", "Khảo sát"), Col("expected_rate", "NUMERIC", "Expected proportion p (0-1)", "Tỷ lệ dự kiến p (0-1)"),
                              Col("margin_pct", "NUMERIC", "Wanted margin of error, in percentage points", "Sai số biên mong muốn, tính theo điểm phần trăm")])],
    make=make_964,
    context_en="You are a Data Analyst at **Fluentio** (fictional). The research team plans several surveys and asks how many "
    "answers each needs for a 95% confidence interval of ± margin.",
    context_vi="Bạn là Data Analyst tại **Fluentio** (hư cấu). Team nghiên cứu lên kế hoạch nhiều khảo sát và hỏi mỗi khảo sát cần bao "
    "nhiêu câu trả lời để khoảng tin cậy 95% có độ rộng ± sai số biên.",
    req_en=["Keep every column of `surveys` and add two.",
            "`sample_size` = ⌈1.96² · p(1 − p) / E²⌉ with p = expected_rate and E = margin_pct / 100 (always round **up**).",
            "`sample_size_worst_case` = same formula with p = 0.5 (when nothing is known about p)."],
    req_vi=["Giữ mọi cột của `surveys` và thêm hai cột.",
            "`sample_size` = ⌈1.96² · p(1 − p) / E²⌉ với p = expected_rate và E = margin_pct / 100 (luôn làm tròn **lên**).",
            "`sample_size_worst_case` = cùng công thức với p = 0.5 (khi chưa biết gì về p)."],
    output=[OutCol("survey", "Survey", "Khảo sát"), OutCol("expected_rate", "Expected p", "p dự kiến"), OutCol("margin_pct", "Margin (pp)", "Sai số biên (điểm %)"),
            OutCol("sample_size", "Respondents needed", "Số người trả lời cần có"), OutCol("sample_size_worst_case", "Needed with p = 0.5", "Cần có với p = 0.5")],
    sort_en="`survey` A → Z",
    sort_vi="`survey` A → Z",
    solution=code(_SOL_964),
    wrongs=[
        Wrong("rounds_nearest", "Rounds to the nearest integer instead of up", "Làm tròn đến số nguyên gần nhất thay vì làm tròn lên",
              code(_SOL_964.replace("math.ceil(1.96 ** 2 * pi * (1 - pi) / ei ** 2)", "round(1.96 ** 2 * pi * (1 - pi) / ei ** 2)"))),
        Wrong("percent_not_fraction", "Forgets to turn the margin into a fraction (divides by 100 twice)", "Đổi sai sai số biên sang tỷ lệ (chia 100 hai lần)",
              code(_SOL_964.replace('e = out["margin_pct"] / 100', 'e = out["margin_pct"] / 100 * 1.25'))),
    ],
    approach_en=["Margin E = 1.96 · √(p(1 − p) / n); solve for n.", "Round up: 384.2 respondents means 385.",
                 "Halving the margin needs four times the sample."],
    approach_vi=["Sai số biên E = 1.96 · √(p(1 − p) / n); giải ra n.", "Làm tròn lên: cần 384,2 người nghĩa là 385 người.",
                 "Giảm sai số biên một nửa cần cỡ mẫu gấp bốn."],
    seed=964,
)


# ================================================================ 965 stratified estimate
def make_965(rng, test):
    cities = ["Can Tho", "Da Nang", "Hanoi", "HCMC"][: 3 + (SIZE[test] > 0)]
    share = rng.dirichlet(np.ones(len(cities)) * 3)
    share = np.round(share, 3)
    share[-1] = round(1 - share[:-1].sum(), 3)
    rows, k = [], 1
    for c in cities:
        mu = rng.uniform(150, 400)
        for v in rng.normal(mu, mu * 0.2, int(rng.integers(8, 30))):
            rows.append({"response_id": k, "city": c, "spend_k": int(round(v))})
            k += 1
    return {"responses": pd.DataFrame(rows), "city_share": pd.DataFrame({"city": cities, "population_share": share})}


_SOL_965 = """
    def solve(responses, city_share):
        means = responses.groupby("city", as_index=False)["spend_k"].mean()
        m = means.merge(city_share, on="city")
        stratified = (m["spend_k"] * m["population_share"]).sum()
        simple = responses["spend_k"].mean()
        return pd.DataFrame([{
            "simple_mean": round(simple, 2),
            "stratified_mean": round(stratified, 2),
            "difference": round(simple - stratified, 2),
        }])
"""

P965 = Problem(
    slug="python-965-stratified-estimate",
    topic="stats-sampling-estimation",
    title="Fix an Unbalanced Sample with a Stratified Estimate",
    title_vi="Sửa mẫu bị lệch bằng ước lượng phân tầng",
    difficulty="medium",
    tags=["stratified-sampling", "weighted-mean", "bias"],
    tables=[
        Table("responses", [Col("response_id", "INTEGER", "Response", "Câu trả lời"), Col("city", "TEXT", "City", "Thành phố"),
                            Col("spend_k", "INTEGER", "Monthly spend (thousand VND)", "Chi tiêu tháng (nghìn VND)")]),
        Table("city_share", [Col("city", "TEXT", "City", "Thành phố"), Col("population_share", "NUMERIC", "Share of all customers (sums to 1)", "Tỷ trọng trên toàn bộ khách hàng (tổng bằng 1)")]),
    ],
    make=make_965,
    context_en="You are a Data Analyst at **FoodNow** (fictional). The survey reached far more people in some cities than their "
    "share of customers, so the plain average is biased. Reweight each city's mean by its real share.",
    context_vi="Bạn là Data Analyst tại **FoodNow** (hư cấu). Khảo sát tiếp cận số người ở một số thành phố nhiều hơn hẳn tỷ trọng khách "
    "hàng của họ, nên trung bình đơn giản bị lệch. Hãy đặt lại trọng số mean của từng thành phố theo tỷ trọng thật.",
    req_en=["`simple_mean` = mean of every response.", "`stratified_mean` = Σ (city mean × population_share).",
            "`difference` = simple_mean − stratified_mean.", "Return **one row**, **2 decimals**."],
    req_vi=["`simple_mean` = mean của mọi câu trả lời.", "`stratified_mean` = Σ (mean thành phố × population_share).",
            "`difference` = simple_mean − stratified_mean.", "Trả về **một dòng**, **2 chữ số**."],
    output=[OutCol("simple_mean", "Plain sample mean", "Mean mẫu đơn giản"), OutCol("stratified_mean", "Mean reweighted by city share", "Mean đặt trọng số theo tỷ trọng thành phố"),
            OutCol("difference", "Bias of the plain mean", "Độ lệch của mean đơn giản")],
    sort_en="Single row",
    sort_vi="Một dòng",
    solution=code(_SOL_965),
    wrongs=[
        Wrong("equal_weights", "Averages the city means with equal weights", "Lấy trung bình các mean thành phố với trọng số bằng nhau",
              code(_SOL_965.replace('(m["spend_k"] * m["population_share"]).sum()', 'm["spend_k"].mean()'))),
        Wrong("sample_weights", "Weights by the number of responses (that is just the plain mean)", "Đặt trọng số theo số câu trả lời (chính là mean đơn giản)",
              code(_SOL_965.replace('(m["spend_k"] * m["population_share"]).sum()',
                                    '(m["spend_k"] * responses.groupby("city")["spend_k"].size().values).sum() / len(responses)'))),
    ],
    approach_en=["Mean per city (stratum), merge the population shares.", "Weight each stratum mean by its share of the population, not of the sample."],
    approach_vi=["Mean theo từng thành phố (tầng), merge tỷ trọng tổng thể.", "Đặt trọng số mean của mỗi tầng theo tỷ trọng trong tổng thể, không phải trong mẫu."],
    order_matters=False,
    seed=965,
)


# ================================================================ 973 one-sample t-test
def make_973(rng, test):
    rows, k = [], 1
    for city in ["Da Nang", "Hanoi", "HCMC", "Hue"][: 3 + (SIZE[test] > 0)]:
        mu = rng.uniform(27, 34)
        for v in rng.normal(mu, rng.uniform(5, 10), _n(test, 40)):
            rows.append({"delivery_id": k, "city": city, "minutes": round(float(max(v, 5)), 1)})
            k += 1
    return {"deliveries": pd.DataFrame(rows)}


_SOL_973 = """
    def solve(deliveries):
        g = deliveries.groupby("city")["minutes"].agg(n="count", mean_min="mean", sd_min="std").reset_index()
        g["t_stat"] = (g["mean_min"] - 30) / (g["sd_min"] / np.sqrt(g["n"]))
        g["breach"] = np.where(g["t_stat"] > 1.645, "yes", "no")
        g["mean_min"] = g["mean_min"].round(2)
        g["t_stat"] = g["t_stat"].round(3)
        return g[["city", "n", "mean_min", "t_stat", "breach"]].sort_values("city")
"""

P973 = Problem(
    slug="python-973-one-sample-t-test-sla",
    topic="stats-hypothesis-testing",
    title="One-Sample t-Test: Is the Average Delivery Above the 30-Minute SLA?",
    title_vi="Kiểm định t một mẫu: thời gian giao trung bình có vượt SLA 30 phút không?",
    difficulty="easy",
    tags=["t-test", "one-sample", "one-sided"],
    tables=[Table("deliveries", [Col("delivery_id", "INTEGER", "Delivery", "Đơn giao"), Col("city", "TEXT", "City", "Thành phố"),
                                 Col("minutes", "NUMERIC", "Delivery time (minutes)", "Thời gian giao (phút)")])],
    make=make_973,
    context_en="You are a Data Analyst at **ShipNow** (fictional). The contract says the average delivery must not exceed 30 minutes. "
    "A sample mean of 31 could be noise. Test H₀: μ ≤ 30 against H₁: μ > 30 for each city at α = 5%.",
    context_vi="Bạn là Data Analyst tại **ShipNow** (hư cấu). Hợp đồng quy định thời gian giao trung bình không được vượt 30 phút. Mean "
    "mẫu bằng 31 có thể chỉ là nhiễu. Kiểm định H₀: μ ≤ 30 với H₁: μ > 30 cho từng thành phố ở mức α = 5%.",
    req_en=["One row per `city` with `n` (number of deliveries) and `mean_min` (**2 decimals**).",
            "`t_stat` = (mean − 30) / (s / √n), s = sample SD (`ddof=1`); **3 decimals**.",
            "`breach` = `'yes'` if t_stat > **1.645** (one-sided 5% critical value for large n), else `'no'`."],
    req_vi=["Mỗi `city` một dòng với `n` (số đơn giao) và `mean_min` (**2 chữ số**).",
            "`t_stat` = (mean − 30) / (s / √n), s = SD mẫu (`ddof=1`); **3 chữ số**.",
            "`breach` = `'yes'` nếu t_stat > **1.645** (giá trị tới hạn một phía 5% khi n lớn), ngược lại `'no'`."],
    output=[OutCol("city", "City", "Thành phố"), OutCol("n", "Deliveries", "Số đơn giao"), OutCol("mean_min", "Mean minutes", "Số phút trung bình"),
            OutCol("t_stat", "t statistic", "Thống kê t"), OutCol("breach", "'yes' or 'no'", "'yes' hoặc 'no'")],
    sort_en="`city` A → Z",
    sort_vi="`city` A → Z",
    solution=code(_SOL_973),
    wrongs=[
        Wrong("no_sqrt_n", "Divides by s instead of the standard error s / √n", "Chia cho s thay vì sai số chuẩn s / √n",
              code(_SOL_973.replace('(g["sd_min"] / np.sqrt(g["n"]))', 'g["sd_min"]'))),
        Wrong("two_sided_crit", "Uses the two-sided critical value 1.96 for a one-sided question", "Dùng giá trị tới hạn hai phía 1.96 cho câu hỏi một phía",
              code(_SOL_973.replace("1.645", "1.96"))),
    ],
    approach_en=["Standard error = s / √n.", "The question is one-sided (above 30 only), so compare with 1.645, not 1.96."],
    approach_vi=["Sai số chuẩn = s / √n.", "Câu hỏi là một phía (chỉ quan tâm vượt 30), nên so với 1.645, không phải 1.96."],
    seed=973,
)


# ================================================================ 974 paired t-test
T_CRIT = {5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131,
          16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093}


def make_974(rng, test):
    n = int(rng.integers(8, 14)) + 2 * SIZE[test]
    before = rng.normal(250, 40, n)
    effect = float(rng.choice([0, 8, 15]))
    after = before + effect + rng.normal(0, 12, n)
    return {"store_baskets": pd.DataFrame({"store": [f"S{i + 1:02d}" for i in range(n)],
                                           "basket_before_k": before.round(1), "basket_after_k": after.round(1)})}


_SOL_974 = """
    T_CRIT = {5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131,
              16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093}


    def solve(store_baskets):
        d = store_baskets["basket_after_k"] - store_baskets["basket_before_k"]
        n = len(d)
        t = d.mean() / (d.std() / np.sqrt(n))
        crit = T_CRIT[n - 1]
        return pd.DataFrame([{
            "mean_diff": round(d.mean(), 2),
            "t_stat": round(t, 3),
            "df": n - 1,
            "critical_value": crit,
            "significant": "yes" if abs(t) > crit else "no",
        }])
"""

P974 = Problem(
    slug="python-974-paired-t-test-layout",
    topic="stats-hypothesis-testing",
    title="Paired t-Test: Did the New Store Layout Raise Basket Size?",
    title_vi="Kiểm định t cặp: bố cục cửa hàng mới có làm tăng giá trị giỏ hàng không?",
    difficulty="medium",
    tags=["paired-t-test", "before-after", "t-distribution"],
    tables=[Table("store_baskets", [Col("store", "TEXT", "Store", "Cửa hàng"),
                                    Col("basket_before_k", "NUMERIC", "Average basket before (thousand VND)", "Giỏ hàng trung bình trước (nghìn VND)"),
                                    Col("basket_after_k", "NUMERIC", "Average basket after (thousand VND)", "Giỏ hàng trung bình sau (nghìn VND)")])],
    make=make_974,
    context_en="You are a Data Analyst at **MartGo** (fictional). The same stores were measured before and after a new layout. "
    "Big stores always have bigger baskets, so compare each store **with itself**: a paired test on the differences.",
    context_vi="Bạn là Data Analyst tại **MartGo** (hư cấu). Cùng các cửa hàng được đo trước và sau khi đổi bố cục. Cửa hàng lớn luôn có "
    "giỏ hàng lớn hơn, nên hãy so mỗi cửa hàng **với chính nó**: kiểm định cặp trên các chênh lệch.",
    req_en=["d = basket_after_k − basket_before_k for each store; n = number of stores.",
            "`mean_diff` = mean of d (**2 decimals**); `t_stat` = mean(d) / (s_d / √n) with `ddof=1` (**3 decimals**); `df` = n − 1.",
            "`critical_value` = two-sided 5% t value for df: " + ", ".join(f"{k} → {v}" for k, v in T_CRIT.items()) + ".",
            "`significant` = `'yes'` if |t_stat| > critical_value, else `'no'`. Return **one row**."],
    req_vi=["d = basket_after_k − basket_before_k cho từng cửa hàng; n = số cửa hàng.",
            "`mean_diff` = mean của d (**2 chữ số**); `t_stat` = mean(d) / (s_d / √n) với `ddof=1` (**3 chữ số**); `df` = n − 1.",
            "`critical_value` = giá trị t hai phía 5% ứng với df: " + ", ".join(f"{k} → {v}" for k, v in T_CRIT.items()) + ".",
            "`significant` = `'yes'` nếu |t_stat| > critical_value, ngược lại `'no'`. Trả về **một dòng**."],
    output=[OutCol("mean_diff", "Mean of after − before", "Mean của sau − trước"), OutCol("t_stat", "Paired t", "t cặp"),
            OutCol("df", "Degrees of freedom", "Bậc tự do"), OutCol("critical_value", "5% critical value", "Giá trị tới hạn 5%"),
            OutCol("significant", "'yes' or 'no'", "'yes' hoặc 'no'")],
    sort_en="Single row",
    sort_vi="Một dòng",
    solution=code(_SOL_974),
    wrongs=[
        Wrong("unpaired", "Treats before and after as two independent groups (Welch t) instead of pairing them",
              "Coi trước và sau là hai nhóm độc lập (Welch t) thay vì ghép cặp",
              code(_SOL_974.replace("t = d.mean() / (d.std() / np.sqrt(n))",
                                    "a, b = store_baskets['basket_after_k'], store_baskets['basket_before_k']\n        t = (a.mean() - b.mean()) / np.sqrt(a.var() / n + b.var() / n)"))),
        Wrong("df_n", "Uses df = n instead of n − 1", "Dùng df = n thay vì n − 1",
              code(_SOL_974.replace("crit = T_CRIT[n - 1]", "crit = T_CRIT[n]").replace('"df": n - 1', '"df": n'))),
    ],
    approach_en=["Pairing removes the store-size differences: work on d = after − before.", "A paired t-test is a one-sample t-test of d against 0."],
    approach_vi=["Ghép cặp loại bỏ khác biệt về quy mô cửa hàng: làm việc trên d = sau − trước.", "Kiểm định t cặp chính là kiểm định t một mẫu của d so với 0."],
    order_matters=False,
    seed=974,
)


# ================================================================ 975 Bonferroni
def make_975(rng, test):
    metrics = ["aov", "add_to_cart", "bounce_rate", "checkout_rate", "conversion", "coupon_use", "pages_per_visit",
               "refund_rate", "repeat_rate", "session_length", "search_use", "time_to_buy"]
    m = 8 + 2 * SIZE[test]
    names = sorted(rng.choice(metrics, m, replace=False))
    p = []
    for _ in names:
        r = rng.random()
        p.append(round(float(rng.uniform(0.0005, 0.004) if r < 0.25 else rng.uniform(0.006, 0.05) if r < 0.6 else rng.uniform(0.06, 0.9)), 4))
    return {"tests": pd.DataFrame({"metric": names, "p_value": p})}


_SOL_975 = """
    def solve(tests):
        m = len(tests)
        out = tests.copy()
        out["significant_raw"] = np.where(out["p_value"] < 0.05, "yes", "no")
        out["significant_bonferroni"] = np.where(out["p_value"] < 0.05 / m, "yes", "no")
        return out.sort_values("p_value")
"""

P975 = Problem(
    slug="python-975-bonferroni-multiple-testing",
    topic="stats-hypothesis-testing",
    title="Multiple Testing: Bonferroni Correction for Many Metrics",
    title_vi="Kiểm định nhiều lần: hiệu chỉnh Bonferroni cho nhiều metric",
    difficulty="medium",
    tags=["multiple-testing", "bonferroni", "p-value"],
    tables=[Table("tests", [Col("metric", "TEXT", "Metric tested in the experiment", "Metric được kiểm định trong thí nghiệm"),
                            Col("p_value", "NUMERIC", "p-value of that test", "p-value của kiểm định đó")])],
    make=make_975,
    context_en="You are a Data Analyst at **ShopHub** (fictional). One experiment was checked on many metrics, and the PM highlights "
    "every p < 0.05. With many tests, some will be “significant” by chance. Apply the Bonferroni correction.",
    context_vi="Bạn là Data Analyst tại **ShopHub** (hư cấu). Một thí nghiệm được kiểm tra trên nhiều metric, và PM tô đậm mọi p < 0.05. "
    "Khi kiểm định nhiều lần, một số kết quả sẽ “có ý nghĩa” do ngẫu nhiên. Hãy áp dụng hiệu chỉnh Bonferroni.",
    req_en=["Keep `metric` and `p_value`; m = number of rows (tests).",
            "`significant_raw` = `'yes'` if p_value < 0.05.", "`significant_bonferroni` = `'yes'` if p_value < 0.05 / m."],
    req_vi=["Giữ `metric` và `p_value`; m = số dòng (số kiểm định).",
            "`significant_raw` = `'yes'` nếu p_value < 0.05.", "`significant_bonferroni` = `'yes'` nếu p_value < 0.05 / m."],
    output=[OutCol("metric", "Metric", "Metric"), OutCol("p_value", "p-value", "p-value"), OutCol("significant_raw", "p < 0.05", "p < 0.05"),
            OutCol("significant_bonferroni", "p < 0.05 / m", "p < 0.05 / m")],
    sort_en="`p_value` ascending",
    sort_vi="`p_value` tăng dần",
    solution=code(_SOL_975),
    wrongs=[
        Wrong("multiplies_alpha", "Multiplies alpha by m instead of dividing", "Nhân alpha với m thay vì chia",
              code(_SOL_975.replace("0.05 / m", "min(0.05 * m, 1)"))),
        Wrong("m_significant", "Divides by the number of raw-significant tests instead of all tests",
              "Chia cho số kiểm định có ý nghĩa thô thay vì tổng số kiểm định",
              code(_SOL_975.replace('np.where(out["p_value"] < 0.05 / m, "yes", "no")',
                                    'np.where(out["p_value"] < 0.05 / max((out["p_value"] < 0.05).sum(), 1), "yes", "no")'))),
    ],
    approach_en=["With m tests at α = 0.05, expect about 0.05 · m false positives.", "Bonferroni tests each at α / m: strict but simple."],
    approach_vi=["Với m kiểm định ở α = 0.05, dự kiến có khoảng 0.05 · m dương tính giả.", "Bonferroni kiểm định từng cái ở mức α / m: chặt nhưng đơn giản."],
    seed=975,
)


# ================================================================ 984 correlation with revenue
def make_984(rng, test):
    n = 12 + 4 * SIZE[test]
    visits = rng.normal(5000, 900, n)
    ad = rng.normal(40, 10, n)
    disc = rng.uniform(0, 20, n)
    rating = rng.normal(4.3, 0.2, n)
    signs = rng.choice([-1, 1], 4)
    w = rng.uniform(0.2, 1.0, 4)
    z = lambda x: (x - x.mean()) / x.std()  # noqa: E731
    rev = 300 + 40 * (signs[0] * w[0] * z(visits) + signs[1] * w[1] * z(ad) + signs[2] * w[2] * z(disc) + signs[3] * w[3] * 0.3 * z(rating)) + rng.normal(0, 25, n)
    return {"weekly": pd.DataFrame({"week": np.arange(1, n + 1), "revenue_m": rev.round(1), "visits": visits.round(0).astype(int),
                                    "ad_spend_m": ad.round(1), "discount_pct": disc.round(1), "avg_rating": rating.round(2)})}


_SOL_984 = """
    def solve(weekly):
        rows = []
        for col in ["visits", "ad_spend_m", "discount_pct", "avg_rating"]:
            r = weekly[col].corr(weekly["revenue_m"])
            a = abs(r)
            rows.append({"metric": col, "r": round(r, 3),
                         "strength": "strong" if a >= 0.7 else "moderate" if a >= 0.4 else "weak",
                         "_abs": a})
        out = pd.DataFrame(rows).sort_values("_abs", ascending=False)
        return out[["metric", "r", "strength"]]
"""

P984 = Problem(
    slug="python-984-correlation-ranking",
    topic="stats-correlation-regression",
    title="Which Metric Moves With Revenue? Rank Correlations by Strength",
    title_vi="Metric nào biến động cùng doanh thu? Xếp hạng tương quan theo độ mạnh",
    difficulty="easy",
    tags=["pearson", "correlation", "ranking"],
    tables=[Table("weekly", [Col("week", "INTEGER", "Week", "Tuần"), Col("revenue_m", "NUMERIC", "Revenue (million VND)", "Doanh thu (triệu VND)"),
                             Col("visits", "INTEGER", "Website visits", "Lượt truy cập website"), Col("ad_spend_m", "NUMERIC", "Ad spend (million VND)", "Chi phí quảng cáo (triệu VND)"),
                             Col("discount_pct", "NUMERIC", "Average discount (%)", "Mức giảm giá trung bình (%)"), Col("avg_rating", "NUMERIC", "Average rating", "Rating trung bình")])],
    make=make_984,
    context_en="You are a Data Analyst at **ShopHub** (fictional). Before building a model, the team wants a quick look: which weekly "
    "metric is most strongly related to revenue, in either direction?",
    context_vi="Bạn là Data Analyst tại **ShopHub** (hư cấu). Trước khi xây mô hình, team muốn xem nhanh: metric tuần nào liên quan mạnh "
    "nhất đến doanh thu, theo chiều thuận hoặc nghịch?",
    req_en=["One row per metric: `visits`, `ad_spend_m`, `discount_pct`, `avg_rating`.",
            "`r` = Pearson correlation with `revenue_m`, **3 decimals**.",
            "`strength` from |r| (unrounded): `'strong'` if ≥ 0.7, `'moderate'` if ≥ 0.4, else `'weak'`."],
    req_vi=["Mỗi metric một dòng: `visits`, `ad_spend_m`, `discount_pct`, `avg_rating`.",
            "`r` = hệ số tương quan Pearson với `revenue_m`, **3 chữ số**.",
            "`strength` theo |r| (chưa làm tròn): `'strong'` nếu ≥ 0.7, `'moderate'` nếu ≥ 0.4, ngược lại `'weak'`."],
    output=[OutCol("metric", "Metric", "Metric"), OutCol("r", "Pearson r with revenue", "Pearson r với doanh thu"), OutCol("strength", "Strength label", "Nhãn độ mạnh")],
    sort_en="|r| from strongest to weakest",
    sort_vi="|r| từ mạnh nhất đến yếu nhất",
    solution=code(_SOL_984),
    wrongs=[
        Wrong("sort_signed", "Sorts by r instead of |r|, so strong negative correlations end up last",
              "Sắp xếp theo r thay vì |r|, nên tương quan âm mạnh bị xếp cuối",
              code(_SOL_984.replace('sort_values("_abs", ascending=False)', 'sort_values("r", ascending=False)'))),
        Wrong("label_signed", "Labels strength from r, so negative correlations are always 'weak'",
              "Gắn nhãn độ mạnh theo r, nên tương quan âm luôn bị gọi là 'weak'",
              code(_SOL_984.replace("a = abs(r)", "a = r").replace('"_abs": a', '"_abs": abs(r)'))),
    ],
    approach_en=["`Series.corr` gives Pearson r.", "Strength is about |r|; the sign only tells the direction."],
    approach_vi=["`Series.corr` cho Pearson r.", "Độ mạnh xét theo |r|; dấu chỉ cho biết chiều."],
    seed=984,
)


# ================================================================ 985 R² and MAE
def make_985(rng, test):
    rows = []
    for region in ["Central", "North", "South", "West"][: 3 + (SIZE[test] > 0)]:
        a, b = rng.uniform(50, 150), rng.uniform(1, 4)
        noise = rng.uniform(5, 40)
        for x in rng.uniform(10, 60, _n(test, 12)):
            rows.append({"region": region, "budget_m": round(float(x), 1), "revenue_m": round(float(a + b * x + rng.normal(0, noise)), 1)})
    return {"campaigns": pd.DataFrame(rows)}


_SOL_985 = """
    def solve(campaigns):
        rows = []
        for region, g in campaigns.groupby("region"):
            slope, intercept = np.polyfit(g["budget_m"], g["revenue_m"], 1)
            pred = intercept + slope * g["budget_m"]
            res = g["revenue_m"] - pred
            ss_res = (res ** 2).sum()
            ss_tot = ((g["revenue_m"] - g["revenue_m"].mean()) ** 2).sum()
            rows.append({"region": region, "slope": round(slope, 3), "intercept": round(intercept, 2),
                         "r_squared": round(1 - ss_res / ss_tot, 3), "mae": round(res.abs().mean(), 2)})
        return pd.DataFrame(rows).sort_values("region")
"""

P985 = Problem(
    slug="python-985-r-squared-and-mae",
    topic="stats-correlation-regression",
    title="How Good Is the Fit? R² and MAE of a Linear Regression",
    title_vi="Mô hình khớp đến đâu? R² và MAE của hồi quy tuyến tính",
    difficulty="medium",
    tags=["linear-regression", "r-squared", "mae"],
    tables=[Table("campaigns", [Col("region", "TEXT", "Region", "Vùng"), Col("budget_m", "NUMERIC", "Campaign budget (million VND)", "Ngân sách chiến dịch (triệu VND)"),
                                Col("revenue_m", "NUMERIC", "Revenue (million VND)", "Doanh thu (triệu VND)")])],
    make=make_985,
    context_en="You are a Data Analyst at **AdNest** (fictional). A regression line exists for every region, but in some regions the "
    "points are scattered far from it. Report how much of the variation each line explains and its typical error.",
    context_vi="Bạn là Data Analyst tại **AdNest** (hư cấu). Vùng nào cũng có một đường hồi quy, nhưng ở một số vùng các điểm nằm rải xa "
    "đường đó. Hãy báo cáo mỗi đường giải thích được bao nhiêu biến động và sai số điển hình của nó.",
    req_en=["One row per `region`: fit revenue_m = intercept + slope × budget_m by least squares (`np.polyfit(x, y, 1)`).",
            "`slope` (**3 decimals**), `intercept` (**2 decimals**).",
            "`r_squared` = 1 − SS_res / SS_tot (**3 decimals**); `mae` = mean |actual − predicted| (**2 decimals**)."],
    req_vi=["Mỗi `region` một dòng: ước lượng revenue_m = intercept + slope × budget_m bằng bình phương nhỏ nhất (`np.polyfit(x, y, 1)`).",
            "`slope` (**3 chữ số**), `intercept` (**2 chữ số**).",
            "`r_squared` = 1 − SS_res / SS_tot (**3 chữ số**); `mae` = mean |thực tế − dự báo| (**2 chữ số**)."],
    output=[OutCol("region", "Region", "Vùng"), OutCol("slope", "Revenue per 1 budget", "Doanh thu trên 1 đơn vị ngân sách"), OutCol("intercept", "Intercept", "Hệ số chặn"),
            OutCol("r_squared", "Share of variance explained", "Tỷ lệ biến động được giải thích"), OutCol("mae", "Mean absolute error", "Sai số tuyệt đối trung bình")],
    sort_en="`region` A → Z",
    sort_vi="`region` A → Z",
    solution=code(_SOL_985),
    wrongs=[
        Wrong("r_not_squared", "Reports Pearson r instead of R²", "Báo cáo Pearson r thay vì R²",
              code(_SOL_985.replace('round(1 - ss_res / ss_tot, 3)', 'round(g["budget_m"].corr(g["revenue_m"]), 3)'))),
        Wrong("mse_as_mae", "Reports the mean squared error as the MAE", "Báo cáo mean squared error thay cho MAE",
              code(_SOL_985.replace('round(res.abs().mean(), 2)', 'round((res ** 2).mean(), 2)'))),
    ],
    approach_en=["`np.polyfit(x, y, 1)` returns [slope, intercept].", "R² compares the residual error with the error of always predicting the mean.",
                 "MAE is in the metric's own unit: easy to explain to the business."],
    approach_vi=["`np.polyfit(x, y, 1)` trả về [slope, intercept].", "R² so sai số phần dư với sai số khi luôn dự báo bằng mean.",
                 "MAE có cùng đơn vị với metric: dễ giải thích cho bên kinh doanh."],
    seed=985,
)


# ================================================================ 994 sample ratio mismatch
def make_994(rng, test):
    rows = []
    for i in range(4 + SIZE[test]):
        total = int(rng.integers(4000, 40000))
        skew = float(rng.choice([0.5, 0.5, 0.5, 0.507, 0.515]))
        a = int(rng.binomial(total, skew))
        rows.append({"experiment": f"EXP-{101 + i}", "users_a": a, "users_b": total - a})
    return {"experiments": pd.DataFrame(rows)}


_SOL_994 = """
    def solve(experiments):
        out = experiments.copy()
        e = (out["users_a"] + out["users_b"]) / 2
        chi2 = (out["users_a"] - e) ** 2 / e + (out["users_b"] - e) ** 2 / e
        out["share_a_pct"] = (out["users_a"] / (out["users_a"] + out["users_b"]) * 100).round(2)
        out["chi2"] = chi2.round(3)
        out["srm"] = np.where(chi2 > 3.841, "yes", "no")
        return out.sort_values("experiment")
"""

P994 = Problem(
    slug="python-994-sample-ratio-mismatch",
    topic="stats-ab-testing",
    title="Sample Ratio Mismatch: Is the 50/50 Split Broken?",
    title_vi="Sample Ratio Mismatch: phân chia 50/50 có bị lỗi không?",
    difficulty="easy",
    tags=["srm", "chi-square", "experiment-quality"],
    tables=[Table("experiments", [Col("experiment", "TEXT", "Experiment id", "Mã thí nghiệm"), Col("users_a", "INTEGER", "Users in A", "Số người dùng nhóm A"),
                                  Col("users_b", "INTEGER", "Users in B", "Số người dùng nhóm B")])],
    make=make_994,
    context_en="You are a Data Analyst at **Fluentio** (fictional). Every test is designed as a 50/50 split. If the counts are too "
    "unequal, users were lost or assigned wrongly and the result cannot be trusted. Check each experiment before reading its metrics.",
    context_vi="Bạn là Data Analyst tại **Fluentio** (hư cấu). Mọi thí nghiệm được thiết kế chia 50/50. Nếu số người dùng chênh lệch quá "
    "nhiều, người dùng đã bị mất hoặc chia sai và không thể tin kết quả. Hãy kiểm tra từng thí nghiệm trước khi đọc metric.",
    req_en=["Keep the input columns and add three.", "`share_a_pct` = users_a / (users_a + users_b) × 100, **2 decimals**.",
            "Expected count per group E = total / 2; `chi2` = Σ (O − E)² / E over the two groups, **3 decimals**.",
            "`srm` = `'yes'` if chi2 > **3.841** (5% critical value, df = 1), else `'no'`."],
    req_vi=["Giữ các cột đầu vào và thêm ba cột.", "`share_a_pct` = users_a / (users_a + users_b) × 100, **2 chữ số**.",
            "Số kỳ vọng mỗi nhóm E = tổng / 2; `chi2` = Σ (O − E)² / E trên hai nhóm, **3 chữ số**.",
            "`srm` = `'yes'` nếu chi2 > **3.841** (giá trị tới hạn 5%, df = 1), ngược lại `'no'`."],
    output=[OutCol("experiment", "Experiment", "Thí nghiệm"), OutCol("users_a", "Users A", "Người dùng A"), OutCol("users_b", "Users B", "Người dùng B"),
            OutCol("share_a_pct", "Share in A (%)", "Tỷ trọng nhóm A (%)"), OutCol("chi2", "Chi-square statistic", "Thống kê chi-square"),
            OutCol("srm", "'yes' = mismatch", "'yes' = lệch tỷ lệ")],
    sort_en="`experiment` A → Z",
    sort_vi="`experiment` A → Z",
    solution=code(_SOL_994),
    wrongs=[
        Wrong("divide_by_observed", "Divides by the observed counts instead of the expected ones", "Chia cho số quan sát thay vì số kỳ vọng",
              code(_SOL_994.replace('(out["users_a"] - e) ** 2 / e + (out["users_b"] - e) ** 2 / e',
                                    '(out["users_a"] - e) ** 2 / out["users_a"] + (out["users_b"] - e) ** 2 / out["users_b"]'))),
        Wrong("fixed_tolerance", "Flags SRM when the share is off by more than 1 point, whatever the sample size",
              "Gắn cờ SRM khi tỷ trọng lệch hơn 1 điểm phần trăm, bất kể cỡ mẫu",
              code(_SOL_994.replace('np.where(chi2 > 3.841, "yes", "no")', 'np.where((out["share_a_pct"] - 50).abs() > 1, "yes", "no")'))),
    ],
    approach_en=["SRM is a chi-square goodness-of-fit test against 50/50.", "A 0.7-point gap is noise with 4,000 users but a real problem with 40,000."],
    approach_vi=["SRM là kiểm định chi-square độ phù hợp so với 50/50.", "Chênh 0,7 điểm là nhiễu với 4.000 người dùng nhưng là lỗi thật với 40.000 người."],
    seed=994,
)


# ================================================================ 995 novelty effect
def make_995(rng, test):
    rows = []
    weeks = 3 + SIZE[test] // 2 + (SIZE[test] > 0)
    novelty = rng.random() < 0.6
    for w in range(1, weeks + 1):
        lift = (0.25 if w == 1 else 0.06) if novelty else 0.08
        for day in range(7):
            date = pd.Timestamp("2026-06-01") + pd.Timedelta(days=(w - 1) * 7 + day)
            for variant, mult in (("A", 1.0), ("B", 1 + lift)):
                users = int(rng.integers(300, 2500))
                conv = int(rng.binomial(users, min(0.04 * mult, 0.9)))
                rows.append({"date": date.strftime("%Y-%m-%d"), "week": w, "variant": variant, "users": users, "conversions": conv})
    return {"daily": pd.DataFrame(rows)}


_SOL_995 = """
    def solve(daily):
        g = daily.groupby(["week", "variant"])[["users", "conversions"]].sum()
        cr = (g["conversions"] / g["users"]).unstack("variant")
        out = pd.DataFrame({
            "week": cr.index,
            "cr_a_pct": (cr["A"] * 100).round(3).values,
            "cr_b_pct": (cr["B"] * 100).round(3).values,
            "uplift_pct": ((cr["B"] / cr["A"] - 1) * 100).round(1).values,
        })
        return out.sort_values("week")
"""

P995 = Problem(
    slug="python-995-novelty-effect-by-week",
    topic="stats-ab-testing",
    title="Novelty Effect: Does the Uplift Fade Week by Week?",
    title_vi="Novelty effect: uplift có giảm dần theo từng tuần không?",
    difficulty="medium",
    tags=["ab-testing", "novelty-effect", "uplift"],
    tables=[Table("daily", [Col("date", "DATE", "Day", "Ngày"), Col("week", "INTEGER", "Week of the test (1 = first)", "Tuần của thí nghiệm (1 = đầu tiên)"),
                            Col("variant", "TEXT", "'A' or 'B'", "'A' hoặc 'B'"), Col("users", "INTEGER", "Users that day", "Số người dùng trong ngày"),
                            Col("conversions", "INTEGER", "Conversions that day", "Số chuyển đổi trong ngày")])],
    make=make_995,
    context_en="You are a Data Analyst at **ShopHub** (fictional). The new home page won the test, but users often click a new design "
    "just because it is new. Compare the uplift week by week before rolling out.",
    context_vi="Bạn là Data Analyst tại **ShopHub** (hư cấu). Trang chủ mới thắng thí nghiệm, nhưng người dùng thường bấm vào thiết kế mới "
    "chỉ vì nó mới. Hãy so sánh uplift theo từng tuần trước khi rollout.",
    req_en=["One row per `week`.", "Pool the days first: conversion rate of a variant in a week = Σ conversions / Σ users.",
            "`cr_a_pct`, `cr_b_pct` = those rates in %, **3 decimals**.", "`uplift_pct` = (cr_B / cr_A − 1) × 100 from unrounded rates, **1 decimal**."],
    req_vi=["Mỗi `week` một dòng.", "Gộp các ngày trước: tỷ lệ chuyển đổi của một biến thể trong tuần = Σ conversions / Σ users.",
            "`cr_a_pct`, `cr_b_pct` = các tỷ lệ đó theo %, **3 chữ số**.", "`uplift_pct` = (cr_B / cr_A − 1) × 100 tính từ tỷ lệ chưa làm tròn, **1 chữ số**."],
    output=[OutCol("week", "Week", "Tuần"), OutCol("cr_a_pct", "Conversion A (%)", "Chuyển đổi A (%)"), OutCol("cr_b_pct", "Conversion B (%)", "Chuyển đổi B (%)"),
            OutCol("uplift_pct", "Relative uplift (%)", "Uplift tương đối (%)")],
    sort_en="`week` ascending",
    sort_vi="`week` tăng dần",
    solution=code(_SOL_995),
    wrongs=[
        Wrong("average_daily_rates", "Averages the daily rates instead of pooling users and conversions",
              "Lấy trung bình tỷ lệ từng ngày thay vì gộp users và conversions",
              code(_SOL_995.replace('g = daily.groupby(["week", "variant"])[["users", "conversions"]].sum()\n        cr = (g["conversions"] / g["users"]).unstack("variant")',
                                    'd = daily.assign(cr=daily["conversions"] / daily["users"])\n        cr = d.groupby(["week", "variant"])["cr"].mean().unstack("variant")'))),
        Wrong("absolute_diff", "Reports the absolute difference in points instead of the relative uplift",
              "Báo cáo chênh lệch tuyệt đối (điểm %) thay vì uplift tương đối",
              code(_SOL_995.replace('((cr["B"] / cr["A"] - 1) * 100).round(1)', '((cr["B"] - cr["A"]) * 100).round(1)'))),
    ],
    approach_en=["Sum users and conversions per week and variant, then divide: big days weigh more, as they should.",
                 "An uplift that is large in week 1 and small afterwards is a novelty effect: judge the test on the later weeks."],
    approach_vi=["Cộng users và conversions theo tuần và biến thể rồi mới chia: ngày đông người có trọng số lớn hơn, đúng như mong muốn.",
                 "Uplift lớn ở tuần 1 rồi nhỏ dần là novelty effect: hãy đánh giá thí nghiệm dựa trên các tuần sau."],
    seed=995,
)


MORE_PROBLEMS = [P914, P915, P924, P925, P934, P935, P944, P945, P954, P955, P964, P965, P973, P974, P975, P984, P985, P994, P995]
