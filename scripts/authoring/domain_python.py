# scripts/authoring/domain_python.py
"""Domain knowledge courses, pandas problems python-001 … python-007. Companies and data are invented."""

from __future__ import annotations

import pandas as pd
from domain_sql import LUMO, SEN, VELA
from kpi_problems import pick, ri
from stats_authoring import Col, OutCol, Problem, Table, Wrong, code


def T(name, *cols):
    return Table(name, [Col(*c) for c in cols])


def P(slug, topic, title, title_vi, diff, tags, who, ctx, ctx_vi, tables, make, req, req_vi, out, sort, sort_vi, solution, wrongs, approach, approach_vi) -> Problem:
    return Problem(slug=slug, topic=topic, title=title, title_vi=title_vi, difficulty=diff, tags=tags, tables=tables, make=make,
                   context_en=f"{who[0]} {ctx}", context_vi=f"{who[1]} {ctx_vi}", req_en=req, req_vi=req_vi, output=[OutCol(*o) for o in out],
                   sort_en=sort, sort_vi=sort_vi, solution=code(solution), wrongs=[Wrong(n, e, v, code(c)) for n, e, v, c in wrongs],
                   approach_en=approach, approach_vi=approach_vi)


# ---------------------------------------------------------------- E-commerce 2: market basket
def m1(rng, t):
    rows = []
    for o in range(1, ri(rng, 45, 65)):
        items = {pick(rng, ["Coffee", "Tea", "Milk", "Cookies", "Sugar", "Bread"]) for _ in range(ri(rng, 1, 3))}
        if "Coffee" in items and rng.random() < 0.6:
            items.add("Sugar")
        for it in sorted(items):
            rows.append((o, it))
            if rng.random() < 0.12:
                rows.append((o, it))
    return {"order_items": pd.DataFrame(rows, columns=["order_id", "product"])}


_LIFT = """
    def solve(order_items):
        items = order_items{dedupe}
        n = items["order_id"].nunique()
        orders = items.groupby("product")["order_id"].{cnt}()
        pairs = items.merge(items, on="order_id", suffixes=("_a", "_b"))
        pairs = pairs[pairs["product_a"] < pairs["product_b"]]
        out = pairs.groupby(["product_a", "product_b"]).size().reset_index(name="orders_together")
        out = out[out["orders_together"] >= 3]
        p_ab = out["orders_together"] / n
        a = out["product_a"].map(orders)
        b = out["product_b"].map(orders)
        out["confidence_pct"] = (out["orders_together"] / a * 100).round(2)
        out["lift"] = ({lift}).round(3)
        return out.sort_values(["lift", "product_a", "product_b"], ascending=[False, True, True])
"""
PY1 = P(
    "python-001-product-pair-lift", "ecm-promotion-basket", "Which Products Sell Together?", "Sản phẩm nào hay được mua cùng nhau?", "hard", ["market-basket", "lift", "merge"], LUMO,
    "The merchandising team wants to build bundles. Milk appears with everything because milk is popular, so counting pairs is not enough. **Lift** removes that popularity effect.",
    "Team merchandising muốn tạo combo. Sữa xuất hiện cùng mọi thứ chỉ vì sữa bán chạy, nên đếm số cặp là chưa đủ. **Lift** loại bỏ ảnh hưởng của độ phổ biến.",
    [T("order_items", ("order_id", "INTEGER", "Order", "Đơn hàng"), ("product", "TEXT", "Product; the same product can appear twice in an order", "Sản phẩm; một sản phẩm có thể xuất hiện hai lần trong một đơn"))], m1,
    ["Count each product **once per order**.", "One row per pair with `product_a` < `product_b` (alphabetical) bought together in **at least 3** orders.", "`confidence_pct` = P(b | a) = orders with both / orders with `product_a` × 100, 2 decimals.",
     "`lift` = P(a and b) / (P(a) × P(b)), 3 decimals, where P is a share of all orders."],
    ["Mỗi sản phẩm chỉ tính **một lần trong một đơn**.", "Mỗi cặp một dòng, `product_a` < `product_b` (theo bảng chữ cái), mua cùng nhau trong **ít nhất 3** đơn.", "`confidence_pct` = P(b | a) = số đơn có cả hai / số đơn có `product_a` × 100, 2 chữ số.",
     "`lift` = P(a và b) / (P(a) × P(b)), 3 chữ số, trong đó P là tỷ trọng trên tổng số đơn."],
    [("product_a", "First product", "Sản phẩm thứ nhất"), ("product_b", "Second product", "Sản phẩm thứ hai"), ("orders_together", "Orders with both", "Số đơn có cả hai"), ("confidence_pct", "P(b | a) in %", "P(b | a) tính bằng %"), ("lift", "Above 1: bought together more than by chance", "Trên 1: mua cùng nhau nhiều hơn ngẫu nhiên")],
    "`lift` descending, then `product_a`, `product_b` A → Z", "`lift` giảm dần, rồi `product_a`, `product_b` A → Z",
    _LIFT.format(dedupe=".drop_duplicates()", cnt="nunique", lift="p_ab / ((a / n) * (b / n))"),
    [("keeps_duplicates", "Keeps duplicated lines, so one order counts as several pairs", "Giữ dòng trùng nên một đơn bị đếm thành nhiều cặp", _LIFT.format(dedupe="", cnt="nunique", lift="p_ab / ((a / n) * (b / n))")),
     ("lift_without_b", "Divides by P(a) only: that is the confidence, not the lift", "Chỉ chia cho P(a): đó là confidence, không phải lift", _LIFT.format(dedupe=".drop_duplicates()", cnt="nunique", lift="p_ab / (a / n)"))],
    ["`drop_duplicates()` gives one row per order and product.", "Merge the table with itself on `order_id` and keep `product_a` < `product_b`.", "Lift compares the real share of the pair with the share expected if both products were independent."],
    ["`drop_duplicates()` cho một dòng mỗi cặp đơn, sản phẩm.", "Merge bảng với chính nó theo `order_id` rồi giữ `product_a` < `product_b`.", "Lift so tỷ trọng thật của cặp với tỷ trọng kỳ vọng nếu hai sản phẩm độc lập với nhau."])


