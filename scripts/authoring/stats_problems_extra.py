# scripts/authoring/stats_problems_extra.py
"""Statistics course, problems added on 2026-11-25: the "enter the answer" exercises of the course plan
(stat-104, 202, 304, 404, 502, 503, 703, 903) turned into graded Python problems.

The python sandbox has pandas + numpy only (no scipy): distributions are computed with `math`
(comb, exp, factorial, erfc). Imported by gen_stats_course.py.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from stats_authoring import Col, OutCol, Problem, Table, Wrong, code

SIZE = {"visible": 0, "sample_2": 2, "sample_3": 1, "hidden_1": 1}


def _pick(rng: np.random.Generator, xs: list):  # noqa: ANN202
    return xs[int(rng.integers(0, len(xs)))]


# ---------------------------------------------------------------- 913 average of averages (stat-104)
def make_913(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    regions = ["North", "South", "Central"][: 2 + (SIZE[test] > 0)]
    rows = []
    for r in regions:
        for k in range(int(rng.integers(3, 6))):
            big = k == 0
            orders = int(rng.integers(900, 2500)) if big else int(rng.integers(40, 300))
            aov = int(rng.integers(90, 160)) * 1000 if big else int(rng.integers(180, 320)) * 1000
            rows.append({"region": r, "store": f"{r[:1]}{k + 1:02d}", "orders": orders, "aov": aov})
    return {"store_month": pd.DataFrame(rows)}


P913 = Problem(
    slug="python-913-average-of-averages",
    topic="stats-central-tendency",
    title="Average of Averages: Why the Simple Mean Misleads",
    title_vi="Trung bình của trung bình: vì sao trung bình đơn giản bị sai lệch",
    difficulty="hard",
    tags=["weighted-average", "aov", "simpson"],
    tables=[Table("store_month", [
        Col("region", "TEXT", "Region", "Vùng"),
        Col("store", "TEXT", "Store code", "Mã cửa hàng"),
        Col("orders", "INTEGER", "Orders this month", "Số đơn trong tháng"),
        Col("aov", "INTEGER", "Average order value of the store (VND)", "Giá trị đơn trung bình của cửa hàng (VND)"),
    ])],
    make=make_913,
    context_en="You are a Data Analyst at **MartGo**, a (fictional) convenience-store chain. The monthly report only "
    "keeps each store's AOV. A regional manager averaged those AOVs to get the region's AOV, and the number looks "
    "far too high: one flagship store sells most of the orders at a low basket size.",
    context_vi="Bạn là Data Analyst tại **MartGo**, một chuỗi cửa hàng tiện lợi (hư cấu). Báo cáo tháng chỉ lưu AOV "
    "của từng cửa hàng. Một quản lý vùng lấy trung bình các AOV đó làm AOV của vùng, và con số trông cao bất thường: "
    "một cửa hàng flagship bán phần lớn số đơn với giỏ hàng nhỏ.",
    req_en=[
        "One row per `region`.",
        "`true_aov` = total revenue / total orders of the region, where a store's revenue = `orders × aov`; round to **0 decimals**.",
        "`naive_aov` = simple mean of the stores' `aov` (the manager's number), **0 decimals**.",
        "`gap_pct` = (naive_aov − true_aov) / true_aov × 100 using the unrounded values, **2 decimals**.",
    ],
    req_vi=[
        "Mỗi `region` một dòng.",
        "`true_aov` = tổng doanh thu / tổng số đơn của vùng, trong đó doanh thu một cửa hàng = `orders × aov`; làm tròn **0 chữ số**.",
        "`naive_aov` = trung bình cộng đơn giản các `aov` của cửa hàng (con số của quản lý), **0 chữ số**.",
        "`gap_pct` = (naive_aov − true_aov) / true_aov × 100, dùng giá trị chưa làm tròn, **2 chữ số**.",
    ],
    output=[
        OutCol("region", "Region", "Vùng"),
        OutCol("true_aov", "Order-weighted AOV", "AOV có trọng số theo số đơn"),
        OutCol("naive_aov", "Mean of store AOVs", "Trung bình các AOV cửa hàng"),
        OutCol("gap_pct", "How much the naive number overstates (%)", "Con số sai lệch cao hơn bao nhiêu (%)"),
    ],
    sort_en="`region` A → Z",
    sort_vi="`region` A → Z",
    solution=code("""
        def solve(store_month):
            df = store_month.assign(revenue=store_month["orders"] * store_month["aov"])
            g = df.groupby("region")
            true_aov = g["revenue"].sum() / g["orders"].sum()
            naive = g["aov"].mean()
            out = pd.DataFrame({
                "true_aov": true_aov.round(0),
                "naive_aov": naive.round(0),
                "gap_pct": ((naive - true_aov) / true_aov * 100).round(2),
            }).reset_index()
            return out.sort_values("region")
    """),
    wrongs=[
        Wrong("revenue_weighted", "Weights each store's AOV by its revenue instead of its orders",
              "Lấy trọng số AOV theo doanh thu thay vì theo số đơn",
              code("""
                  def solve(store_month):
                      df = store_month.assign(revenue=store_month["orders"] * store_month["aov"])
                      g = df.groupby("region")
                      true_aov = (df["aov"] * df["revenue"]).groupby(df["region"]).sum() / g["revenue"].sum()
                      naive = g["aov"].mean()
                      out = pd.DataFrame({"true_aov": true_aov.round(0), "naive_aov": naive.round(0),
                                          "gap_pct": ((naive - true_aov) / true_aov * 100).round(2)}).reset_index()
                      return out.sort_values("region")
              """)),
        Wrong("gap_on_rounded", "Divides the gap by the naive AOV instead of the true AOV",
              "Chia chênh lệch cho AOV sai thay vì AOV đúng",
              code("""
                  def solve(store_month):
                      df = store_month.assign(revenue=store_month["orders"] * store_month["aov"])
                      g = df.groupby("region")
                      true_aov = g["revenue"].sum() / g["orders"].sum()
                      naive = g["aov"].mean()
                      out = pd.DataFrame({"true_aov": true_aov.round(0), "naive_aov": naive.round(0),
                                          "gap_pct": ((naive - true_aov) / naive * 100).round(2)}).reset_index()
                      return out.sort_values("region")
              """)),
    ],
    approach_en=[
        "Rebuild each store's revenue: `orders × aov`.",
        "Region AOV = sum of revenue / sum of orders: every order counts once, so big stores weigh more.",
        "The mean of store AOVs gives every store the same weight, whatever its size: that is the manager's mistake.",
        "Compute the gap from the unrounded values, then round each column.",
    ],
    approach_vi=[
        "Dựng lại doanh thu từng cửa hàng: `orders × aov`.",
        "AOV vùng = tổng doanh thu / tổng số đơn: mỗi đơn được tính một lần, nên cửa hàng lớn có trọng số lớn hơn.",
        "Trung bình các AOV cửa hàng cho mọi cửa hàng cùng trọng số dù lớn hay nhỏ: đó là lỗi của quản lý.",
        "Tính chênh lệch từ giá trị chưa làm tròn, rồi làm tròn từng cột.",
    ],
    seed=913,
)


# ---------------------------------------------------------------- 923 quartiles, IQR and fences (stat-202)
def make_923(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    cities = ["Hanoi", "HCMC", "Da Nang"][: 2 + (SIZE[test] > 0)]
    rows, k = [], 1
    for c in cities:
        n = int(rng.integers(9, 16)) + 3 * SIZE[test]
        base = float(rng.uniform(22, 40))
        vals = list(np.round(rng.normal(base, 6, n)).astype(int))
        vals += [int(base + rng.integers(35, 70))] * int(rng.integers(1, 3))  # a few very late parcels
        if rng.random() < 0.5:
            vals.append(max(1, int(base - rng.integers(25, 30))))
        for v in vals:
            rows.append({"parcel_id": k, "city": c, "minutes": int(max(v, 1))})
            k += 1
    return {"deliveries": pd.DataFrame(rows)}


P923 = Problem(
    slug="python-923-quartiles-iqr-fences",
    topic="stats-dispersion-outliers",
    title="Quartiles, IQR and Tukey Fences by City",
    title_vi="Tứ phân vị, IQR và hàng rào Tukey theo thành phố",
    difficulty="medium",
    tags=["quartile", "iqr", "outlier"],
    tables=[Table("deliveries", [
        Col("parcel_id", "INTEGER", "Parcel", "Mã kiện"),
        Col("city", "TEXT", "City", "Thành phố"),
        Col("minutes", "INTEGER", "Delivery time in minutes", "Thời gian giao (phút)"),
    ])],
    make=make_923,
    context_en="You are a Data Analyst at **ZipRide**, a (fictional) same-day delivery service. Before building an "
    "outlier alert, the ops lead wants the box-plot numbers of each city written down.",
    context_vi="Bạn là Data Analyst tại **ZipRide**, một dịch vụ giao hàng trong ngày (hư cấu). Trước khi làm cảnh báo "
    "outlier, trưởng vận hành muốn ghi lại các con số của box plot ở từng thành phố.",
    req_en=[
        "One row per `city`.",
        "`q1`, `q3` = 25th and 75th percentiles of `minutes` with pandas' default (linear) method, **2 decimals**.",
        "`iqr` = q3 − q1; `lower_fence` = q1 − 1.5 × iqr; `upper_fence` = q3 + 1.5 × iqr (all **2 decimals**, from unrounded values).",
        "`outliers` = number of parcels strictly below the lower fence or strictly above the upper fence.",
    ],
    req_vi=[
        "Mỗi `city` một dòng.",
        "`q1`, `q3` = phân vị 25 và 75 của `minutes` theo cách mặc định của pandas (linear), **2 chữ số**.",
        "`iqr` = q3 − q1; `lower_fence` = q1 − 1.5 × iqr; `upper_fence` = q3 + 1.5 × iqr (đều **2 chữ số**, tính từ giá trị chưa làm tròn).",
        "`outliers` = số kiện nhỏ hơn hẳn hàng rào dưới hoặc lớn hơn hẳn hàng rào trên.",
    ],
    output=[
        OutCol("city", "City", "Thành phố"), OutCol("q1", "25th percentile", "Phân vị 25"), OutCol("q3", "75th percentile", "Phân vị 75"),
        OutCol("iqr", "Interquartile range", "Khoảng tứ phân vị"), OutCol("lower_fence", "Q1 − 1.5 IQR", "Q1 − 1.5 IQR"),
        OutCol("upper_fence", "Q3 + 1.5 IQR", "Q3 + 1.5 IQR"), OutCol("outliers", "Parcels outside the fences", "Số kiện nằm ngoài hàng rào"),
    ],
    sort_en="`city` A → Z",
    sort_vi="`city` A → Z",
    solution=code("""
        def solve(deliveries):
            rows = []
            for city, s in deliveries.groupby("city")["minutes"]:
                q1, q3 = s.quantile(0.25), s.quantile(0.75)
                iqr = q3 - q1
                lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
                rows.append({"city": city, "q1": round(q1, 2), "q3": round(q3, 2), "iqr": round(iqr, 2),
                             "lower_fence": round(lo, 2), "upper_fence": round(hi, 2),
                             "outliers": int(((s < lo) | (s > hi)).sum())})
            return pd.DataFrame(rows).sort_values("city")
    """),
    wrongs=[
        Wrong("three_iqr", "Uses 3 × IQR (the 'extreme outlier' fence) instead of 1.5 × IQR",
              "Dùng 3 × IQR (hàng rào outlier cực đoan) thay vì 1.5 × IQR",
              code("""
                  def solve(deliveries):
                      rows = []
                      for city, s in deliveries.groupby("city")["minutes"]:
                          q1, q3 = s.quantile(0.25), s.quantile(0.75)
                          iqr = q3 - q1
                          lo, hi = q1 - 3 * iqr, q3 + 3 * iqr
                          rows.append({"city": city, "q1": round(q1, 2), "q3": round(q3, 2), "iqr": round(iqr, 2),
                                       "lower_fence": round(lo, 2), "upper_fence": round(hi, 2),
                                       "outliers": int(((s < lo) | (s > hi)).sum())})
                      return pd.DataFrame(rows).sort_values("city")
              """)),
        Wrong("lower_interpolation", "Takes quartiles with interpolation='lower' (an actual data value) instead of the default",
              "Lấy tứ phân vị với interpolation='lower' (một giá trị có trong dữ liệu) thay vì mặc định",
              code("""
                  def solve(deliveries):
                      rows = []
                      for city, s in deliveries.groupby("city")["minutes"]:
                          q1, q3 = s.quantile(0.25, interpolation="lower"), s.quantile(0.75, interpolation="lower")
                          iqr = q3 - q1
                          lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
                          rows.append({"city": city, "q1": round(q1, 2), "q3": round(q3, 2), "iqr": round(iqr, 2),
                                       "lower_fence": round(lo, 2), "upper_fence": round(hi, 2),
                                       "outliers": int(((s < lo) | (s > hi)).sum())})
                      return pd.DataFrame(rows).sort_values("city")
              """)),
    ],
    approach_en=["Loop over the city groups (or use `groupby().quantile`).", "`Series.quantile(0.25)` / `(0.75)` give Q1 and Q3.",
                 "Fences = Q1 − 1.5 IQR and Q3 + 1.5 IQR; compare with strict `<` / `>`.", "Round only when you write the row."],
    approach_vi=["Duyệt từng nhóm thành phố (hoặc dùng `groupby().quantile`).", "`Series.quantile(0.25)` / `(0.75)` cho Q1 và Q3.",
                 "Hàng rào = Q1 − 1.5 IQR và Q3 + 1.5 IQR; so sánh bằng `<` / `>` chặt.", "Chỉ làm tròn khi ghi dòng kết quả."],
    seed=923,
)


# ---------------------------------------------------------------- 933 normal approximation of late deliveries (stat-304)
def make_933(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    zones = ["Zone A", "Zone B", "Zone C", "Zone D"][: 3 + (SIZE[test] > 0)]
    rows, sla, k = [], [], 1
    for z in zones:
        mu, sd = float(rng.uniform(25, 45)), float(rng.uniform(4, 9))
        for v in rng.normal(mu, sd, int(rng.integers(25, 45))):
            rows.append({"order_id": k, "zone": z, "minutes": round(float(v), 1)})
            k += 1
        sla.append({"zone": z, "promise_min": int(round(mu + sd * float(_pick(rng, [0.5, 1, 1.5, 2]))))})
    return {"deliveries": pd.DataFrame(rows), "sla": pd.DataFrame(sla)}


P933 = Problem(
    slug="python-933-normal-late-rate",
    topic="stats-distributions",
    title="Estimate the Late-Delivery Rate with the Normal Distribution",
    title_vi="Ước lượng tỷ lệ giao trễ bằng phân phối chuẩn",
    difficulty="hard",
    tags=["normal-distribution", "z-score", "empirical-rule"],
    tables=[
        Table("deliveries", [Col("order_id", "INTEGER", "Order", "Đơn"), Col("zone", "TEXT", "Delivery zone", "Khu vực giao"),
                             Col("minutes", "NUMERIC", "Delivery time (minutes)", "Thời gian giao (phút)")]),
        Table("sla", [Col("zone", "TEXT", "Delivery zone", "Khu vực giao"), Col("promise_min", "INTEGER", "Promised delivery time (minutes)", "Thời gian giao cam kết (phút)")]),
    ],
    make=make_933,
    context_en="You are a Data Analyst at **ZipRide**. Marketing wants to print a delivery promise per zone and asks: "
    "if delivery times are roughly normal, what share of orders would arrive later than the promise? Compare that "
    "estimate with what really happened.",
    context_vi="Bạn là Data Analyst tại **ZipRide**. Marketing muốn in cam kết thời gian giao cho từng khu vực và hỏi: nếu "
    "thời gian giao xấp xỉ phân phối chuẩn, bao nhiêu % đơn sẽ đến trễ hơn cam kết? Hãy so ước lượng đó với thực tế.",
    req_en=[
        "One row per zone of `sla`.",
        "`mean_min` and `sd_min` = mean and **sample** standard deviation (`ddof=1`) of `minutes`, **2 decimals**.",
        "`z` = (promise_min − mean) / sd, **2 decimals**.",
        "`est_late_pct` = P(X > promise) under a normal distribution × 100 = `50 × math.erfc(z / sqrt(2))`, **2 decimals** (from the unrounded z).",
        "`actual_late_pct` = % of orders with `minutes > promise_min`, **2 decimals**.",
    ],
    req_vi=[
        "Mỗi khu vực trong `sla` một dòng.",
        "`mean_min` và `sd_min` = trung bình và độ lệch chuẩn **mẫu** (`ddof=1`) của `minutes`, **2 chữ số**.",
        "`z` = (promise_min − mean) / sd, **2 chữ số**.",
        "`est_late_pct` = P(X > cam kết) theo phân phối chuẩn × 100 = `50 × math.erfc(z / sqrt(2))`, **2 chữ số** (từ z chưa làm tròn).",
        "`actual_late_pct` = % đơn có `minutes > promise_min`, **2 chữ số**.",
    ],
    output=[
        OutCol("zone", "Zone", "Khu vực"), OutCol("mean_min", "Mean minutes", "Số phút trung bình"), OutCol("sd_min", "Sample SD", "Độ lệch chuẩn mẫu"),
        OutCol("z", "z-score of the promise", "z-score của cam kết"), OutCol("est_late_pct", "Normal estimate of late orders (%)", "Ước lượng % đơn trễ theo phân phối chuẩn"),
        OutCol("actual_late_pct", "Observed late orders (%)", "% đơn trễ thực tế"),
    ],
    sort_en="`zone` A → Z",
    sort_vi="`zone` A → Z",
    solution=code("""
        import math


        def solve(deliveries, sla):
            rows = []
            for _, r in sla.iterrows():
                s = deliveries.loc[deliveries["zone"] == r["zone"], "minutes"]
                mean, sd = s.mean(), s.std(ddof=1)
                z = (r["promise_min"] - mean) / sd
                rows.append({"zone": r["zone"], "mean_min": round(mean, 2), "sd_min": round(sd, 2), "z": round(z, 2),
                             "est_late_pct": round(50 * math.erfc(z / math.sqrt(2)), 2),
                             "actual_late_pct": round((s > r["promise_min"]).mean() * 100, 2)})
            return pd.DataFrame(rows).sort_values("zone")
    """),
    wrongs=[
        Wrong("on_time_share", "Returns P(X < promise), the on-time share, instead of the late share",
              "Trả về P(X < cam kết), tức tỷ lệ đúng hạn, thay vì tỷ lệ trễ",
              code("""
                  import math


                  def solve(deliveries, sla):
                      rows = []
                      for _, r in sla.iterrows():
                          s = deliveries.loc[deliveries["zone"] == r["zone"], "minutes"]
                          mean, sd = s.mean(), s.std(ddof=1)
                          z = (r["promise_min"] - mean) / sd
                          rows.append({"zone": r["zone"], "mean_min": round(mean, 2), "sd_min": round(sd, 2), "z": round(z, 2),
                                       "est_late_pct": round(100 - 50 * math.erfc(z / math.sqrt(2)), 2),
                                       "actual_late_pct": round((s > r["promise_min"]).mean() * 100, 2)})
                      return pd.DataFrame(rows).sort_values("zone")
              """)),
        Wrong("population_sd", "Uses the population SD (`ddof=0`, NumPy's default)", "Dùng độ lệch chuẩn tổng thể (`ddof=0`, mặc định của NumPy)",
              code("""
                  import math


                  def solve(deliveries, sla):
                      rows = []
                      for _, r in sla.iterrows():
                          s = deliveries.loc[deliveries["zone"] == r["zone"], "minutes"]
                          mean, sd = s.mean(), s.std(ddof=0)
                          z = (r["promise_min"] - mean) / sd
                          rows.append({"zone": r["zone"], "mean_min": round(mean, 2), "sd_min": round(sd, 2), "z": round(z, 2),
                                       "est_late_pct": round(50 * math.erfc(z / math.sqrt(2)), 2),
                                       "actual_late_pct": round((s > r["promise_min"]).mean() * 100, 2)})
                      return pd.DataFrame(rows).sort_values("zone")
              """)),
    ],
    approach_en=["For each zone, take its delivery times.", "Standardise the promise: z = (promise − mean) / sd.",
                 "The upper-tail probability of a standard normal is 0.5 × erfc(z / √2); `math.erfc` is in the standard library.",
                 "Check the estimate against the observed share: z ≈ 1 → about 16% late, z ≈ 2 → about 2.5% (rule 68-95-99.7)."],
    approach_vi=["Với mỗi khu vực, lấy thời gian giao của khu vực đó.", "Chuẩn hóa cam kết: z = (cam kết − trung bình) / sd.",
                 "Xác suất phần đuôi phải của phân phối chuẩn tắc là 0.5 × erfc(z / √2); `math.erfc` có sẵn trong thư viện chuẩn.",
                 "So ước lượng với tỷ lệ thực tế: z ≈ 1 → khoảng 16% trễ, z ≈ 2 → khoảng 2.5% (quy tắc 68-95-99.7)."],
    seed=933,
)


# ---------------------------------------------------------------- 943 Bayes: precision of a fraud alert (stat-404)
def make_943(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    models = ["RuleSet v1", "RuleSet v2", "ML Basic", "ML Pro", "Vendor X"][: 3 + SIZE[test]]
    rows = [{"model": m, "fraud_rate": float(_pick(rng, [0.001, 0.002, 0.005, 0.01, 0.02])),
             "sensitivity": float(_pick(rng, [0.80, 0.85, 0.90, 0.95, 0.99])),
             "false_positive_rate": float(_pick(rng, [0.005, 0.01, 0.02, 0.05]))} for m in models]
    return {"alert_models": pd.DataFrame(rows)}


P943 = Problem(
    slug="python-943-bayes-fraud-alert",
    topic="stats-probability",
    title="Bayes: How Often Is a Fraud Alert Right?",
    title_vi="Bayes: cảnh báo gian lận đúng bao nhiêu phần trăm?",
    difficulty="hard",
    tags=["bayes", "conditional-probability", "base-rate"],
    tables=[Table("alert_models", [
        Col("model", "TEXT", "Fraud-detection model", "Mô hình phát hiện gian lận"),
        Col("fraud_rate", "NUMERIC", "Share of transactions that are fraud (base rate)", "Tỷ lệ giao dịch gian lận (base rate)"),
        Col("sensitivity", "NUMERIC", "P(alert | fraud)", "P(cảnh báo | gian lận)"),
        Col("false_positive_rate", "NUMERIC", "P(alert | not fraud)", "P(cảnh báo | không gian lận)"),
    ])],
    make=make_943,
    context_en="You are a Data Analyst at **PayLink**, a (fictional) e-wallet. Vendors advertise '99% accurate' fraud "
    "models. The risk team must know how many alerts their agents will review, and how many of those are real fraud.",
    context_vi="Bạn là Data Analyst tại **PayLink**, một ví điện tử (hư cấu). Các nhà cung cấp quảng cáo mô hình chống gian lận "
    "'chính xác 99%'. Team rủi ro cần biết nhân viên sẽ phải duyệt bao nhiêu cảnh báo, và bao nhiêu trong số đó là gian lận thật.",
    req_en=[
        "One row per model.",
        "`alert_rate_pct` = P(alert) × 100 = (sensitivity × fraud_rate + false_positive_rate × (1 − fraud_rate)) × 100, **3 decimals**.",
        "`precision_pct` = P(fraud | alert) × 100 by Bayes' rule = sensitivity × fraud_rate / P(alert) × 100, **2 decimals**.",
        "`alerts_per_10k` = expected alerts per 10,000 transactions, **1 decimal**.",
    ],
    req_vi=[
        "Mỗi mô hình một dòng.",
        "`alert_rate_pct` = P(cảnh báo) × 100 = (sensitivity × fraud_rate + false_positive_rate × (1 − fraud_rate)) × 100, **3 chữ số**.",
        "`precision_pct` = P(gian lận | cảnh báo) × 100 theo định lý Bayes = sensitivity × fraud_rate / P(cảnh báo) × 100, **2 chữ số**.",
        "`alerts_per_10k` = số cảnh báo kỳ vọng trên 10.000 giao dịch, **1 chữ số**.",
    ],
    output=[
        OutCol("model", "Model", "Mô hình"), OutCol("alert_rate_pct", "Share of transactions flagged (%)", "% giao dịch bị cảnh báo"),
        OutCol("precision_pct", "Share of alerts that are real fraud (%)", "% cảnh báo là gian lận thật"),
        OutCol("alerts_per_10k", "Alerts per 10,000 transactions", "Số cảnh báo trên 10.000 giao dịch"),
    ],
    sort_en="`precision_pct` high → low, then `model` A → Z",
    sort_vi="`precision_pct` cao → thấp, rồi `model` A → Z",
    solution=code("""
        def solve(alert_models):
            df = alert_models.copy()
            p_alert = df["sensitivity"] * df["fraud_rate"] + df["false_positive_rate"] * (1 - df["fraud_rate"])
            out = pd.DataFrame({
                "model": df["model"],
                "alert_rate_pct": (p_alert * 100).round(3),
                "precision_pct": (df["sensitivity"] * df["fraud_rate"] / p_alert * 100).round(2),
                "alerts_per_10k": (p_alert * 10000).round(1),
            })
            return out.sort_values(["precision_pct", "model"], ascending=[False, True])
    """),
    wrongs=[
        Wrong("base_rate_neglect", "Reports the sensitivity as the precision (ignores the base rate)",
              "Báo cáo sensitivity như là precision (bỏ qua base rate)",
              code("""
                  def solve(alert_models):
                      df = alert_models.copy()
                      p_alert = df["sensitivity"] * df["fraud_rate"] + df["false_positive_rate"] * (1 - df["fraud_rate"])
                      out = pd.DataFrame({"model": df["model"], "alert_rate_pct": (p_alert * 100).round(3),
                                          "precision_pct": (df["sensitivity"] * 100).round(2), "alerts_per_10k": (p_alert * 10000).round(1)})
                      return out.sort_values(["precision_pct", "model"], ascending=[False, True])
              """)),
        Wrong("missing_complement", "P(alert) uses false_positive_rate × fraud_rate instead of × (1 − fraud_rate)",
              "P(cảnh báo) dùng false_positive_rate × fraud_rate thay vì × (1 − fraud_rate)",
              code("""
                  def solve(alert_models):
                      df = alert_models.copy()
                      p_alert = df["sensitivity"] * df["fraud_rate"] + df["false_positive_rate"] * df["fraud_rate"]
                      out = pd.DataFrame({"model": df["model"], "alert_rate_pct": (p_alert * 100).round(3),
                                          "precision_pct": (df["sensitivity"] * df["fraud_rate"] / p_alert * 100).round(2),
                                          "alerts_per_10k": (p_alert * 10000).round(1)})
                      return out.sort_values(["precision_pct", "model"], ascending=[False, True])
              """)),
    ],
    approach_en=["P(alert) adds the true alerts (fraud and flagged) and the false alerts (not fraud but flagged).",
                 "Bayes: P(fraud | alert) = P(alert | fraud) × P(fraud) / P(alert).",
                 "With a rare event, most alerts are false even for a very sensitive model: that is the base-rate effect."],
    approach_vi=["P(cảnh báo) cộng cảnh báo đúng (gian lận và bị bắt) với cảnh báo sai (không gian lận nhưng bị bắt).",
                 "Bayes: P(gian lận | cảnh báo) = P(cảnh báo | gian lận) × P(gian lận) / P(cảnh báo).",
                 "Với sự kiện hiếm, phần lớn cảnh báo là sai kể cả khi mô hình rất nhạy: đó là hiệu ứng base rate."],
    seed=943,
)


# ---------------------------------------------------------------- 952 binomial (stat-502)
def make_952(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    names = ["Livestream", "Flash sale", "Retargeting", "Newsletter", "KOL post"][: 3 + SIZE[test]]
    rows = [{"campaign": c, "visits": int(_pick(rng, [10, 15, 20, 25, 30])), "conv_rate": float(_pick(rng, [0.05, 0.08, 0.1, 0.12, 0.15, 0.2])),
             "target": int(rng.integers(2, 5))} for c in names]
    return {"campaigns": pd.DataFrame(rows)}


P952 = Problem(
    slug="python-952-binomial-at-least-k",
    topic="stats-random-variables",
    title="Binomial: Probability of Hitting the Conversion Target",
    title_vi="Binomial: xác suất đạt chỉ tiêu chuyển đổi",
    difficulty="medium",
    tags=["binomial", "probability", "math-comb"],
    tables=[Table("campaigns", [
        Col("campaign", "TEXT", "Campaign", "Chiến dịch"), Col("visits", "INTEGER", "Visitors sent to the page (n)", "Số lượt truy cập được đưa về trang (n)"),
        Col("conv_rate", "NUMERIC", "Conversion probability of one visitor (p)", "Xác suất chuyển đổi của một lượt (p)"),
        Col("target", "INTEGER", "Minimum conversions the team needs (k)", "Số chuyển đổi tối thiểu team cần (k)"),
    ])],
    make=make_952,
    context_en="You are a Data Analyst at **ShopNest** (fictional). Each campaign sends a small number of visitors to a "
    "premium product page. The growth lead asks, for each campaign: how likely is it that at least `target` "
    "visitors buy, if each visitor converts independently with probability `conv_rate`?",
    context_vi="Bạn là Data Analyst tại **ShopNest** (hư cấu). Mỗi chiến dịch đưa một số ít lượt truy cập về trang sản phẩm "
    "cao cấp. Growth lead hỏi với từng chiến dịch: khả năng có ít nhất `target` người mua là bao nhiêu, nếu mỗi lượt "
    "chuyển đổi độc lập với xác suất `conv_rate`?",
    req_en=[
        "Number of conversions X ~ Binomial(n = visits, p = conv_rate).",
        "`expected_conversions` = n × p, **2 decimals**.",
        "`p_at_least_target` = P(X ≥ target) = 1 − Σ_{i < target} C(n, i) p^i (1 − p)^(n − i), **4 decimals**. Use `math.comb`.",
    ],
    req_vi=[
        "Số chuyển đổi X ~ Binomial(n = visits, p = conv_rate).",
        "`expected_conversions` = n × p, **2 chữ số**.",
        "`p_at_least_target` = P(X ≥ target) = 1 − Σ_{i < target} C(n, i) p^i (1 − p)^(n − i), **4 chữ số**. Dùng `math.comb`.",
    ],
    output=[OutCol("campaign", "Campaign", "Chiến dịch"), OutCol("expected_conversions", "n × p", "n × p"),
            OutCol("p_at_least_target", "P(X ≥ target)", "P(X ≥ target)")],
    sort_en="`p_at_least_target` high → low, then `campaign` A → Z",
    sort_vi="`p_at_least_target` cao → thấp, rồi `campaign` A → Z",
    solution=code("""
        import math


        def solve(campaigns):
            rows = []
            for _, r in campaigns.iterrows():
                n, p, k = int(r["visits"]), float(r["conv_rate"]), int(r["target"])
                below = sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k))
                rows.append({"campaign": r["campaign"], "expected_conversions": round(n * p, 2), "p_at_least_target": round(1 - below, 4)})
            return pd.DataFrame(rows).sort_values(["p_at_least_target", "campaign"], ascending=[False, True])
    """),
    wrongs=[
        Wrong("exactly_k", "Computes P(X = target) instead of P(X ≥ target)", "Tính P(X = target) thay vì P(X ≥ target)",
              code("""
                  import math


                  def solve(campaigns):
                      rows = []
                      for _, r in campaigns.iterrows():
                          n, p, k = int(r["visits"]), float(r["conv_rate"]), int(r["target"])
                          rows.append({"campaign": r["campaign"], "expected_conversions": round(n * p, 2),
                                       "p_at_least_target": round(math.comb(n, k) * p ** k * (1 - p) ** (n - k), 4)})
                      return pd.DataFrame(rows).sort_values(["p_at_least_target", "campaign"], ascending=[False, True])
              """)),
        Wrong("strictly_more", "Off by one: computes P(X > target) (sums i ≤ target)", "Lệch một: tính P(X > target) (cộng i ≤ target)",
              code("""
                  import math


                  def solve(campaigns):
                      rows = []
                      for _, r in campaigns.iterrows():
                          n, p, k = int(r["visits"]), float(r["conv_rate"]), int(r["target"])
                          below = sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))
                          rows.append({"campaign": r["campaign"], "expected_conversions": round(n * p, 2), "p_at_least_target": round(1 - below, 4)})
                      return pd.DataFrame(rows).sort_values(["p_at_least_target", "campaign"], ascending=[False, True])
              """)),
    ],
    approach_en=["P(X ≥ k) is easiest through the complement: 1 − P(X ≤ k − 1).", "`range(k)` gives 0 … k − 1.",
                 "`math.comb(n, i)` is the number of ways to choose which i visitors convert."],
    approach_vi=["P(X ≥ k) dễ tính nhất qua phần bù: 1 − P(X ≤ k − 1).", "`range(k)` cho 0 … k − 1.",
                 "`math.comb(n, i)` là số cách chọn i lượt chuyển đổi."],
    seed=952,
)


# ---------------------------------------------------------------- 953 Poisson (stat-503)
def make_953(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    stores = ["Kitchen 1", "Kitchen 2", "Kitchen 3", "Kitchen 4", "Kitchen 5"][: 3 + SIZE[test]]
    rows = []
    for s in stores:
        lam = round(float(rng.uniform(4, 14)), 1)
        rows.append({"kitchen": s, "avg_orders_per_hour": lam, "capacity_per_hour": int(round(lam + rng.integers(-1, 5)))})
    return {"kitchens": pd.DataFrame(rows)}


P953 = Problem(
    slug="python-953-poisson-over-capacity",
    topic="stats-random-variables",
    title="Poisson: How Often Does a Kitchen Get More Orders Than It Can Cook?",
    title_vi="Poisson: bếp bị quá tải thường xuyên đến mức nào?",
    difficulty="medium",
    tags=["poisson", "probability", "capacity"],
    tables=[Table("kitchens", [
        Col("kitchen", "TEXT", "Cloud kitchen", "Bếp"), Col("avg_orders_per_hour", "NUMERIC", "Average orders per hour (λ)", "Số đơn trung bình mỗi giờ (λ)"),
        Col("capacity_per_hour", "INTEGER", "Orders the kitchen can cook in an hour", "Số đơn bếp nấu được trong một giờ"),
    ])],
    make=make_953,
    context_en="You are a Data Analyst at **FoodRun** (fictional). Orders arrive at random, so the number per hour "
    "follows a Poisson distribution. Operations wants to know how often each cloud kitchen is overloaded.",
    context_vi="Bạn là Data Analyst tại **FoodRun** (hư cấu). Đơn đến ngẫu nhiên nên số đơn mỗi giờ theo phân phối Poisson. "
    "Team vận hành muốn biết mỗi bếp bị quá tải thường xuyên đến mức nào.",
    req_en=[
        "Orders per hour X ~ Poisson(λ = avg_orders_per_hour).",
        "`p_overload` = P(X > capacity) = 1 − Σ_{i = 0}^{capacity} e^(−λ) λ^i / i!, **4 decimals**.",
        "`overloaded_hours_per_week` = p_overload × 84 (12 opening hours × 7 days), **1 decimal** (from the unrounded probability).",
    ],
    req_vi=[
        "Số đơn mỗi giờ X ~ Poisson(λ = avg_orders_per_hour).",
        "`p_overload` = P(X > capacity) = 1 − Σ_{i = 0}^{capacity} e^(−λ) λ^i / i!, **4 chữ số**.",
        "`overloaded_hours_per_week` = p_overload × 84 (12 giờ mở cửa × 7 ngày), **1 chữ số** (từ xác suất chưa làm tròn).",
    ],
    output=[OutCol("kitchen", "Kitchen", "Bếp"), OutCol("p_overload", "P(orders > capacity) in an hour", "P(số đơn > năng lực) trong một giờ"),
            OutCol("overloaded_hours_per_week", "Expected overloaded hours per week", "Số giờ quá tải kỳ vọng mỗi tuần")],
    sort_en="`p_overload` high → low, then `kitchen` A → Z",
    sort_vi="`p_overload` cao → thấp, rồi `kitchen` A → Z",
    solution=code("""
        import math


        def solve(kitchens):
            rows = []
            for _, r in kitchens.iterrows():
                lam, c = float(r["avg_orders_per_hour"]), int(r["capacity_per_hour"])
                p = 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(c + 1))
                rows.append({"kitchen": r["kitchen"], "p_overload": round(p, 4), "overloaded_hours_per_week": round(p * 84, 1)})
            return pd.DataFrame(rows).sort_values(["p_overload", "kitchen"], ascending=[False, True])
    """),
    wrongs=[
        Wrong("at_least_capacity", "Computes P(X ≥ capacity): a kitchen that receives exactly its capacity is not overloaded",
              "Tính P(X ≥ capacity): bếp nhận đúng bằng năng lực thì chưa quá tải",
              code("""
                  import math


                  def solve(kitchens):
                      rows = []
                      for _, r in kitchens.iterrows():
                          lam, c = float(r["avg_orders_per_hour"]), int(r["capacity_per_hour"])
                          p = 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(c))
                          rows.append({"kitchen": r["kitchen"], "p_overload": round(p, 4), "overloaded_hours_per_week": round(p * 84, 1)})
                      return pd.DataFrame(rows).sort_values(["p_overload", "kitchen"], ascending=[False, True])
              """)),
        Wrong("hours_per_day", "Multiplies by 12 (one day) instead of 84 hours per week", "Nhân với 12 (một ngày) thay vì 84 giờ mỗi tuần",
              code("""
                  import math


                  def solve(kitchens):
                      rows = []
                      for _, r in kitchens.iterrows():
                          lam, c = float(r["avg_orders_per_hour"]), int(r["capacity_per_hour"])
                          p = 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(c + 1))
                          rows.append({"kitchen": r["kitchen"], "p_overload": round(p, 4), "overloaded_hours_per_week": round(p * 12, 1)})
                      return pd.DataFrame(rows).sort_values(["p_overload", "kitchen"], ascending=[False, True])
              """)),
    ],
    approach_en=["Overload means more orders than capacity: P(X > c) = 1 − P(X ≤ c).", "`range(c + 1)` includes c itself.",
                 "Multiply the hourly probability by the number of opening hours to get an expected count."],
    approach_vi=["Quá tải nghĩa là nhiều đơn hơn năng lực: P(X > c) = 1 − P(X ≤ c).", "`range(c + 1)` bao gồm cả c.",
                 "Nhân xác suất mỗi giờ với số giờ mở cửa để ra số lần kỳ vọng."],
    seed=953,
)


# ---------------------------------------------------------------- 972 chi-square independence (stat-703)
CRITICAL = {1: 3.841, 2: 5.991, 3: 7.815, 4: 9.488, 5: 11.070, 6: 12.592, 8: 15.507, 9: 16.919}


def make_972(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    channels = ["App", "Web", "Store"][: 2 + (SIZE[test] > 0)]
    methods = ["Wallet", "Card", "COD"]
    linked = rng.random() < 0.6
    rows, k = [], 1
    for ch in channels:
        w = np.array([1.0, 1.0, 1.0])
        if linked:
            w[channels.index(ch) % 3] += 1.6
        w = w / w.sum()
        for m in rng.choice(methods, size=int(rng.integers(40, 80)), p=w):
            rows.append({"order_id": k, "channel": ch, "payment": str(m)})
            k += 1
    return {"orders": pd.DataFrame(rows)}


P972 = Problem(
    slug="python-972-chi-square-channel-payment",
    topic="stats-hypothesis-testing",
    title="Chi-square: Are Channel and Payment Method Related?",
    title_vi="Chi-square: kênh và phương thức thanh toán có liên quan không?",
    difficulty="medium",
    tags=["chi-square", "contingency-table", "independence"],
    tables=[Table("orders", [Col("order_id", "INTEGER", "Order", "Đơn"), Col("channel", "TEXT", "Sales channel", "Kênh bán"),
                             Col("payment", "TEXT", "Payment method", "Phương thức thanh toán")])],
    make=make_972,
    context_en="You are a Data Analyst at **PayLink** (fictional). Product wants to push the wallet in one channel and "
    "asks whether the payment mix really differs between channels, or the differences are just noise.",
    context_vi="Bạn là Data Analyst tại **PayLink** (hư cấu). Team sản phẩm muốn đẩy ví ở một kênh và hỏi cơ cấu phương thức "
    "thanh toán có thực sự khác nhau giữa các kênh, hay chỉ là nhiễu.",
    req_en=[
        "Build the contingency table channel × payment (observed counts O).",
        "Expected count of each cell E = row total × column total / grand total.",
        "`chi2` = Σ (O − E)² / E, **3 decimals**; `df` = (rows − 1) × (columns − 1).",
        "`critical_value` = the 5% critical value for that df from this table: "
        + ", ".join(f"df {k} → {v}" for k, v in CRITICAL.items()) + ".",
        "`related` = `'yes'` if chi2 > critical_value, else `'no'`. Return **one row**.",
    ],
    req_vi=[
        "Dựng bảng chéo kênh × phương thức (số đếm quan sát O).",
        "Số đếm kỳ vọng mỗi ô E = tổng dòng × tổng cột / tổng chung.",
        "`chi2` = Σ (O − E)² / E, **3 chữ số**; `df` = (số dòng − 1) × (số cột − 1).",
        "`critical_value` = giá trị tới hạn 5% ứng với df, lấy từ bảng: "
        + ", ".join(f"df {k} → {v}" for k, v in CRITICAL.items()) + ".",
        "`related` = `'yes'` nếu chi2 > critical_value, ngược lại `'no'`. Trả về **một dòng**.",
    ],
    output=[OutCol("chi2", "Chi-square statistic", "Thống kê chi-square"), OutCol("df", "Degrees of freedom", "Bậc tự do"),
            OutCol("critical_value", "5% critical value", "Giá trị tới hạn 5%"), OutCol("related", "'yes' or 'no'", "'yes' hoặc 'no'")],
    sort_en="Single row",
    sort_vi="Một dòng",
    solution=code("""
        CRITICAL = {1: 3.841, 2: 5.991, 3: 7.815, 4: 9.488, 5: 11.070, 6: 12.592, 8: 15.507, 9: 16.919}


        def solve(orders):
            obs = pd.crosstab(orders["channel"], orders["payment"])
            n = obs.values.sum()
            exp = np.outer(obs.sum(axis=1), obs.sum(axis=0)) / n
            chi2 = float(((obs.values - exp) ** 2 / exp).sum())
            df = (obs.shape[0] - 1) * (obs.shape[1] - 1)
            crit = CRITICAL[df]
            return pd.DataFrame([{"chi2": round(chi2, 3), "df": df, "critical_value": crit, "related": "yes" if chi2 > crit else "no"}])
    """),
    wrongs=[
        Wrong("uniform_expected", "Uses the same expected count for every cell (grand total / number of cells)",
              "Dùng cùng một số kỳ vọng cho mọi ô (tổng chung / số ô)",
              code("""
                  CRITICAL = {1: 3.841, 2: 5.991, 3: 7.815, 4: 9.488, 5: 11.070, 6: 12.592, 8: 15.507, 9: 16.919}


                  def solve(orders):
                      obs = pd.crosstab(orders["channel"], orders["payment"])
                      exp = obs.values.sum() / obs.size
                      chi2 = float(((obs.values - exp) ** 2 / exp).sum())
                      df = (obs.shape[0] - 1) * (obs.shape[1] - 1)
                      crit = CRITICAL[df]
                      return pd.DataFrame([{"chi2": round(chi2, 3), "df": df, "critical_value": crit, "related": "yes" if chi2 > crit else "no"}])
              """)),
        Wrong("wrong_df", "Takes df = number of cells − 1 (and the critical value of that df)", "Lấy df = số ô − 1 (và giá trị tới hạn của df đó)",
              code("""
                  CRITICAL = {1: 3.841, 2: 5.991, 3: 7.815, 4: 9.488, 5: 11.070, 6: 12.592, 8: 15.507, 9: 16.919}


                  def solve(orders):
                      obs = pd.crosstab(orders["channel"], orders["payment"])
                      n = obs.values.sum()
                      exp = np.outer(obs.sum(axis=1), obs.sum(axis=0)) / n
                      chi2 = float(((obs.values - exp) ** 2 / exp).sum())
                      df = obs.size - 1
                      crit = CRITICAL[df]
                      return pd.DataFrame([{"chi2": round(chi2, 3), "df": df, "critical_value": crit, "related": "yes" if chi2 > crit else "no"}])
              """)),
    ],
    approach_en=["`pd.crosstab` builds the observed table.", "`np.outer(row_totals, col_totals) / n` gives every expected count at once.",
                 "Sum (O − E)² / E over all cells; compare with the critical value of df = (r − 1)(c − 1)."],
    approach_vi=["`pd.crosstab` dựng bảng quan sát.", "`np.outer(tổng_dòng, tổng_cột) / n` cho mọi số đếm kỳ vọng cùng lúc.",
                 "Cộng (O − E)² / E trên mọi ô; so với giá trị tới hạn của df = (r − 1)(c − 1)."],
    order_matters=False,
    seed=972,
)


# ---------------------------------------------------------------- 993 sample size per group (stat-903)
def make_993(rng: np.random.Generator, test: str) -> dict[str, pd.DataFrame]:
    names = ["New checkout", "Free-ship banner", "One-tap login", "Bundle offer", "Dark mode"][: 3 + SIZE[test]]
    rows = [{"experiment": e, "baseline_rate": float(_pick(rng, [0.02, 0.03, 0.05, 0.08, 0.1, 0.2])),
             "relative_mde": float(_pick(rng, [0.05, 0.1, 0.15, 0.2])), "daily_users": int(_pick(rng, [2000, 5000, 8000, 12000, 20000]))} for e in names]
    return {"experiments": pd.DataFrame(rows)}


P993 = Problem(
    slug="python-993-ab-sample-size",
    topic="stats-ab-testing",
    title="How Many Users Does Each A/B Group Need?",
    title_vi="Mỗi nhóm A/B cần bao nhiêu người dùng?",
    difficulty="medium",
    tags=["ab-test", "sample-size", "power"],
    tables=[Table("experiments", [
        Col("experiment", "TEXT", "Experiment", "Thí nghiệm"), Col("baseline_rate", "NUMERIC", "Current conversion rate (p1)", "Conversion hiện tại (p1)"),
        Col("relative_mde", "NUMERIC", "Smallest relative uplift worth detecting (e.g. 0.1 = +10%)", "Mức tăng tương đối nhỏ nhất cần phát hiện (vd. 0.1 = +10%)"),
        Col("daily_users", "INTEGER", "Users entering the test per day (both groups together)", "Số người dùng vào thí nghiệm mỗi ngày (cả hai nhóm)"),
    ])],
    make=make_993,
    context_en="You are a Data Analyst at **ShopNest** (fictional). Before launching, every A/B test needs a sample size "
    "and an expected duration, so nobody stops a test early because 'it looks significant'.",
    context_vi="Bạn là Data Analyst tại **ShopNest** (hư cấu). Trước khi chạy, mọi A/B test cần cỡ mẫu và thời gian dự kiến, "
    "để không ai dừng thí nghiệm sớm chỉ vì 'trông có vẻ có ý nghĩa'.",
    req_en=[
        "Target rate p2 = baseline_rate × (1 + relative_mde); MDE = p2 − p1.",
        "Use α = 5% two-sided and power 80%: z_α/2 = 1.96, z_β = 0.8416.",
        "`n_per_group` = ceil((1.96 + 0.8416)² × (p1(1 − p1) + p2(1 − p2)) / MDE²).",
        "`total_users` = 2 × n_per_group; `days_needed` = ceil(total_users / daily_users).",
    ],
    req_vi=[
        "Tỷ lệ mục tiêu p2 = baseline_rate × (1 + relative_mde); MDE = p2 − p1.",
        "Dùng α = 5% hai phía và power 80%: z_α/2 = 1.96, z_β = 0.8416.",
        "`n_per_group` = ceil((1.96 + 0.8416)² × (p1(1 − p1) + p2(1 − p2)) / MDE²).",
        "`total_users` = 2 × n_per_group; `days_needed` = ceil(total_users / daily_users).",
    ],
    output=[OutCol("experiment", "Experiment", "Thí nghiệm"), OutCol("n_per_group", "Users needed in each group", "Số người dùng cần cho mỗi nhóm"),
            OutCol("total_users", "Users for both groups", "Tổng người dùng hai nhóm"), OutCol("days_needed", "Days the test must run", "Số ngày cần chạy")],
    sort_en="`days_needed` high → low, then `experiment` A → Z",
    sort_vi="`days_needed` cao → thấp, rồi `experiment` A → Z",
    solution=code("""
        import math


        def solve(experiments):
            rows = []
            for _, r in experiments.iterrows():
                p1 = float(r["baseline_rate"])
                p2 = p1 * (1 + float(r["relative_mde"]))
                n = math.ceil((1.96 + 0.8416) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2)
                rows.append({"experiment": r["experiment"], "n_per_group": n, "total_users": 2 * n,
                             "days_needed": math.ceil(2 * n / int(r["daily_users"]))})
            return pd.DataFrame(rows).sort_values(["days_needed", "experiment"], ascending=[False, True])
    """),
    wrongs=[
        Wrong("absolute_mde", "Uses relative_mde as an absolute difference (MDE = 0.1 instead of p1 × 0.1)",
              "Dùng relative_mde như chênh lệch tuyệt đối (MDE = 0.1 thay vì p1 × 0.1)",
              code("""
                  import math


                  def solve(experiments):
                      rows = []
                      for _, r in experiments.iterrows():
                          p1 = float(r["baseline_rate"])
                          p2 = p1 + float(r["relative_mde"])
                          n = math.ceil((1.96 + 0.8416) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2)
                          rows.append({"experiment": r["experiment"], "n_per_group": n, "total_users": 2 * n,
                                       "days_needed": math.ceil(2 * n / int(r["daily_users"]))})
                      return pd.DataFrame(rows).sort_values(["days_needed", "experiment"], ascending=[False, True])
              """)),
        Wrong("one_group_days", "Computes days from one group only (n_per_group / daily_users)", "Tính số ngày chỉ cho một nhóm (n_per_group / daily_users)",
              code("""
                  import math


                  def solve(experiments):
                      rows = []
                      for _, r in experiments.iterrows():
                          p1 = float(r["baseline_rate"])
                          p2 = p1 * (1 + float(r["relative_mde"]))
                          n = math.ceil((1.96 + 0.8416) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2)
                          rows.append({"experiment": r["experiment"], "n_per_group": n, "total_users": 2 * n,
                                       "days_needed": math.ceil(n / int(r["daily_users"]))})
                      return pd.DataFrame(rows).sort_values(["days_needed", "experiment"], ascending=[False, True])
              """)),
    ],
    approach_en=["Turn the relative MDE into an absolute one: p2 − p1 = p1 × relative_mde.",
                 "Small baselines and small uplifts need far more users: n grows with 1 / MDE².",
                 "Round up (`math.ceil`): you cannot recruit a fraction of a user, and rounding down would lose power."],
    approach_vi=["Đổi MDE tương đối thành tuyệt đối: p2 − p1 = p1 × relative_mde.",
                 "Baseline nhỏ và mức tăng nhỏ cần rất nhiều người dùng: n tăng theo 1 / MDE².",
                 "Làm tròn lên (`math.ceil`): không thể lấy một phần người dùng, và làm tròn xuống sẽ mất power."],
    seed=993,
)

EXTRA_PROBLEMS = [P913, P923, P933, P943, P952, P953, P972, P993]
