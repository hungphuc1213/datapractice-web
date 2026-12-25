# scripts/authoring/domain_sql.py
"""Domain knowledge courses, SQL problems sql-980 … sql-989. Companies and data are invented."""

from __future__ import annotations

from datetime import date, datetime, timedelta

from kpi_problems import pick, ri
from sql_authoring import S, W, sql

LUMO = ("You are a Data Analyst at **Lumo Mart**, a (fictional) online marketplace.", "Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu).")
SEN = ("You are a Data Analyst at **Sen Bank**, a (fictional) retail bank.", "Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu).")
VELA = ("You are a Data Analyst at **Vela Express**, a (fictional) logistics company.", "Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu).")


# ------------------------------------------------------------------ E-commerce 1: GMV to net revenue
def _gmv(rng, t):
    orders, refunds, rid = [], [], 0
    for i in range(1, ri(rng, 34, 48)):
        ch = pick(rng, ["App", "Website", "Social"])
        st = pick(rng, ["delivered"] * 7 + ["cancelled"] * 2 + ["returned"])
        amount = ri(rng, 8, 90) * 10000
        orders.append((i, ch, st, amount, pick(rng, [0, 0, 10000, 20000, 30000])))
        if st == "returned" or (st == "delivered" and rng.random() < 0.2):
            net = amount - orders[-1][4]
            parts = [net] if st == "returned" else [net // 40000 * 10000, 10000][: ri(rng, 1, 2)]
            for a in parts:
                if a > 0:
                    rid += 1
                    refunds.append((rid, i, a))
    return {"orders": orders, "refunds": refunds}


P980 = S(
    "980", "gmv-to-net-revenue", "From GMV to Net Revenue", "Từ GMV đến net revenue", "medium",
    f"{LUMO[0]} The marketing team celebrates GMV, while Finance only recognises what customers finally pay. The CEO wants both numbers side by side for each sales channel.",
    f"{LUMO[1]} Team marketing ăn mừng theo GMV, còn Finance chỉ ghi nhận số tiền khách thật sự trả. CEO muốn xem hai con số cạnh nhau cho từng kênh bán.",
    {"orders": [("order_id", "INTEGER", "order", "đơn hàng"), ("channel", "TEXT", "sales channel", "kênh bán"),
                ("status", "TEXT", "'delivered', 'returned' or 'cancelled'", "'delivered', 'returned' hoặc 'cancelled'"),
                ("gross_amount", "INTEGER", "value at list price (VND)", "giá trị theo giá niêm yết (VND)"), ("voucher", "INTEGER", "voucher paid by Lumo Mart (VND)", "voucher do Lumo Mart chi trả (VND)")],
     "refunds": [("refund_id", "INTEGER", "refund", "lần hoàn tiền"), ("order_id", "INTEGER", "order refunded; one order can have several refunds", "đơn được hoàn; một đơn có thể có nhiều lần hoàn"),
                 ("amount", "INTEGER", "amount refunded (VND)", "số tiền hoàn (VND)")]},
    _gmv,
    ["`gmv` = `gross_amount` of **every** order placed, cancelled orders included.", "`net_revenue` = (`gross_amount` − `voucher`) of the orders that are **not cancelled**, minus **all** their refunds.",
     "`net_to_gmv_pct` = `net_revenue` / `gmv` × 100, 2 decimals."],
    ["`gmv` = `gross_amount` của **mọi** đơn đã đặt, kể cả đơn hủy.", "`net_revenue` = (`gross_amount` − `voucher`) của các đơn **không bị hủy**, trừ **toàn bộ** tiền hoàn của các đơn đó.",
     "`net_to_gmv_pct` = `net_revenue` / `gmv` × 100, 2 chữ số thập phân."],
    [("channel", "sales channel", "kênh bán"), ("gmv", "gross merchandise value", "tổng giá trị hàng đặt"), ("net_revenue", "revenue kept", "doanh thu giữ lại"), ("net_to_gmv_pct", "% of GMV kept", "% GMV giữ lại")],
    sql("""
    WITH r AS (SELECT order_id, SUM(amount) AS refunded FROM refunds GROUP BY order_id)
    SELECT o.channel, SUM(o.gross_amount) AS gmv,
           SUM(CASE WHEN o.status <> 'cancelled' THEN o.gross_amount - o.voucher - COALESCE(r.refunded, 0) ELSE 0 END) AS net_revenue,
           ROUND(SUM(CASE WHEN o.status <> 'cancelled' THEN o.gross_amount - o.voucher - COALESCE(r.refunded, 0) ELSE 0 END) * 100.0 / SUM(o.gross_amount), 2) AS net_to_gmv_pct
    FROM orders o LEFT JOIN r ON r.order_id = o.order_id
    GROUP BY o.channel ORDER BY gmv DESC, o.channel;
    """),
    [W("refund_fan_out", "joins refunds row by row, so an order with two refunds is counted twice", "join từng dòng refund nên đơn có hai lần hoàn bị cộng hai lần", sql("""
    SELECT o.channel, SUM(o.gross_amount) AS gmv,
           SUM(CASE WHEN o.status <> 'cancelled' THEN o.gross_amount - o.voucher - COALESCE(r.amount, 0) ELSE 0 END) AS net_revenue,
           ROUND(SUM(CASE WHEN o.status <> 'cancelled' THEN o.gross_amount - o.voucher - COALESCE(r.amount, 0) ELSE 0 END) * 100.0 / SUM(o.gross_amount), 2) AS net_to_gmv_pct
    FROM orders o LEFT JOIN refunds r ON r.order_id = o.order_id GROUP BY o.channel ORDER BY gmv DESC, o.channel;
    """)), W("gmv_without_cancelled", "leaves cancelled orders out of GMV", "bỏ đơn hủy ra khỏi GMV", sql("""
    WITH r AS (SELECT order_id, SUM(amount) AS refunded FROM refunds GROUP BY order_id)
    SELECT o.channel, SUM(o.gross_amount) AS gmv, SUM(o.gross_amount - o.voucher - COALESCE(r.refunded, 0)) AS net_revenue,
           ROUND(SUM(o.gross_amount - o.voucher - COALESCE(r.refunded, 0)) * 100.0 / SUM(o.gross_amount), 2) AS net_to_gmv_pct
    FROM orders o LEFT JOIN r ON r.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.channel ORDER BY gmv DESC, o.channel;
    """))],
    ["Bring `refunds` to one row per order first, otherwise the join multiplies the orders.", "GMV sums every order; put the `cancelled` condition inside a `CASE`, not in `WHERE`.", "`COALESCE` turns a missing refund into 0."],
    ["Đưa `refunds` về một dòng mỗi đơn trước, nếu không phép join sẽ nhân dòng đơn hàng.", "GMV cộng mọi đơn; đặt điều kiện `cancelled` trong `CASE`, không đặt ở `WHERE`.", "`COALESCE` biến đơn không có hoàn tiền thành 0."],
    "Which channel loses the most between GMV and net revenue: through cancellations, vouchers or refunds? Who should act on it?",
    "Kênh nào hao hụt nhiều nhất từ GMV đến net revenue: do hủy đơn, voucher hay hoàn tiền? Bộ phận nào nên xử lý?",
    tags=["ecommerce", "gmv", "net-revenue"], sort_en="By `gmv` descending, then `channel` A→Z.", sort_vi="Theo `gmv` giảm dần, rồi `channel` A→Z.")


# ------------------------------------------------------------------ E-commerce 3: sell-through and cover
def _stock(rng, t):
    inv, sales, start = [], [], date(2026, 3, 2)
    for i in range(1, ri(rng, 9, 13)):
        sku, opening, received = f"SKU-{i:02d}", ri(rng, 40, 220), pick(rng, [0, 0, 40, 80, 120])
        inv.append((sku, pick(rng, ["Kitchen", "Beauty", "Toys"]), opening, received))
        left = int((opening + received) * float(rng.choice([0, 0.1, 0.35, 0.6, 0.85])))
        for w in range(4):
            if left > 0 and rng.random() < 0.8:
                u = max(1, left // (4 - w))
                sales.append((start + timedelta(days=w * 7 + ri(rng, 0, 6)), sku, u))
                left -= u
    return {"inventory": inv, "sales": sales}


_COVER = """
    WITH s AS (SELECT sku, SUM(units) AS sold FROM sales GROUP BY sku),
    b AS (SELECT i.sku, COALESCE(s.sold, 0) AS sold, i.opening_stock + i.received AS available FROM inventory i {join} s ON s.sku = i.sku)
    SELECT sku, sold AS units_sold, ROUND(sold * 100.0 / {den}, 2) AS sell_through_pct,
           ROUND((available - sold) * {weeks} / NULLIF(sold, 0), 1) AS weeks_of_cover,
           CASE WHEN sold = 0 THEN 'no sales' WHEN (available - sold) * {weeks} / sold < 2 THEN 'reorder'
                WHEN (available - sold) * {weeks} / sold > 12 THEN 'overstock' ELSE 'ok' END AS stock_status
    FROM b ORDER BY sku;
"""
P981 = S(
    "981", "sell-through-stock-cover", "Sell-through and Weeks of Cover", "Sell-through và số tuần tồn kho", "medium",
    f"{LUMO[0]} The category manager plans the next purchase from the last 4 full weeks (2 to 29 March 2026). Some products sell out, others sleep in the warehouse.",
    f"{LUMO[1]} Category manager lên kế hoạch nhập hàng dựa trên 4 tuần gần nhất (2 đến 29/3/2026). Có sản phẩm sắp hết, có sản phẩm nằm im trong kho.",
    {"inventory": [("sku", "TEXT", "product code", "mã sản phẩm"), ("category", "TEXT", "category", "ngành hàng"), ("opening_stock", "INTEGER", "units on 2 March, before sales", "số lượng ngày 2/3, trước khi bán"),
                   ("received", "INTEGER", "units received during the 4 weeks", "số lượng nhập trong 4 tuần")],
     "sales": [("sale_date", "DATE", "day", "ngày bán"), ("sku", "TEXT", "product code", "mã sản phẩm"), ("units", "INTEGER", "units sold", "số lượng bán")]},
    _stock,
    ["One row per `sku` of `inventory`, including products without any sale (`units_sold` = 0).", "`sell_through_pct` = units sold / (`opening_stock` + `received`) × 100, 2 decimals.",
     "`weeks_of_cover` = closing stock / average weekly sales, 1 decimal. The average always covers **4 weeks**. NULL when nothing was sold.",
     "`stock_status`: `no sales`, else `reorder` (cover below 2 weeks), `overstock` (above 12 weeks) or `ok`. Compare the unrounded cover."],
    ["Mỗi `sku` trong `inventory` một dòng, kể cả sản phẩm không bán được (`units_sold` = 0).", "`sell_through_pct` = số bán / (`opening_stock` + `received`) × 100, 2 chữ số.",
     "`weeks_of_cover` = tồn cuối kỳ / lượng bán trung bình tuần, 1 chữ số. Trung bình luôn tính trên **4 tuần**. NULL khi không bán được.",
     "`stock_status`: `no sales`, còn lại là `reorder` (dưới 2 tuần), `overstock` (trên 12 tuần) hoặc `ok`. So sánh bằng số chưa làm tròn."],
    [("sku", "product", "sản phẩm"), ("units_sold", "units sold", "số lượng bán"), ("sell_through_pct", "% of available stock sold", "% hàng có sẵn đã bán"), ("weeks_of_cover", "weeks the stock will last", "số tuần tồn kho còn đủ bán"), ("stock_status", "action label", "nhãn hành động")],
    sql(_COVER.format(join="LEFT JOIN", den="available", weeks="4.0")),
    [W("inner_join", "drops the products without sales, the dead stock you are looking for", "làm mất sản phẩm không bán được, đúng nhóm hàng chết cần tìm", sql(_COVER.format(join="JOIN", den="available", weeks="4.0"))),
     W("one_week", "treats the 4-week total as if it were one week", "coi tổng 4 tuần như lượng bán của một tuần", sql(_COVER.format(join="LEFT JOIN", den="available", weeks="1.0")))],
    ["Aggregate `sales` per SKU, then `LEFT JOIN` from `inventory`.", "Closing stock = opening + received − sold.", "Cover = closing stock / (sold / 4). Protect the division with `NULLIF`."],
    ["Gộp `sales` theo SKU rồi `LEFT JOIN` từ `inventory`.", "Tồn cuối = tồn đầu + nhập − bán.", "Cover = tồn cuối / (số bán / 4). Bảo vệ phép chia bằng `NULLIF`."],
    "A product has 95% sell-through. Is that a success or a sign of lost sales? Which data would tell you?", "Một sản phẩm có sell-through 95%. Đó là thành công hay dấu hiệu mất doanh thu vì hết hàng? Dữ liệu nào giúp bạn trả lời?",
    tags=["retail", "inventory", "sell-through"], sort_en="By `sku` A→Z.", sort_vi="Theo `sku` A→Z.")


# ------------------------------------------------------------------ E-commerce 4: mature return rate
def _returns(rng, t):
    orders, rets, k = [], [], 0
    for i in range(1, ri(rng, 55, 75)):
        d = None if rng.random() < 0.06 else date(2026, 4, 1) + timedelta(days=ri(rng, 0, 88))
        orders.append((i, pick(rng, ["Fashion", "Electronics", "Home"]), d))
        if d and rng.random() < 0.3:
            for _ in range(ri(rng, 1, 2)):
                r = d + timedelta(days=ri(rng, 2, 42))
                if r <= date(2026, 6, 30):
                    k += 1
                    rets.append((k, i, r))
    return {"orders": orders, "returns": rets}


_RET = """
    SELECT o.category, COUNT(DISTINCT o.order_id) AS delivered_orders, {num} AS returned_orders,
           ROUND({num} * 100.0 / COUNT(DISTINCT o.order_id), 2) AS return_rate_pct
    FROM orders o LEFT JOIN returns r ON r.order_id = o.order_id {on}
    WHERE o.delivered_date {cond} GROUP BY o.category ORDER BY return_rate_pct DESC, o.category;
"""
_ON = "AND r.return_date <= o.delivered_date + 30"
P982 = S(
    "982", "mature-return-rate", "A Fair Return Rate", "Tỷ lệ hoàn trả công bằng", "hard",
    f"{LUMO[0]} Customers may return a product within 30 days of delivery. Today is 30 June 2026. A colleague reports that returns \"fell sharply in June\". In fact, June customers have not finished their 30 days yet.",
    f"{LUMO[1]} Khách được trả hàng trong 30 ngày kể từ khi nhận. Hôm nay là 30/6/2026. Một đồng nghiệp báo cáo hoàn trả \"giảm mạnh trong tháng 6\". Thực ra khách của tháng 6 chưa đi hết 30 ngày.",
    {"orders": [("order_id", "INTEGER", "order", "đơn hàng"), ("category", "TEXT", "category", "ngành hàng"), ("delivered_date", "DATE", "delivery day, NULL if not delivered", "ngày giao, NULL nếu chưa giao")],
     "returns": [("return_id", "INTEGER", "return parcel", "kiện hàng trả"), ("order_id", "INTEGER", "order; can appear twice (two parcels)", "đơn hàng; có thể xuất hiện hai lần (hai kiện)"), ("return_date", "DATE", "day of the return request", "ngày yêu cầu trả")]},
    _returns,
    ["Keep only **mature** orders: delivered on or before **31 May 2026**, so that all 30 days have passed.", "`returned_orders` = orders with at least one return within 30 days of delivery (day 30 included). Count orders, not parcels.",
     "`return_rate_pct` = `returned_orders` / `delivered_orders` × 100, 2 decimals."],
    ["Chỉ giữ đơn **đã chín** (mature): giao chậm nhất ngày **31/5/2026**, để đủ trọn 30 ngày.", "`returned_orders` = số đơn có ít nhất một lần trả trong 30 ngày kể từ khi giao (tính cả ngày thứ 30). Đếm đơn, không đếm kiện.",
     "`return_rate_pct` = `returned_orders` / `delivered_orders` × 100, 2 chữ số."],
    [("category", "category", "ngành hàng"), ("delivered_orders", "mature delivered orders", "số đơn đã giao và đã chín"), ("returned_orders", "orders returned in time", "số đơn trả đúng hạn"), ("return_rate_pct", "return rate", "tỷ lệ hoàn trả")],
    sql(_RET.format(num="COUNT(DISTINCT r.order_id)", on=_ON, cond="<= DATE '2026-05-31'")),
    [W("immature_orders", "includes June deliveries whose return window is still open", "tính cả đơn giao trong tháng 6 khi cửa sổ trả hàng chưa đóng", sql(_RET.format(num="COUNT(DISTINCT r.order_id)", on=_ON, cond="IS NOT NULL"))),
     W("counts_parcels", "counts return parcels, so an order in two parcels counts twice", "đếm kiện trả nên đơn trả làm hai kiện bị tính hai lần", sql(_RET.format(num="COUNT(r.return_id)", on=_ON, cond="<= DATE '2026-05-31'"))),
     W("late_returns", "also counts returns after day 30", "tính cả lượt trả sau ngày thứ 30", sql(_RET.format(num="COUNT(DISTINCT r.order_id)", on="", cond="<= DATE '2026-05-31'")))],
    ["Choose the population first: orders whose return window is closed.", "Put the 30-day limit in the `ON` clause, so orders without a valid return stay in the denominator.", "Use `COUNT(DISTINCT …)` on both sides."],
    ["Chọn tập đơn trước: các đơn đã đóng cửa sổ trả hàng.", "Đặt điều kiện 30 ngày trong `ON` để đơn không có lượt trả hợp lệ vẫn nằm trong mẫu số.", "Dùng `COUNT(DISTINCT …)` ở cả hai vế."],
    "How would you show June on the chart without misleading anyone?", "Bạn sẽ thể hiện tháng 6 trên biểu đồ thế nào để không gây hiểu nhầm?",
    tags=["ecommerce", "returns", "cohort-maturity"], sort_en="By `return_rate_pct` descending, then `category` A→Z.", sort_vi="Theo `return_rate_pct` giảm dần, rồi `category` A→Z.")


# ------------------------------------------------------------------ Banking 1: CASA
def _casa(rng, t):
    rows, days = [], [date(2026, 1, 15), date(2026, 1, 30), date(2026, 2, 13), date(2026, 2, 27), date(2026, 3, 16), date(2026, 3, 31)]
    for a in range(1, ri(rng, 9, 13)):
        prod = pick(rng, ["current", "demand_savings", "term", "term"])
        bal, closed = ri(rng, 5, 90) * 1000000, pick(rng, [9, 9, 9, 1, 3])
        for i, d in enumerate(days):
            if i < closed:
                rows.append((d, a, prod, bal))
                bal = max(1000000, bal + ri(rng, -12, 14) * 1000000)
    return {"daily_balances": rows}


P983 = S(
    "983", "casa-ratio-month-end", "CASA Ratio at Month End", "Tỷ lệ CASA cuối tháng", "medium",
    f"{SEN[0]} CASA (current account, savings account) is money customers can withdraw at any time. It costs the bank very little interest, so management watches its share of total deposits every month.",
    f"{SEN[1]} CASA (current account, savings account) là tiền gửi khách có thể rút bất cứ lúc nào. Ngân hàng trả lãi rất thấp cho nguồn vốn này, nên ban lãnh đạo theo dõi tỷ trọng của nó trong tổng tiền gửi mỗi tháng.",
    {"daily_balances": [("balance_date", "DATE", "snapshot day (not every day exists)", "ngày chụp số dư (không phải ngày nào cũng có)"), ("account_id", "INTEGER", "account; absent after it is closed", "tài khoản; không còn xuất hiện sau khi đóng"),
                        ("product", "TEXT", "'current', 'demand_savings' or 'term'", "'current', 'demand_savings' hoặc 'term'"), ("balance", "BIGINT", "balance that day (VND)", "số dư ngày đó (VND)")]},
    _casa,
    ["For each month use only the **last snapshot day available** in that month, the same day for all accounts.", "`casa_balance` = `current` + `demand_savings`; `total_deposits` = all products.",
     "`casa_ratio_pct` = `casa_balance` / `total_deposits` × 100, 2 decimals. `month` = first day of the month."],
    ["Mỗi tháng chỉ dùng **ngày chụp cuối cùng có dữ liệu** của tháng đó, chung một ngày cho mọi tài khoản.", "`casa_balance` = `current` + `demand_savings`; `total_deposits` = mọi sản phẩm.",
     "`casa_ratio_pct` = `casa_balance` / `total_deposits` × 100, 2 chữ số. `month` = ngày đầu tháng."],
    [("month", "first day of the month", "ngày đầu tháng"), ("casa_balance", "demand deposits", "tiền gửi không kỳ hạn"), ("total_deposits", "all deposits", "tổng tiền gửi"), ("casa_ratio_pct", "CASA ratio", "tỷ lệ CASA")],
    sql("""
    WITH last_day AS (SELECT MAX(balance_date) AS d FROM daily_balances GROUP BY DATE_TRUNC('month', balance_date))
    SELECT DATE_TRUNC('month', b.balance_date)::date AS month,
           COALESCE(SUM(b.balance) FILTER (WHERE b.product IN ('current', 'demand_savings')), 0) AS casa_balance, SUM(b.balance) AS total_deposits,
           ROUND(COALESCE(SUM(b.balance) FILTER (WHERE b.product IN ('current', 'demand_savings')), 0) * 100.0 / SUM(b.balance), 2) AS casa_ratio_pct
    FROM daily_balances b JOIN last_day l ON l.d = b.balance_date GROUP BY 1 ORDER BY 1;
    """),
    [W("sums_days", "adds the balances of several days: a balance is a stock, not a flow", "cộng số dư nhiều ngày: số dư là số thời điểm, không phải số phát sinh", sql("""
    SELECT DATE_TRUNC('month', balance_date)::date AS month, COALESCE(SUM(balance) FILTER (WHERE product <> 'term'), 0) AS casa_balance, SUM(balance) AS total_deposits,
           ROUND(COALESCE(SUM(balance) FILTER (WHERE product <> 'term'), 0) * 100.0 / SUM(balance), 2) AS casa_ratio_pct
    FROM daily_balances GROUP BY 1 ORDER BY 1;
    """)), W("last_day_per_account", "takes the last day of each account, so closed accounts still count", "lấy ngày cuối của từng tài khoản nên tài khoản đã đóng vẫn bị tính", sql("""
    WITH x AS (SELECT DISTINCT ON (account_id, DATE_TRUNC('month', balance_date)) DATE_TRUNC('month', balance_date)::date AS month, product, balance
               FROM daily_balances ORDER BY account_id, DATE_TRUNC('month', balance_date), balance_date DESC)
    SELECT month, COALESCE(SUM(balance) FILTER (WHERE product <> 'term'), 0) AS casa_balance, SUM(balance) AS total_deposits,
           ROUND(COALESCE(SUM(balance) FILTER (WHERE product <> 'term'), 0) * 100.0 / SUM(balance), 2) AS casa_ratio_pct FROM x GROUP BY month ORDER BY month;
    """))],
    ["Balances are snapshots: never add them over time.", "Find `MAX(balance_date)` per month, then join back to keep one common day.", "Use `FILTER` for the CASA part and divide by all deposits."],
    ["Số dư là ảnh chụp tại một thời điểm: không bao giờ cộng theo thời gian.", "Tìm `MAX(balance_date)` theo tháng rồi join lại để giữ một ngày chung.", "Dùng `FILTER` cho phần CASA rồi chia cho tổng tiền gửi."],
    "CASA rises on the last day of every month and falls three days later. What could explain it, and which metric would be harder to dress up?", "CASA tăng vào ngày cuối mỗi tháng rồi giảm sau ba ngày. Điều gì có thể giải thích, và metric nào khó bị làm đẹp hơn?",
    tags=["banking", "casa", "snapshot"], sort_en="By `month` ascending.", sort_vi="Theo `month` tăng dần.")


# ------------------------------------------------------------------ Banking 2: NPL with the customer rule
def _npl(rng, t):
    rows, n = [], 0
    for c in range(1, ri(rng, 22, 30)):
        for _ in range(ri(rng, 1, 3)):
            n += 1
            rows.append((n, c, pick(rng, ["Mortgage", "Credit card", "Consumer loan"]), ri(rng, 5, 300) * 1000000, pick(rng, [0] * 9 + [5, 15, 45, 90, 91, 120, 200])))
    return {"loans": rows}


P984 = S(
    "984", "npl-ratio-by-product", "NPL Ratio with the Customer Rule", "NPL ratio theo quy tắc khách hàng", "hard",
    f"{SEN[0]} A loan becomes non-performing (NPL) when it is more than 90 days past due. Sen Bank also applies a customer rule: when one loan of a customer is non-performing, **all** loans of that customer are.",
    f"{SEN[1]} Một khoản vay thành nợ xấu (NPL) khi quá hạn trên 90 ngày. Sen Bank còn áp dụng quy tắc theo khách hàng: khi một khoản vay của khách là nợ xấu thì **mọi** khoản vay của khách đó đều là nợ xấu.",
    {"loans": [("loan_id", "INTEGER", "loan", "khoản vay"), ("customer_id", "INTEGER", "borrower", "khách vay"), ("product", "TEXT", "loan product", "sản phẩm vay"),
               ("outstanding", "BIGINT", "principal still owed (VND)", "dư nợ gốc (VND)"), ("days_past_due", "INTEGER", "days past due today", "số ngày quá hạn hôm nay")]},
    _npl,
    ["A loan is non-performing when **any** loan of the same customer has `days_past_due` **greater than 90** (exactly 90 is not).", "`npl_outstanding` = principal of the non-performing loans.", "`npl_ratio_pct` = `npl_outstanding` / `outstanding` × 100, on **money**, not on number of loans, 2 decimals."],
    ["Khoản vay là nợ xấu khi **bất kỳ** khoản vay nào của cùng khách có `days_past_due` **lớn hơn 90** (đúng 90 thì chưa).", "`npl_outstanding` = dư nợ của các khoản nợ xấu.", "`npl_ratio_pct` = `npl_outstanding` / `outstanding` × 100, tính theo **số tiền**, không theo số khoản vay, 2 chữ số."],
    [("product", "loan product", "sản phẩm vay"), ("outstanding", "total principal", "tổng dư nợ"), ("npl_outstanding", "non-performing principal", "dư nợ xấu"), ("npl_ratio_pct", "NPL ratio", "tỷ lệ nợ xấu")],
    sql("""
    WITH c AS (SELECT *, MAX(days_past_due) OVER (PARTITION BY customer_id) AS worst FROM loans)
    SELECT product, SUM(outstanding) AS outstanding, COALESCE(SUM(outstanding) FILTER (WHERE worst > 90), 0) AS npl_outstanding,
           ROUND(COALESCE(SUM(outstanding) FILTER (WHERE worst > 90), 0) * 100.0 / SUM(outstanding), 2) AS npl_ratio_pct
    FROM c GROUP BY product ORDER BY npl_ratio_pct DESC, product;
    """),
    [W("loan_level", "ignores the customer rule", "bỏ qua quy tắc theo khách hàng", sql("""
    SELECT product, SUM(outstanding) AS outstanding, COALESCE(SUM(outstanding) FILTER (WHERE days_past_due > 90), 0) AS npl_outstanding,
           ROUND(COALESCE(SUM(outstanding) FILTER (WHERE days_past_due > 90), 0) * 100.0 / SUM(outstanding), 2) AS npl_ratio_pct FROM loans GROUP BY product ORDER BY npl_ratio_pct DESC, product;
    """)), W("includes_90", "treats exactly 90 days as non-performing", "coi đúng 90 ngày đã là nợ xấu", sql("""
    WITH c AS (SELECT *, MAX(days_past_due) OVER (PARTITION BY customer_id) AS worst FROM loans)
    SELECT product, SUM(outstanding) AS outstanding, COALESCE(SUM(outstanding) FILTER (WHERE worst >= 90), 0) AS npl_outstanding,
           ROUND(COALESCE(SUM(outstanding) FILTER (WHERE worst >= 90), 0) * 100.0 / SUM(outstanding), 2) AS npl_ratio_pct FROM c GROUP BY product ORDER BY npl_ratio_pct DESC, product;
    """)), W("counts_loans", "computes the ratio on the number of loans", "tính tỷ lệ theo số khoản vay", sql("""
    WITH c AS (SELECT *, MAX(days_past_due) OVER (PARTITION BY customer_id) AS worst FROM loans)
    SELECT product, SUM(outstanding) AS outstanding, COALESCE(SUM(outstanding) FILTER (WHERE worst > 90), 0) AS npl_outstanding,
           ROUND(COUNT(*) FILTER (WHERE worst > 90) * 100.0 / COUNT(*), 2) AS npl_ratio_pct FROM c GROUP BY product ORDER BY npl_ratio_pct DESC, product;
    """))],
    ["Compute the worst `days_past_due` per customer with a window function.", "Classify every loan by that worst value.", "Sum money per product, then divide."],
    ["Tính `days_past_due` lớn nhất theo khách bằng window function.", "Phân loại mọi khoản vay theo giá trị xấu nhất đó.", "Cộng số tiền theo sản phẩm rồi mới chia."],
    "The bank lends much more this month and the NPL ratio falls. Did credit quality improve?", "Tháng này ngân hàng cho vay mới rất nhiều và NPL ratio giảm. Chất lượng tín dụng có thật sự tốt lên không?",
    tags=["banking", "npl", "window-function"], sort_en="By `npl_ratio_pct` descending, then `product` A→Z.", sort_vi="Theo `npl_ratio_pct` giảm dần, rồi `product` A→Z.")


# ------------------------------------------------------------------ Banking 3: velocity rule
def _velocity(rng, t):
    rows = []
    for card in range(101, 101 + ri(rng, 6, 9)):
        at = datetime(2026, 5, 4, 8, 0, 0) + timedelta(minutes=ri(rng, 0, 300))
        for _ in range(ri(rng, 1, 3)):
            for _ in range(ri(rng, 1, 7)):
                rows.append([card, at, ri(rng, 2, 90) * 10000, pick(rng, ["approved", "approved", "declined"])])
                at += timedelta(seconds=ri(rng, 40, 260))
            at += timedelta(minutes=ri(rng, 15, 200))
    rows.sort(key=lambda r: (r[1], r[0]))
    return {"card_payments": [(i, *r) for i, r in enumerate(rows, 1)]}


_VEL = """
    WITH w AS (SELECT *, COUNT(*) OVER (PARTITION BY {part} ORDER BY paid_at RANGE BETWEEN INTERVAL '10 minutes' PRECEDING AND CURRENT ROW) AS n FROM card_payments {where})
    SELECT card_id, COUNT(*) AS flagged_payments, MIN(paid_at) AS first_flagged_at, SUM(amount) AS flagged_amount
    FROM w WHERE n >= 4 GROUP BY card_id ORDER BY flagged_payments DESC, card_id;
"""
P985 = S(
    "985", "card-velocity-rule", "A Velocity Rule for Card Fraud", "Luật velocity chống gian lận thẻ", "hard",
    f"{SEN[0]} Fraudsters test a stolen card with many small payments in a few minutes. The fraud team wants a velocity rule: too many attempts on one card in a short time.",
    f"{SEN[1]} Kẻ gian thường thử thẻ đánh cắp bằng nhiều giao dịch nhỏ trong vài phút. Team chống gian lận muốn một luật velocity: quá nhiều lần thử trên một thẻ trong thời gian ngắn.",
    {"card_payments": [("payment_id", "INTEGER", "payment attempt", "lần thanh toán"), ("card_id", "INTEGER", "card", "thẻ"), ("paid_at", "TIMESTAMP", "time of the attempt (unique per card)", "thời điểm thử (không trùng trong một thẻ)"),
                       ("amount", "INTEGER", "amount (VND)", "số tiền (VND)"), ("status", "TEXT", "'approved' or 'declined'", "'approved' hoặc 'declined'")]},
    _velocity,
    ["For each payment, count the attempts of the **same card** in the 10 minutes before it, itself included (exactly 10 minutes counts).", "A payment is **flagged** when that count is **4 or more**. Declined attempts count too: they are part of the attack.",
     "Return only cards with at least one flagged payment. `flagged_amount` = amount of the flagged payments."],
    ["Với mỗi giao dịch, đếm số lần thử của **cùng thẻ** trong 10 phút trước đó, tính cả chính nó (đúng 10 phút vẫn tính).", "Giao dịch bị **gắn cờ** khi số đếm **từ 4 trở lên**. Lần thử bị từ chối vẫn được đếm vì là một phần của đợt tấn công.",
     "Chỉ trả về thẻ có ít nhất một giao dịch bị gắn cờ. `flagged_amount` = tổng tiền của các giao dịch bị gắn cờ."],
    [("card_id", "card", "thẻ"), ("flagged_payments", "payments flagged", "số giao dịch bị gắn cờ"), ("first_flagged_at", "first alert", "thời điểm cảnh báo đầu tiên"), ("flagged_amount", "amount flagged (VND)", "số tiền bị gắn cờ (VND)")],
    sql(_VEL.format(part="card_id", where="")),
    [W("approved_only", "ignores the declined attempts", "bỏ qua các lần thử bị từ chối", sql(_VEL.format(part="card_id", where="WHERE status = 'approved'"))),
     W("fixed_buckets", "uses fixed 10-minute blocks, so an attack across two blocks escapes", "dùng khung 10 phút cố định nên đợt tấn công vắt qua hai khung bị lọt", sql("""
    WITH w AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY card_id, FLOOR(EXTRACT(EPOCH FROM paid_at) / 600) ORDER BY paid_at) AS n FROM card_payments)
    SELECT card_id, COUNT(*) AS flagged_payments, MIN(paid_at) AS first_flagged_at, SUM(amount) AS flagged_amount FROM w WHERE n >= 4 GROUP BY card_id ORDER BY flagged_payments DESC, card_id;
    """))],
    ["A sliding window needs `RANGE BETWEEN INTERVAL '10 minutes' PRECEDING AND CURRENT ROW`.", "Partition by card, order by time.", "Filter the count in an outer query, then group by card."],
    ["Cửa sổ trượt cần `RANGE BETWEEN INTERVAL '10 minutes' PRECEDING AND CURRENT ROW`.", "Partition theo thẻ, sắp theo thời gian.", "Lọc số đếm ở query ngoài rồi mới gom theo thẻ."],
    "Which honest customers could this rule block? How would you measure that before switching it on?", "Luật này có thể chặn nhầm những khách tốt nào? Bạn đo điều đó thế nào trước khi bật luật?",
    tags=["fintech", "fraud", "sliding-window"], sort_en="By `flagged_payments` descending, then `card_id` ascending.", sort_vi="Theo `flagged_payments` giảm dần, rồi `card_id` tăng dần.")


# ------------------------------------------------------------------ Banking 4: score bands
def _score(rng, t):
    apps, perf = [], []
    for i in range(1, ri(rng, 60, 80)):
        s = pick(rng, [550, 600, 650, 700]) if rng.random() < 0.15 else ri(rng, 480, 780)
        ok = rng.random() < min(0.95, max(0.12, (s - 470) / 260))
        apps.append((i, s, "approved" if ok else "rejected"))
        if ok:
            perf.append((i, pick(rng, [6, 9, 12, 14, 18, 24]), pick(rng, [0, 0, 5, 35, 95, 130] if s < 640 else [0, 0, 0, 0, 10, 40, 90])))
    return {"applications": apps, "loan_performance": perf}


_BAND = """
    SELECT CASE WHEN a.score {op} 700 THEN 'A 700+' WHEN a.score {op} 650 THEN 'B 650-699' WHEN a.score {op} 600 THEN 'C 600-649' WHEN a.score {op} 550 THEN 'D 550-599' ELSE 'E below 550' END AS score_band,
           COUNT(*) AS applications, ROUND(COUNT(*) FILTER (WHERE a.decision = 'approved') * 100.0 / COUNT(*), 2) AS approval_rate_pct,
           COUNT(p.app_id) {m} AS mature_loans, ROUND(COUNT(*) FILTER (WHERE p.max_dpd >= 90 {a}) * 100.0 / NULLIF({den}, 0), 2) AS bad_rate_pct
    FROM applications a LEFT JOIN loan_performance p ON p.app_id = a.app_id GROUP BY 1 ORDER BY 1;
"""
_M = "FILTER (WHERE p.months_on_book >= 12)"
P986 = S(
    "986", "score-band-performance", "Does the Credit Score Work?", "Điểm tín dụng có hiệu quả không?", "medium",
    f"{SEN[0]} The risk team approves loans with a credit score. A good score separates borrowers: the higher the band, the lower the bad rate. Prepare the monitoring table.",
    f"{SEN[1]} Team rủi ro duyệt vay dựa trên điểm tín dụng. Một scorecard tốt phải phân tách được khách: nhóm điểm càng cao, bad rate càng thấp. Hãy lập bảng theo dõi.",
    {"applications": [("app_id", "INTEGER", "loan application", "hồ sơ vay"), ("score", "INTEGER", "credit score", "điểm tín dụng"), ("decision", "TEXT", "'approved' or 'rejected'", "'approved' hoặc 'rejected'")],
     "loan_performance": [("app_id", "INTEGER", "approved application", "hồ sơ đã duyệt"), ("months_on_book", "INTEGER", "months since disbursement", "số tháng từ khi giải ngân"), ("max_dpd", "INTEGER", "worst days past due in the first 12 months", "số ngày quá hạn cao nhất trong 12 tháng đầu")]},
    _score,
    ["`score_band`: `A 700+`, `B 650-699`, `C 600-649`, `D 550-599`, `E below 550`.", "`approval_rate_pct` = approved / all applications × 100, 2 decimals.",
     "`mature_loans` = approved loans with at least **12** months on book. Younger loans have not had time to go bad.", "`bad_rate_pct` = mature loans with `max_dpd` ≥ 90 / `mature_loans` × 100, 2 decimals, NULL without mature loans."],
    ["`score_band`: `A 700+`, `B 650-699`, `C 600-649`, `D 550-599`, `E below 550`.", "`approval_rate_pct` = số duyệt / mọi hồ sơ × 100, 2 chữ số.",
     "`mature_loans` = khoản vay đã duyệt có ít nhất **12** tháng tuổi. Khoản vay trẻ hơn chưa đủ thời gian để trở xấu.", "`bad_rate_pct` = khoản vay đã chín có `max_dpd` ≥ 90 / `mature_loans` × 100, 2 chữ số, NULL khi chưa có khoản nào chín."],
    [("score_band", "score band", "nhóm điểm"), ("applications", "applications", "số hồ sơ"), ("approval_rate_pct", "approval rate", "tỷ lệ duyệt"), ("mature_loans", "loans old enough to judge", "khoản vay đủ tuổi để đánh giá"), ("bad_rate_pct", "bad rate", "tỷ lệ nợ xấu")],
    sql(_BAND.format(op=">=", m=_M, a="AND p.months_on_book >= 12", den=f"COUNT(p.app_id) {_M}")),
    [W("immature_loans", "judges loans younger than 12 months", "đánh giá cả khoản vay dưới 12 tháng tuổi", sql(_BAND.format(op=">=", m="", a="", den="COUNT(p.app_id)"))),
     W("bad_over_applications", "divides bad loans by all applications, rejected ones included", "chia nợ xấu cho mọi hồ sơ, kể cả hồ sơ bị từ chối", sql(_BAND.format(op=">=", m=_M, a="AND p.months_on_book >= 12", den="COUNT(*)"))),
     W("band_edges", "puts the scores 550, 600, 650 and 700 in the lower band", "xếp điểm 550, 600, 650, 700 vào nhóm thấp hơn", sql(_BAND.format(op=">", m=_M, a="AND p.months_on_book >= 12", den=f"COUNT(p.app_id) {_M}")))],
    ["`LEFT JOIN` keeps rejected applications for the approval rate.", "Two rates, two denominators: all applications, then mature loans.", "Use `FILTER` for the condition and `NULLIF` for empty bands."],
    ["`LEFT JOIN` giữ lại hồ sơ bị từ chối để tính approval rate.", "Hai tỷ lệ, hai mẫu số: mọi hồ sơ, rồi các khoản vay đã chín.", "Dùng `FILTER` cho điều kiện và `NULLIF` cho nhóm rỗng."],
    "The bad rate of rejected applicants is unknown. Why does that matter when you want to lower the cut-off score?", "Ta không biết bad rate của các hồ sơ bị từ chối. Vì sao điều đó quan trọng khi muốn hạ điểm cut-off?",
    tags=["banking", "scorecard", "bad-rate"], sort_en="By `score_band` A→Z.", sort_vi="Theo `score_band` A→Z.")


# ------------------------------------------------------------------ Supply chain 1: OTIF
def _otif(rng, t):
    orders, lines, ships, k = [], [], [], 0
    for o in range(1, ri(rng, 26, 36)):
        promised = date(2026, 4, 6) + timedelta(days=ri(rng, 0, 20))
        orders.append((o, pick(rng, ["North", "Central", "South"]), promised))
        for ln in range(1, ri(rng, 1, 3) + 1):
            q = ri(rng, 2, 20)
            lines.append((o, ln, q))
            roll = rng.random()
            parts = [] if roll < 0.06 else [(q, -1)] if roll < 0.65 else [(q, 2)] if roll < 0.75 else [(q - 1, 0)] if roll < 0.83 else [(1, -1), (q - 1, 0 if roll < 0.93 else 3)]
            for qty, late in parts:
                k += 1
                ships.append((k, o, ln, promised + timedelta(days=late), qty))
    return {"orders": orders, "order_lines": lines, "shipments": ships}


P987 = S(
    "987", "otif-by-region", "On Time, In Full", "Giao đúng hạn và đủ hàng (OTIF)", "hard",
    f"{VELA[0]} Retail customers measure Vela Express with OTIF: an order counts only when **every** line arrives complete by the promised date. One late box fails the whole order.",
    f"{VELA[1]} Khách hàng bán lẻ đánh giá Vela Express bằng OTIF: một đơn chỉ đạt khi **mọi** dòng hàng đến đủ số lượng, chậm nhất vào ngày đã hẹn. Trễ một thùng là hỏng cả đơn.",
    {"orders": [("order_id", "INTEGER", "order", "đơn hàng"), ("region", "TEXT", "delivery region", "khu vực giao"), ("promised_date", "DATE", "promised date", "ngày hẹn giao")],
     "order_lines": [("order_id", "INTEGER", "order", "đơn hàng"), ("line_no", "INTEGER", "line of the order", "dòng hàng"), ("qty_ordered", "INTEGER", "units ordered", "số lượng đặt")],
     "shipments": [("shipment_id", "INTEGER", "shipment", "chuyến giao"), ("order_id", "INTEGER", "order", "đơn hàng"), ("line_no", "INTEGER", "line delivered; can be split over several shipments", "dòng hàng được giao; có thể chia nhiều chuyến"),
                   ("delivered_date", "DATE", "delivery day", "ngày giao"), ("qty_delivered", "INTEGER", "units delivered", "số lượng giao")]},
    _otif,
    ["A line is good when the units delivered **on or before** `promised_date`, all shipments added, reach `qty_ordered`.", "An order is OTIF only when **all** its lines are good. A line without any shipment fails.", "`otif_pct` = OTIF orders / all orders × 100, 2 decimals."],
    ["Một dòng đạt khi tổng số lượng giao **không trễ hơn** `promised_date`, cộng mọi chuyến, đủ `qty_ordered`.", "Đơn chỉ đạt OTIF khi **mọi** dòng đều đạt. Dòng chưa có chuyến giao nào là không đạt.", "`otif_pct` = số đơn OTIF / mọi đơn × 100, 2 chữ số."],
    [("region", "region", "khu vực"), ("orders", "all orders", "tổng số đơn"), ("otif_orders", "OTIF orders", "số đơn đạt OTIF"), ("otif_pct", "OTIF rate", "tỷ lệ OTIF")],
    sql("""
    WITH line_ok AS (
        SELECT l.order_id, COALESCE(SUM(s.qty_delivered) FILTER (WHERE s.delivered_date <= o.promised_date), 0) >= l.qty_ordered AS ok
        FROM order_lines l JOIN orders o ON o.order_id = l.order_id LEFT JOIN shipments s ON s.order_id = l.order_id AND s.line_no = l.line_no
        GROUP BY l.order_id, l.line_no, l.qty_ordered),
    order_ok AS (SELECT order_id, BOOL_AND(ok) AS ok FROM line_ok GROUP BY order_id)
    SELECT o.region, COUNT(*) AS orders, COUNT(*) FILTER (WHERE k.ok) AS otif_orders, ROUND(COUNT(*) FILTER (WHERE k.ok) * 100.0 / COUNT(*), 2) AS otif_pct
    FROM orders o JOIN order_ok k ON k.order_id = o.order_id GROUP BY o.region ORDER BY otif_pct, o.region;
    """),
    [W("ignores_missing_lines", "an inner join hides the lines that never left the warehouse", "inner join làm mất các dòng chưa từng được giao", sql("""
    WITH line_ok AS (
        SELECT l.order_id, COALESCE(SUM(s.qty_delivered) FILTER (WHERE s.delivered_date <= o.promised_date), 0) >= l.qty_ordered AS ok
        FROM order_lines l JOIN orders o ON o.order_id = l.order_id JOIN shipments s ON s.order_id = l.order_id AND s.line_no = l.line_no
        GROUP BY l.order_id, l.line_no, l.qty_ordered),
    order_ok AS (SELECT order_id, BOOL_AND(ok) AS ok FROM line_ok GROUP BY order_id)
    SELECT o.region, COUNT(*) AS orders, COUNT(*) FILTER (WHERE k.ok) AS otif_orders, ROUND(COUNT(*) FILTER (WHERE k.ok) * 100.0 / COUNT(*), 2) AS otif_pct
    FROM orders o LEFT JOIN order_ok k ON k.order_id = o.order_id GROUP BY o.region ORDER BY otif_pct, o.region;
    """)), W("any_line_ok", "accepts the order as soon as one line is good", "chấp nhận đơn ngay khi có một dòng đạt", sql("""
    WITH line_ok AS (
        SELECT l.order_id, COALESCE(SUM(s.qty_delivered) FILTER (WHERE s.delivered_date <= o.promised_date), 0) >= l.qty_ordered AS ok
        FROM order_lines l JOIN orders o ON o.order_id = l.order_id LEFT JOIN shipments s ON s.order_id = l.order_id AND s.line_no = l.line_no
        GROUP BY l.order_id, l.line_no, l.qty_ordered),
    order_ok AS (SELECT order_id, BOOL_OR(ok) AS ok FROM line_ok GROUP BY order_id)
    SELECT o.region, COUNT(*) AS orders, COUNT(*) FILTER (WHERE k.ok) AS otif_orders, ROUND(COUNT(*) FILTER (WHERE k.ok) * 100.0 / COUNT(*), 2) AS otif_pct
    FROM orders o JOIN order_ok k ON k.order_id = o.order_id GROUP BY o.region ORDER BY otif_pct, o.region;
    """)), W("in_full_only", "checks the quantity but not the date", "chỉ kiểm tra số lượng, bỏ qua ngày giao", sql("""
    WITH line_ok AS (
        SELECT l.order_id, COALESCE(SUM(s.qty_delivered), 0) >= l.qty_ordered AS ok
        FROM order_lines l LEFT JOIN shipments s ON s.order_id = l.order_id AND s.line_no = l.line_no GROUP BY l.order_id, l.line_no, l.qty_ordered),
    order_ok AS (SELECT order_id, BOOL_AND(ok) AS ok FROM line_ok GROUP BY order_id)
    SELECT o.region, COUNT(*) AS orders, COUNT(*) FILTER (WHERE k.ok) AS otif_orders, ROUND(COUNT(*) FILTER (WHERE k.ok) * 100.0 / COUNT(*), 2) AS otif_pct
    FROM orders o JOIN order_ok k ON k.order_id = o.order_id GROUP BY o.region ORDER BY otif_pct, o.region;
    """))],
    ["Go up one grain at a time: shipment, line, order, region.", "At line level sum only the units delivered in time; use a `LEFT JOIN` so undelivered lines give 0.", "`BOOL_AND` answers \"are all lines good?\"."],
    ["Đi lên từng grain một: chuyến giao, dòng hàng, đơn, khu vực.", "Ở mức dòng, chỉ cộng số lượng giao đúng hạn; dùng `LEFT JOIN` để dòng chưa giao cho ra 0.", "`BOOL_AND` trả lời câu hỏi \"mọi dòng đều đạt?\"."],
    "Line-level OTIF is 92% but order-level OTIF is 78%. Explain the gap to a sales director in one sentence.", "OTIF mức dòng là 92% nhưng mức đơn chỉ 78%. Hãy giải thích chênh lệch này cho giám đốc kinh doanh trong một câu.",
    tags=["logistics", "otif", "grain"], sort_en="By `otif_pct` ascending (worst first), then `region` A→Z.", sort_vi="Theo `otif_pct` tăng dần (tệ nhất trước), rồi `region` A→Z.")


# ------------------------------------------------------------------ Supply chain 2: inventory turnover
def _turn(rng, t):
    snaps, sales = [], []
    for cat in ("Beverage", "Snacks", "Household", "Frozen")[: ri(rng, 3, 4)]:
        base = ri(rng, 80, 400)
        for d in (date(2025, 12, 31), date(2026, 1, 31), date(2026, 2, 28), date(2026, 3, 31)):
            snaps.append((d, cat, max(20, base + ri(rng, -60, 60)) * 100000))
        for _ in range(ri(rng, 8, 14)):
            cost = ri(rng, 10, 60) * 1000
            sales.append((date(2025, 12, 20) + timedelta(days=ri(rng, 0, 115)), cat, ri(rng, 40, 400), cost + ri(rng, 3, 20) * 1000, cost))
    return {"stock_snapshots": snaps, "sales": sales}


_TURN = """
    WITH c AS (SELECT category, SUM(units::bigint * {price}) AS cogs FROM sales {where} GROUP BY category),
    i AS (SELECT category, {inv} AS avg_stock FROM stock_snapshots {last} GROUP BY category)
    SELECT i.category, COALESCE(c.cogs, 0) AS cogs, ROUND(i.avg_stock, 0) AS avg_stock_value, ROUND(COALESCE(c.cogs, 0) / i.avg_stock, 2) AS turnover,
           ROUND(90 * i.avg_stock / c.cogs, 1) AS days_on_hand
    FROM i LEFT JOIN c ON c.category = i.category ORDER BY turnover, i.category;
"""
_Q1 = "WHERE sale_date BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'"
P988 = S(
    "988", "inventory-turnover", "Inventory Turnover and Days on Hand", "Vòng quay tồn kho và số ngày tồn", "medium",
    f"{VELA[0]} Vela Express stores goods for a grocery chain. The client asks how fast its money moves through the warehouse in Q1 2026 (90 days).",
    f"{VELA[1]} Vela Express lưu kho cho một chuỗi tạp hóa. Khách hàng muốn biết đồng vốn của họ quay nhanh thế nào qua kho trong quý 1/2026 (90 ngày).",
    {"stock_snapshots": [("snapshot_date", "DATE", "month end, from 31 Dec 2025 to 31 Mar 2026", "cuối tháng, từ 31/12/2025 đến 31/3/2026"), ("category", "TEXT", "category", "ngành hàng"), ("stock_value", "BIGINT", "stock value **at cost** (VND)", "giá trị tồn **theo giá vốn** (VND)")],
     "sales": [("sale_date", "DATE", "day; the table also holds days outside Q1", "ngày bán; bảng có cả ngày ngoài quý 1"), ("category", "TEXT", "category", "ngành hàng"), ("units", "INTEGER", "units sold", "số lượng bán"),
               ("unit_price", "INTEGER", "selling price (VND)", "giá bán (VND)"), ("unit_cost", "INTEGER", "cost price (VND)", "giá vốn (VND)")]},
    _turn,
    ["`cogs` = `units` × `unit_cost` of the sales from 1 January to 31 March 2026.", "`avg_stock_value` = mean of the **four** month-end snapshots (0 decimals in the output).",
     "`turnover` = `cogs` / average stock, 2 decimals; `days_on_hand` = 90 × average stock / `cogs`, 1 decimal. Use the unrounded average."],
    ["`cogs` = `units` × `unit_cost` của các lần bán từ 1/1 đến 31/3/2026.", "`avg_stock_value` = trung bình của **bốn** ảnh chụp cuối tháng (hiển thị 0 chữ số thập phân).",
     "`turnover` = `cogs` / tồn trung bình, 2 chữ số; `days_on_hand` = 90 × tồn trung bình / `cogs`, 1 chữ số. Dùng tồn trung bình chưa làm tròn."],
    [("category", "category", "ngành hàng"), ("cogs", "cost of goods sold", "giá vốn hàng bán"), ("avg_stock_value", "average stock", "tồn kho trung bình"), ("turnover", "times stock is renewed", "số vòng quay"), ("days_on_hand", "days of stock", "số ngày tồn")],
    sql(_TURN.format(price="unit_cost", where=_Q1, inv="AVG(stock_value)", last="")),
    [W("uses_revenue", "divides revenue by stock at cost: two different price levels", "lấy doanh thu chia tồn theo giá vốn: hai mặt bằng giá khác nhau", sql(_TURN.format(price="unit_price", where=_Q1, inv="AVG(stock_value)", last=""))),
     W("closing_stock", "uses only the closing stock", "chỉ dùng tồn cuối kỳ", sql(_TURN.format(price="unit_cost", where=_Q1, inv="AVG(stock_value)", last="WHERE snapshot_date = DATE '2026-03-31'"))),
     W("all_dates", "includes sales outside Q1", "tính cả lượt bán ngoài quý 1", sql(_TURN.format(price="unit_cost", where="", inv="AVG(stock_value)", last="")))],
    ["Aggregate sales and stock separately, then join one row per category.", "Stock is valued at cost, so the numerator must be at cost too.", "Days on hand is turnover seen the other way: 90 / turnover."],
    ["Gộp bán hàng và tồn kho riêng, rồi join một dòng mỗi ngành hàng.", "Tồn kho tính theo giá vốn nên tử số cũng phải theo giá vốn.", "Số ngày tồn là cách nhìn ngược của vòng quay: 90 / turnover."],
    "Would you want the highest possible turnover for every category? What is the risk?", "Bạn có muốn mọi ngành hàng đều có vòng quay cao nhất có thể không? Rủi ro là gì?",
    tags=["supply-chain", "inventory", "turnover"], sort_en="By `turnover` ascending, then `category` A→Z.", sort_vi="Theo `turnover` tăng dần, rồi `category` A→Z.")


# ------------------------------------------------------------------ Supply chain 4: COD reconciliation
def _cod(rng, t):
    dels, rem, k = [], [], 0
    for i in range(1, ri(rng, 40, 55)):
        st = pick(rng, ["delivered"] * 6 + ["returned"])
        amt = ri(rng, 6, 80) * 10000
        dels.append((i, pick(rng, ["FastGo", "ViaPost", "RedVan"]), st, amt))
        roll = rng.random()
        if st == "delivered" and roll < 0.85:
            half = amt // 20000 * 10000
            parts = [amt] if roll < 0.6 else [half, amt - half] if roll < 0.75 else [half]
            for a in parts:
                if a > 0:
                    k += 1
                    rem.append((k, i, a))
    return {"deliveries": dels, "remittances": rem}


P989 = S(
    "989", "cod-reconciliation", "COD Reconciliation by Carrier", "Đối soát COD theo đơn vị vận chuyển", "medium",
    f"{VELA[0]} With cash on delivery (COD), the carrier collects cash at the door and transfers it later, sometimes in parts. Finance wants to know which carrier still holds the money.",
    f"{VELA[1]} Với COD (thu hộ tiền mặt), đơn vị vận chuyển thu tiền tại cửa rồi chuyển lại sau, có khi chia nhiều lần. Finance muốn biết đơn vị nào còn giữ tiền.",
    {"deliveries": [("order_id", "INTEGER", "order", "đơn hàng"), ("carrier", "TEXT", "carrier", "đơn vị vận chuyển"), ("status", "TEXT", "'delivered' or 'returned'", "'delivered' hoặc 'returned'"), ("cod_amount", "INTEGER", "cash to collect at the door (VND)", "tiền cần thu tại cửa (VND)")],
     "remittances": [("remittance_id", "INTEGER", "transfer to Finance", "lần chuyển tiền về Finance"), ("order_id", "INTEGER", "order; can be paid in several transfers", "đơn hàng; có thể chuyển nhiều lần"), ("amount", "INTEGER", "amount transferred (VND)", "số tiền chuyển (VND)")]},
    _cod,
    ["Only `delivered` orders owe money: a returned parcel collects nothing.", "`cod_due` = cash to hand over; `cod_received` = everything transferred for those orders.",
     "`outstanding` = `cod_due` − `cod_received`; `open_orders` = orders not fully paid, including orders without any transfer."],
    ["Chỉ đơn `delivered` mới phải nộp tiền: đơn hoàn về không thu được đồng nào.", "`cod_due` = tiền phải nộp; `cod_received` = toàn bộ tiền đã chuyển cho các đơn đó.",
     "`outstanding` = `cod_due` − `cod_received`; `open_orders` = số đơn chưa nộp đủ, kể cả đơn chưa chuyển lần nào."],
    [("carrier", "carrier", "đơn vị vận chuyển"), ("cod_due", "cash due", "tiền phải nộp"), ("cod_received", "cash received", "tiền đã nhận"), ("outstanding", "still missing", "còn thiếu"), ("open_orders", "orders not fully paid", "số đơn chưa nộp đủ")],
    sql("""
    WITH r AS (SELECT order_id, SUM(amount) AS paid FROM remittances GROUP BY order_id)
    SELECT d.carrier, SUM(d.cod_amount) AS cod_due, SUM(COALESCE(r.paid, 0)) AS cod_received, SUM(d.cod_amount - COALESCE(r.paid, 0)) AS outstanding,
           COUNT(*) FILTER (WHERE COALESCE(r.paid, 0) < d.cod_amount) AS open_orders
    FROM deliveries d LEFT JOIN r ON r.order_id = d.order_id WHERE d.status = 'delivered' GROUP BY d.carrier ORDER BY outstanding DESC, d.carrier;
    """),
    [W("fan_out", "joins transfers row by row: an order paid in two parts owes its amount twice", "join từng lần chuyển: đơn trả hai lần bị tính nợ gấp đôi", sql("""
    SELECT d.carrier, SUM(d.cod_amount) AS cod_due, SUM(COALESCE(r.amount, 0)) AS cod_received, SUM(d.cod_amount - COALESCE(r.amount, 0)) AS outstanding,
           COUNT(*) FILTER (WHERE COALESCE(r.amount, 0) < d.cod_amount) AS open_orders
    FROM deliveries d LEFT JOIN remittances r ON r.order_id = d.order_id WHERE d.status = 'delivered' GROUP BY d.carrier ORDER BY outstanding DESC, d.carrier;
    """)), W("inner_join", "loses the orders that were never paid, the real problem", "làm mất đơn chưa nộp đồng nào, đúng vấn đề cần tìm", sql("""
    WITH r AS (SELECT order_id, SUM(amount) AS paid FROM remittances GROUP BY order_id)
    SELECT d.carrier, SUM(d.cod_amount) AS cod_due, SUM(r.paid) AS cod_received, SUM(d.cod_amount - r.paid) AS outstanding, COUNT(*) FILTER (WHERE r.paid < d.cod_amount) AS open_orders
    FROM deliveries d JOIN r ON r.order_id = d.order_id WHERE d.status = 'delivered' GROUP BY d.carrier ORDER BY outstanding DESC, d.carrier;
    """)), W("includes_returned", "claims cash for returned parcels", "đòi tiền cả đơn đã hoàn về", sql("""
    WITH r AS (SELECT order_id, SUM(amount) AS paid FROM remittances GROUP BY order_id)
    SELECT d.carrier, SUM(d.cod_amount) AS cod_due, SUM(COALESCE(r.paid, 0)) AS cod_received, SUM(d.cod_amount - COALESCE(r.paid, 0)) AS outstanding,
           COUNT(*) FILTER (WHERE COALESCE(r.paid, 0) < d.cod_amount) AS open_orders
    FROM deliveries d LEFT JOIN r ON r.order_id = d.order_id GROUP BY d.carrier ORDER BY outstanding DESC, d.carrier;
    """))],
    ["Sum the transfers per order before joining.", "`LEFT JOIN` from deliveries keeps the unpaid orders.", "An order is open when paid < due, with missing transfers counted as 0."],
    ["Cộng tiền chuyển theo đơn trước khi join.", "`LEFT JOIN` từ deliveries để giữ đơn chưa nộp.", "Đơn còn mở khi đã nộp < phải nộp, chưa có lần chuyển nào thì tính là 0."],
    "Which extra date column would you ask for to separate \"normal delay\" from \"real risk\"?", "Bạn sẽ xin thêm cột ngày nào để tách \"chậm bình thường\" khỏi \"rủi ro thật\"?",
    tags=["logistics", "cod", "reconciliation"], sort_en="By `outstanding` descending, then `carrier` A→Z.", sort_vi="Theo `outstanding` giảm dần, rồi `carrier` A→Z.")

SQL_PROBLEMS = {
    "ecm-business-model": [P980], "ecm-assortment-inventory": [P981], "ecm-returns-sellers": [P982],
    "bnk-business-model": [P983], "bnk-credit-risk": [P984], "bnk-payments-fraud": [P985], "bnk-lending-scorecard": [P986],
    "scm-order-to-delivery": [P987], "scm-inventory-planning": [P988], "scm-transport-cod": [P989],
}