# ---------------------------------------------------------------- E-commerce 3: ABC
def m2(rng, t):
    rows, n = [], ri(rng, 11, 16)
    for i in range(1, n + 1):
        base = 900 if i <= 2 else 260 if i <= 5 else 60
        for _ in range(ri(rng, 1, 4)):
            rows.append((f"P{(i * 7) % 31:02d}", ri(rng, base // 3, base) * 10000))
    return {"sales": pd.DataFrame(rows, columns=["sku", "revenue"])}


_ABC = """
    def solve(sales):
        g = sales.groupby("sku", as_index=False)["revenue"].sum()
        g = g.sort_values(["revenue", "sku"], ascending=[False, True]){reset}
        share = g["revenue"] / g["revenue"].sum() * 100
        cum = share.cumsum()
        key = {key}
        g["cum_share_pct"] = cum.round(2)
        g["abc_class"] = np.where(key < 80, "A", np.where(key < 95, "B", "C"))
        return g
"""
PY2 = P(
    "python-002-abc-classes", "ecm-assortment-inventory", "ABC Analysis of the Assortment", "Phân tích ABC danh mục hàng", "medium", ["abc", "pareto", "cumsum"], LUMO,
    "The warehouse can count only a few products every day. ABC analysis tells it where to start: a small group of products usually brings most of the revenue.",
    "Kho chỉ kiểm đếm được vài sản phẩm mỗi ngày. Phân tích ABC cho biết nên bắt đầu từ đâu: một nhóm nhỏ sản phẩm thường mang lại phần lớn doanh thu.",
    [T("sales", ("sku", "TEXT", "Product; several lines per product", "Sản phẩm; mỗi sản phẩm có nhiều dòng"), ("revenue", "INTEGER", "Revenue of the line (VND)", "Doanh thu của dòng (VND)"))], m2,
    ["One row per `sku` with its total `revenue`, from the largest to the smallest.", "`cum_share_pct` = cumulative share of total revenue, this product included, 2 decimals.",
     "`abc_class` looks at the cumulative share **before** this product: below 80 → `A`, below 95 → `B`, otherwise `C`. The product that crosses 80% therefore still belongs to A."],
    ["Mỗi `sku` một dòng với tổng `revenue`, từ lớn đến nhỏ.", "`cum_share_pct` = tỷ trọng doanh thu cộng dồn, tính cả sản phẩm này, 2 chữ số.",
     "`abc_class` xét tỷ trọng cộng dồn **trước** sản phẩm này: dưới 80 → `A`, dưới 95 → `B`, còn lại `C`. Vì vậy sản phẩm vượt qua mốc 80% vẫn thuộc nhóm A."],
    [("sku", "Product", "Sản phẩm"), ("revenue", "Total revenue", "Tổng doanh thu"), ("cum_share_pct", "Cumulative share (%)", "Tỷ trọng cộng dồn (%)"), ("abc_class", "A, B or C", "A, B hoặc C")],
    "`revenue` descending, then `sku` A → Z", "`revenue` giảm dần, rồi `sku` A → Z",
    _ABC.format(reset=".reset_index(drop=True)", key="cum - share"),
    [("includes_itself", "Classifies with the cumulative share including the product itself", "Phân nhóm bằng tỷ trọng cộng dồn đã tính cả chính sản phẩm đó", _ABC.format(reset="", key="cum")),
     ("own_share", "Compares each product's own share with the limits, not the cumulative share", "So tỷ trọng riêng của sản phẩm với các mốc thay vì tỷ trọng cộng dồn", _ABC.format(reset="", key="100 - share"))],
    ["Aggregate per SKU first, then sort: the order matters for `cumsum`.", "Share before the product = cumulative share − own share.", "`np.where` can be nested for three classes."],
    ["Gộp theo SKU trước rồi sắp xếp: thứ tự quyết định kết quả `cumsum`.", "Tỷ trọng trước sản phẩm = tỷ trọng cộng dồn − tỷ trọng của chính nó.", "Có thể lồng `np.where` để chia ba nhóm."])


# ---------------------------------------------------------------- Banking 2: vintage
def m3(rng, t):
    months = pd.date_range("2026-01-01", "2026-08-01", freq="MS")
    loans, rep, n = [], [], 0
    for v in range(ri(rng, 4, 5) + 1):
        for _ in range(ri(rng, 5, 9)):
            n += 1
            loans.append((n, months[v], ri(rng, 10, 90) * 1000000))
            dpd = 0
            for m in range(v + 1, len(months)):
                dpd = dpd + 30 if rng.random() < (0.2 if dpd == 0 else 0.55) else 0
                rep.append((n, months[m], dpd))
    return {"loans": pd.DataFrame(loans, columns=["loan_id", "disbursed_month", "amount"]), "monthly_dpd": pd.DataFrame(rep, columns=["loan_id", "report_month", "dpd"])}


_VIN = """
    def solve(loans, monthly_dpd):
        m = monthly_dpd.merge(loans, on="loan_id")
        m["mob"] = (m["report_month"].dt.year - m["disbursed_month"].dt.year) * 12 + m["report_month"].dt.month - m["disbursed_month"].dt.month
        last = monthly_dpd["report_month"].max()
        out = loans.groupby("disbursed_month").agg(loans=("loan_id", "count"), amount=("amount", "sum")).reset_index()
        age = (last.year - out["disbursed_month"].dt.year) * 12 + last.month - out["disbursed_month"].dt.month
        for mob in (3, 6):
            bad = m[(m["mob"] {op} mob) & (m["dpd"] >= 30)]["loan_id"].unique()
            amt = loans[loans["loan_id"].isin(bad)].groupby("disbursed_month")["amount"].sum()
            rate = (out["disbursed_month"].map(amt).fillna(0) / out["amount"] * 100).round(2)
            out[f"bad_rate_mob{{mob}}"] = {rate}
        return out.sort_values("disbursed_month")
"""
PY3 = P(
    "python-003-vintage-curve", "bnk-credit-risk", "Vintage Analysis of New Loans", "Phân tích vintage các khoản vay mới", "hard", ["vintage", "mob", "cohort"], SEN,
    "The NPL ratio mixes old and new loans. A **vintage** groups loans by the month they were paid out, and compares them at the same age: months on book (MOB). It shows quickly when lending standards become too loose.",
    "NPL ratio trộn khoản vay cũ và mới. **Vintage** nhóm khoản vay theo tháng giải ngân và so sánh ở cùng độ tuổi: months on book (MOB). Cách này cho thấy rất sớm khi tiêu chuẩn cho vay bị nới lỏng.",
    [T("loans", ("loan_id", "INTEGER", "Loan", "Khoản vay"), ("disbursed_month", "DATE", "Month the loan was paid out (first day)", "Tháng giải ngân (ngày đầu tháng)"), ("amount", "INTEGER", "Amount lent (VND)", "Số tiền cho vay (VND)")),
     T("monthly_dpd", ("loan_id", "INTEGER", "Loan", "Khoản vay"), ("report_month", "DATE", "Report month (first day); starts one month after disbursement", "Tháng báo cáo (ngày đầu tháng); bắt đầu một tháng sau giải ngân"), ("dpd", "INTEGER", "Days past due that month", "Số ngày quá hạn trong tháng đó"))], m3,
    ["MOB = number of months between `disbursed_month` and `report_month`.", "A loan is bad at MOB k when it reached `dpd` ≥ 30 **at any time up to** MOB k, even if it recovered later.",
     "`bad_rate_mob3`, `bad_rate_mob6` = amount of the bad loans / amount of the whole vintage × 100, 2 decimals.", "When a vintage has not reached that age in the latest report month, return `NaN`, not 0."],
    ["MOB = số tháng giữa `disbursed_month` và `report_month`.", "Khoản vay là xấu tại MOB k khi đã từng có `dpd` ≥ 30 **vào bất kỳ lúc nào đến** MOB k, kể cả khi sau đó trả lại bình thường.",
     "`bad_rate_mob3`, `bad_rate_mob6` = số tiền các khoản vay xấu / số tiền cả vintage × 100, 2 chữ số.", "Khi vintage chưa đủ tuổi tính đến tháng báo cáo mới nhất, trả về `NaN`, không phải 0."],
    [("disbursed_month", "Vintage", "Vintage"), ("loans", "Loans in the vintage", "Số khoản vay"), ("amount", "Amount lent", "Số tiền cho vay"), ("bad_rate_mob3", "Ever 30+ by MOB 3 (%)", "Từng quá hạn 30+ đến MOB 3 (%)"), ("bad_rate_mob6", "Ever 30+ by MOB 6 (%)", "Từng quá hạn 30+ đến MOB 6 (%)")],
    "`disbursed_month` ascending", "`disbursed_month` tăng dần",
    _VIN.format(op="<=", rate="rate.where(age >= mob)"),
    [("status_at_mob", "Looks only at the status in month k and forgets loans that were late earlier", "Chỉ nhìn trạng thái đúng tháng k, quên khoản vay từng trễ trước đó", _VIN.format(op="==", rate="rate.where(age >= mob)")),
     ("immature_as_zero", "Shows young vintages as if they were already measured", "Hiển thị vintage còn trẻ như thể đã đo xong", _VIN.format(op="<=", rate="rate"))],
    ["Compute MOB from year and month differences.", "\"Ever\" means: keep every row up to MOB k with `dpd` ≥ 30, then take the unique loans.", "Mask immature vintages with `where(age >= k)`."],
    ["Tính MOB từ chênh lệch năm và tháng.", "\"Đã từng\" nghĩa là: giữ mọi dòng đến MOB k có `dpd` ≥ 30 rồi lấy các khoản vay duy nhất.", "Che vintage chưa đủ tuổi bằng `where(age >= k)`."])


# ---------------------------------------------------------------- Banking 3: threshold cost
def m4(rng, t):
    rows = []
    for i in range(1, ri(rng, 70, 100)):
        fraud = int(rng.random() < 0.16)
        s = pick(rng, [50, 70, 90]) if rng.random() < 0.15 else ri(rng, 45, 100) if fraud else ri(rng, 0, 85)
        rows.append((i, s, ri(rng, 2, 60) * 100000, fraud))
    rows += [(len(rows) + 1, 96, ri(rng, 5, 40) * 100000, 1), (len(rows) + 2, 93, ri(rng, 5, 40) * 100000, 0)]  # every threshold has alerts
    return {"payments": pd.DataFrame(rows, columns=["payment_id", "risk_score", "amount", "is_fraud"]),
            "settings": pd.DataFrame([(ri(rng, 4, 12) * 10000,)], columns=["review_cost"])}


_THR = """
    def solve(payments, settings):
        cost = settings["review_cost"].iloc[0]
        rows = []
        for t in (50, 70, 90):
            alert = payments["risk_score"] {op} t
            fraud = payments["is_fraud"] == 1
            hit = (alert & fraud).sum()
            missed = payments.loc[~alert & fraud, "amount"].sum()
            rows.append({{"threshold": t, "alerts": int(alert.sum()), "precision_pct": round(hit / {p} * 100, 2), "recall_pct": round(hit / {r} * 100, 2),
                         "missed_fraud": int(missed), "total_cost": int(missed + cost * {n})}})
        return pd.DataFrame(rows).sort_values("threshold")
"""
PY4 = P(
    "python-004-fraud-threshold-cost", "bnk-payments-fraud", "Choosing a Fraud Threshold", "Chọn ngưỡng cảnh báo gian lận", "medium", ["fraud", "precision-recall", "cost"], SEN,
    "A model gives each payment a risk score from 0 to 100. A low threshold catches more fraud but creates more manual reviews. The head of payments asks which threshold costs the least.",
    "Một mô hình chấm điểm rủi ro từ 0 đến 100 cho mỗi giao dịch. Ngưỡng thấp bắt được nhiều gian lận hơn nhưng tạo thêm nhiều lượt kiểm tra thủ công. Trưởng bộ phận thanh toán hỏi ngưỡng nào tốn ít tiền nhất.",
    [T("payments", ("payment_id", "INTEGER", "Payment", "Giao dịch"), ("risk_score", "INTEGER", "Model score, 0 to 100", "Điểm của mô hình, 0 đến 100"), ("amount", "INTEGER", "Amount (VND)", "Số tiền (VND)"), ("is_fraud", "INTEGER", "1 = confirmed fraud", "1 = gian lận đã xác nhận")),
     T("settings", ("review_cost", "INTEGER", "Cost of one manual review (VND, one row)", "Chi phí một lượt kiểm tra thủ công (VND, một dòng)"))], m4,
    ["Test the thresholds **50, 70 and 90**. A payment is an alert when `risk_score` ≥ threshold.", "`precision_pct` = fraud among alerts; `recall_pct` = fraud caught among all fraud; 2 decimals.",
     "`missed_fraud` = amount of the fraud without an alert.", "`total_cost` = `missed_fraud` + `review_cost` × number of alerts (every alert is reviewed, good or bad)."],
    ["Thử các ngưỡng **50, 70 và 90**. Giao dịch là cảnh báo khi `risk_score` ≥ ngưỡng.", "`precision_pct` = tỷ lệ gian lận trong các cảnh báo; `recall_pct` = tỷ lệ gian lận bắt được trên mọi gian lận; 2 chữ số.",
     "`missed_fraud` = số tiền gian lận không có cảnh báo.", "`total_cost` = `missed_fraud` + `review_cost` × số cảnh báo (cảnh báo nào cũng phải kiểm tra, đúng hay sai)."],
    [("threshold", "Threshold", "Ngưỡng"), ("alerts", "Payments to review", "Số giao dịch phải kiểm tra"), ("precision_pct", "Precision (%)", "Precision (%)"), ("recall_pct", "Recall (%)", "Recall (%)"), ("missed_fraud", "Fraud amount missed (VND)", "Số tiền gian lận bị lọt (VND)"), ("total_cost", "Total cost (VND)", "Tổng chi phí (VND)")],
    "`threshold` ascending", "`threshold` tăng dần",
    _THR.format(op=">=", p="alert.sum()", r="fraud.sum()", n="alert.sum()"),
    [("strict_threshold", "Uses > instead of ≥, so a score equal to the threshold escapes", "Dùng > thay vì ≥ nên điểm đúng bằng ngưỡng bị lọt", _THR.format(op=">", p="alert.sum()", r="fraud.sum()", n="alert.sum()")),
     ("swapped", "Swaps precision and recall", "Đảo precision và recall", _THR.format(op=">=", p="fraud.sum()", r="alert.sum()", n="alert.sum()")),
     ("false_alerts_only", "Charges only the false alerts, but every alert needs a review", "Chỉ tính chi phí cảnh báo sai, trong khi cảnh báo nào cũng phải kiểm tra", _THR.format(op=">=", p="alert.sum()", r="fraud.sum()", n="(alert & ~fraud).sum()"))],
    ["Build two boolean Series: alert and fraud.", "Precision divides by alerts, recall by all fraud.", "Turn both errors into money: missed fraud and review work."],
    ["Tạo hai Series boolean: cảnh báo và gian lận.", "Precision chia cho số cảnh báo, recall chia cho mọi gian lận.", "Quy cả hai loại sai sót ra tiền: gian lận bị lọt và công kiểm tra."])


# ---------------------------------------------------------------- Supply chain 1: lead time
def m5(rng, t):
    rows, start = [], pd.Timestamp("2026-04-01")
    for i in range(1, ri(rng, 45, 65)):
        o = start + pd.Timedelta(days=ri(rng, 0, 24))
        h = o + pd.Timedelta(days=ri(rng, 0, 2) + (4 if rng.random() < 0.08 else 0))
        reg = pick(rng, ["North", "Central", "South"])
        dl = None if rng.random() < 0.1 else h + pd.Timedelta(days=ri(rng, 1, 3 if reg == "South" else 5) + (8 if rng.random() < 0.1 else 0))
        rows.append((i, reg, o, h, dl))
    df = pd.DataFrame(rows, columns=["order_id", "region", "order_date", "handover_date", "delivered_date"])
    df["delivered_date"] = pd.to_datetime(df["delivered_date"])
    return {"shipments": df}


_LEAD = """
    def solve(shipments):
        s = shipments.dropna(subset=["delivered_date"]).copy()
        s["lead"] = (s["delivered_date"] - s["order_date"]).dt.days
        s["warehouse"] = (s["handover_date"] - s["order_date"]).dt.days
        g = s.groupby("region")
        out = pd.DataFrame({{
            "delivered_orders": g.size(),
            "p50_days": {p50}.round(1),
            "p90_days": {p90}.round(1),
            "warehouse_share_pct": ({share} * 100).round(2),
        }}).reset_index()
        return out.sort_values(["p90_days", "region"], ascending=[False, True])
"""
_SH = 'g["warehouse"].sum() / g["lead"].sum()'
PY5 = P(
    "python-005-lead-time-percentiles", "scm-order-to-delivery", "Lead Time: P50 and P90", "Lead time: P50 và P90", "medium", ["lead-time", "percentile", "sla"], VELA,
    "The website promises \"about 3 days\". The average looks fine, but complaints come from the slowest orders. Operations wants the typical time (P50), the time that 9 orders out of 10 respect (P90), and where the time is spent.",
    "Website hứa giao \"khoảng 3 ngày\". Số trung bình trông ổn, nhưng khiếu nại lại đến từ các đơn chậm nhất. Team vận hành muốn biết thời gian điển hình (P50), thời gian mà 9 trên 10 đơn đạt được (P90) và thời gian bị mất ở khâu nào.",
    [T("shipments", ("order_id", "INTEGER", "Order", "Đơn hàng"), ("region", "TEXT", "Region", "Khu vực"), ("order_date", "DATE", "Order day", "Ngày đặt"), ("handover_date", "DATE", "Day the warehouse gave it to the driver", "Ngày kho bàn giao cho tài xế"), ("delivered_date", "DATE", "Delivery day, empty while in transit", "Ngày giao, trống khi đang vận chuyển"))], m5,
    ["Keep only delivered orders. Lead time = `delivered_date` − `order_date`, in days.", "`p50_days` and `p90_days` = 50th and 90th percentile of the lead time (`quantile`, default interpolation), 1 decimal.",
     "`warehouse_share_pct` = total days between order and handover / total lead time days × 100, 2 decimals."],
    ["Chỉ giữ đơn đã giao. Lead time = `delivered_date` − `order_date`, tính bằng ngày.", "`p50_days` và `p90_days` = phân vị 50 và 90 của lead time (`quantile`, nội suy mặc định), 1 chữ số.",
     "`warehouse_share_pct` = tổng số ngày từ lúc đặt đến lúc bàn giao / tổng số ngày lead time × 100, 2 chữ số."],
    [("region", "Region", "Khu vực"), ("delivered_orders", "Delivered orders", "Số đơn đã giao"), ("p50_days", "Typical lead time", "Lead time điển hình"), ("p90_days", "9 orders out of 10 arrive within", "9 trên 10 đơn đến trong vòng"), ("warehouse_share_pct", "Share of the time spent in the warehouse (%)", "Phần thời gian nằm ở kho (%)")],
    "`p90_days` descending, then `region` A → Z", "`p90_days` giảm dần, rồi `region` A → Z",
    _LEAD.format(p50='g["lead"].quantile(0.5)', p90='g["lead"].quantile(0.9)', share=_SH),
    [("mean_as_p50", "Uses the mean, which a few very late orders pull up", "Dùng trung bình, vốn bị vài đơn quá trễ kéo lên", _LEAD.format(p50='g["lead"].mean()', p90='g["lead"].quantile(0.9)', share=_SH)),
     ("max_as_p90", "Uses the maximum instead of the 90th percentile", "Dùng giá trị lớn nhất thay cho phân vị 90", _LEAD.format(p50='g["lead"].quantile(0.5)', p90='g["lead"].max().astype(float)', share=_SH)),
     ("mean_of_ratios", "Averages the ratio of each order instead of dividing the totals", "Lấy trung bình tỷ lệ từng đơn thay vì chia hai tổng", _LEAD.format(p50='g["lead"].quantile(0.5)', p90='g["lead"].quantile(0.9)', share='(s["warehouse"] / s["lead"]).groupby(s["region"]).mean()'))],
    ["Subtract two dates and read `.dt.days`.", "`groupby(...)[...].quantile(q)` returns one value per region.", "A share of time is a ratio of totals."],
    ["Trừ hai cột ngày rồi lấy `.dt.days`.", "`groupby(...)[...].quantile(q)` trả về một giá trị mỗi khu vực.", "Tỷ trọng thời gian là tỷ số giữa hai tổng."])


# ---------------------------------------------------------------- Supply chain 3: WAPE and bias
def m6(rng, t):
    f, a = [], []
    for sku in ("Rice", "Oil", "Noodles", "Sauce", "Gift box")[: ri(rng, 4, 5)]:
        level = 12 if sku == "Gift box" else ri(rng, 60, 300)
        prev = level
        for m in pd.date_range("2026-01-01", periods=6, freq="MS"):
            units = 0 if sku == "Gift box" and rng.random() < 0.5 else max(1, int(level * (0.7 + 0.6 * float(rng.random()))))
            f.append((sku, m, max(1, int(units * (0.75 + 0.55 * float(rng.random())))) if units else ri(rng, 4, 14), prev))
            if units:
                a.append((sku, m, units))
            prev = units
    if not any(s == "Gift box" for s, _, _ in a):
        a.append(("Gift box", pd.Timestamp("2026-02-01"), 9))
    a = [x for x in a if x[0] in {r[0] for r in f}]
    return {"forecasts": pd.DataFrame(f, columns=["sku", "month", "forecast", "naive_forecast"]), "actuals": pd.DataFrame(a, columns=["sku", "month", "units"])}


_WAPE = """
    def solve(forecasts, actuals):
        d = forecasts.merge(actuals, on=["sku", "month"], how="{how}")
        d["units"] = d["units"].fillna(0)
        d["err"] = d["forecast"] - d["units"]
        d["abs_err"] = d["err"].abs()
        d["abs_naive"] = (d["naive_forecast"] - d["units"]).abs()
        g = d.groupby("sku")[["units", "err", "abs_err", "abs_naive"]].sum()
        out = pd.DataFrame({{
            "wape_pct": ({wape}).round(2),
            "bias_pct": (g["{bias}"] / g["units"] * 100).round(2),
            "naive_wape_pct": (g["abs_naive"] / g["units"] * 100).round(2),
        }})
        out["beats_naive"] = np.where(g["abs_err"] < g["abs_naive"], "yes", "no")
        return out.reset_index().sort_values("sku")
"""
PY6 = P(
    "python-006-wape-and-bias", "scm-demand-forecast", "Is the Forecast Any Good? WAPE and Bias", "Dự báo có tốt không? WAPE và bias", "hard", ["forecast", "wape", "bias"], VELA,
    "A planner bought a forecasting tool. Before trusting it, compare it with a free method: the naive forecast, which simply repeats last month's sales.",
    "Một planner vừa mua công cụ dự báo. Trước khi tin, hãy so nó với một cách miễn phí: naive forecast, tức lặp lại lượng bán của tháng trước.",
    [T("forecasts", ("sku", "TEXT", "Product", "Sản phẩm"), ("month", "DATE", "Month", "Tháng"), ("forecast", "INTEGER", "Forecast of the tool (units)", "Dự báo của công cụ (số lượng)"), ("naive_forecast", "INTEGER", "Last month's sales", "Lượng bán tháng trước")),
     T("actuals", ("sku", "TEXT", "Product", "Sản phẩm"), ("month", "DATE", "Month; **no row when nothing was sold**", "Tháng; **không có dòng khi không bán được**"), ("units", "INTEGER", "Units sold", "Số lượng bán"))], m6,
    ["A month without a row in `actuals` had **0** sales and must stay in the calculation.", "`wape_pct` = sum of |forecast − actual| / sum of actual × 100, 2 decimals.",
     "`bias_pct` = sum of (forecast − actual) / sum of actual × 100, 2 decimals. Positive means over-forecast.", "`naive_wape_pct` = WAPE of `naive_forecast`; `beats_naive` = `yes` when the tool's absolute error is strictly lower, else `no`."],
    ["Tháng không có dòng trong `actuals` là tháng bán được **0** và phải được giữ lại trong phép tính.", "`wape_pct` = tổng |forecast − thực tế| / tổng thực tế × 100, 2 chữ số.",
     "`bias_pct` = tổng (forecast − thực tế) / tổng thực tế × 100, 2 chữ số. Số dương nghĩa là dự báo cao hơn thực tế.", "`naive_wape_pct` = WAPE của `naive_forecast`; `beats_naive` = `yes` khi sai số tuyệt đối của công cụ thấp hơn hẳn, ngược lại `no`."],
    [("sku", "Product", "Sản phẩm"), ("wape_pct", "WAPE of the tool (%)", "WAPE của công cụ (%)"), ("bias_pct", "Bias (%)", "Bias (%)"), ("naive_wape_pct", "WAPE of the naive forecast (%)", "WAPE của naive forecast (%)"), ("beats_naive", "yes / no", "yes / no")],
    "`sku` A → Z", "`sku` A → Z",
    _WAPE.format(how="left", wape='g["abs_err"] / g["units"] * 100', bias="err"),
    [("drops_zero_months", "An inner merge removes the months without sales, where the forecast was most wrong", "Inner merge làm mất tháng không bán được, đúng nơi dự báo sai nhất", _WAPE.format(how="inner", wape='g["abs_err"] / g["units"] * 100', bias="err")),
     ("absolute_bias", "Uses absolute errors for the bias, which hides its direction", "Dùng sai số tuyệt đối cho bias nên mất chiều lệch", _WAPE.format(how="left", wape='g["abs_err"] / g["units"] * 100', bias="abs_err")),
     ("mape", "Averages the percentage of each month (MAPE): small months weigh too much", "Lấy trung bình phần trăm từng tháng (MAPE): tháng bán ít bị tính quá nặng", _WAPE.format(how="left", wape='(d["abs_err"] / d["units"].replace(0, np.nan)).groupby(d["sku"]).mean() * 100', bias="err"))],
    ["Start from the forecasts with a left merge and fill missing sales with 0.", "WAPE uses absolute errors, bias keeps the sign.", "A forecast is useful only when it beats the naive one."],
    ["Xuất phát từ bảng dự báo bằng left merge và điền 0 cho lượng bán bị thiếu.", "WAPE dùng sai số tuyệt đối, bias giữ nguyên dấu.", "Dự báo chỉ có ích khi thắng được naive forecast."])


# ---------------------------------------------------------------- Supply chain 4: cost per delivery
def m7(rng, t):
    routes, stops, oid, rid = [], [], 0, 0
    for hub in ("Da Nang", "Ha Noi", "Ho Chi Minh")[: 3]:
        open_orders: list = []
        for _ in range(ri(rng, 3, 5)):
            rid += 1
            routes.append((rid, hub, ri(rng, 30, 90) * 10000))
            retry, open_orders = open_orders, []
            todo = [(o, a + 1) for o, a in retry]
            for _ in range(ri(rng, 4, 9)):
                oid += 1
                todo.append((oid, 1))
            for o, a in todo:
                ok = rng.random() < 0.72
                stops.append((rid, o, a, "delivered" if ok else "failed"))
                if not ok and a < 3:
                    open_orders.append((o, a))
    return {"routes": pd.DataFrame(routes, columns=["route_id", "hub", "route_cost"]), "stops": pd.DataFrame(stops, columns=["route_id", "order_id", "attempt_no", "outcome"])}


_CPD = """
    def solve(routes, stops):
        s = stops.merge(routes[["route_id", "hub"]], on="route_id")
        cost = {cost}
        g = s.groupby("hub")
        orders = g["order_id"].nunique()
        done = s[s["outcome"] == "delivered"].groupby("hub")["order_id"].nunique()
        first = s[(s["attempt_no"] == 1) & (s["outcome"] == "delivered")].groupby("hub")["order_id"].nunique()
        out = pd.DataFrame({{
            "orders": orders, "delivered_orders": done,
            "first_attempt_pct": (first / {fden} * 100).round(2),
            "cost_per_delivery": (cost / {den}).round(0),
        }}).reset_index()
        return out.sort_values(["cost_per_delivery", "hub"], ascending=[False, True])
"""
PY7 = P(
    "python-007-cost-per-delivery", "scm-transport-cod", "The Real Cost of a Successful Delivery", "Chi phí thật của một đơn giao thành công", "medium", ["last-mile", "unit-cost", "merge"], VELA,
    "A failed attempt costs almost as much as a successful one: the driver, the fuel and the time are already spent. Compare the hubs on what a **successful** delivery really costs.",
    "Một lần giao thất bại tốn gần bằng một lần thành công: tài xế, xăng xe và thời gian đều đã bỏ ra. Hãy so sánh các hub theo chi phí thật của một đơn giao **thành công**.",
    [T("routes", ("route_id", "INTEGER", "Route", "Tuyến giao"), ("hub", "TEXT", "Hub", "Hub"), ("route_cost", "INTEGER", "Cost of the whole route (VND)", "Chi phí cả tuyến (VND)")),
     T("stops", ("route_id", "INTEGER", "Route", "Tuyến giao"), ("order_id", "INTEGER", "Order; tried again on a later route after a failure", "Đơn hàng; giao lại ở tuyến sau khi thất bại"), ("attempt_no", "INTEGER", "1 = first attempt", "1 = lần giao đầu"), ("outcome", "TEXT", "'delivered' or 'failed'", "'delivered' hoặc 'failed'"))], m7,
    ["`orders` = distinct orders of the hub; `delivered_orders` = distinct orders delivered in the end.", "`first_attempt_pct` = orders delivered at attempt 1 / `orders` × 100, 2 decimals.",
     "`cost_per_delivery` = total `route_cost` of the hub / `delivered_orders`, 0 decimals. Each route is paid once, whatever its number of stops."],
    ["`orders` = số đơn khác nhau của hub; `delivered_orders` = số đơn khác nhau cuối cùng đã giao được.", "`first_attempt_pct` = số đơn giao được ngay lần 1 / `orders` × 100, 2 chữ số.",
     "`cost_per_delivery` = tổng `route_cost` của hub / `delivered_orders`, 0 chữ số. Mỗi tuyến chỉ trả tiền một lần, dù có bao nhiêu điểm dừng."],
    [("hub", "Hub", "Hub"), ("orders", "Orders handled", "Số đơn xử lý"), ("delivered_orders", "Orders delivered", "Số đơn giao được"), ("first_attempt_pct", "First-attempt success (%)", "Tỷ lệ giao được lần đầu (%)"), ("cost_per_delivery", "Cost per successful delivery (VND)", "Chi phí mỗi đơn giao thành công (VND)")],
    "`cost_per_delivery` descending, then `hub` A → Z", "`cost_per_delivery` giảm dần, rồi `hub` A → Z",
    _CPD.format(cost='routes.groupby("hub")["route_cost"].sum()', fden="orders", den="done"),
    [("cost_fan_out", "Sums the route cost after the merge: a route with 10 stops is paid 10 times", "Cộng chi phí sau khi merge: tuyến có 10 điểm dừng bị trả tiền 10 lần", _CPD.format(cost='stops.merge(routes, on="route_id").groupby("hub")["route_cost"].sum()', fden="orders", den="done")),
     ("cost_per_stop", "Divides by all stops, so failed attempts look useful", "Chia cho mọi điểm dừng nên lần giao thất bại trông như có ích", _CPD.format(cost='routes.groupby("hub")["route_cost"].sum()', fden="orders", den="g.size()")),
     ("first_over_stops", "Divides first-attempt successes by all attempts", "Chia số đơn giao được lần đầu cho mọi lần giao", _CPD.format(cost='routes.groupby("hub")["route_cost"].sum()', fden="g.size()", den="done"))],
    ["Sum the cost on `routes` alone, before any merge.", "Count distinct orders: the same order can appear on several routes.", "Divide by results (deliveries), not by activity (stops)."],
    ["Cộng chi phí riêng trên `routes`, trước khi merge.", "Đếm đơn khác nhau: một đơn có thể nằm trên nhiều tuyến.", "Chia cho kết quả (đơn giao được), không chia cho hoạt động (điểm dừng)."])

PY_PROBLEMS = [PY1, PY2, PY3, PY4, PY5, PY6, PY7]
