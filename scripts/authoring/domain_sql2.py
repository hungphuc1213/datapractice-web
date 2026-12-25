# scripts/authoring/domain_sql2.py
"""Domain knowledge courses, second set of SQL problems: sql-978, sql-979, sql-990 … sql-999. Companies and data are invented."""

from __future__ import annotations

from datetime import date, timedelta

from domain_sql import LUMO, SEN, VELA
from kpi_problems import pick, ri
from sql_authoring import S, W, sql


def P(num, slug, title, title_vi, diff, who, ctx, ctx_vi, tables, make, req, req_vi, out, query, wrongs, how, how_vi, ask, ask_vi, tags, sort, sort_vi):
    return S(num, slug, title, title_vi, diff, f"{who[0]} {ctx}", f"{who[1]} {ctx_vi}", tables, make, req, req_vi, out, sql(query),
             [W(n, e, v, sql(q)) for n, e, v, q in wrongs], how, how_vi, ask, ask_vi, tags=tags, sort_en=sort, sort_vi=sort_vi)


# ------------------------------------------------------------------ 990 take rate
def _take(rng, t):
    rows = []
    for i in range(1, ri(rng, 40, 60)):
        m = pick(rng, ["1P", "3P", "3P"])
        rows.append((i, pick(rng, ["Beauty", "Books", "Electronics", "Home"]), m, ri(rng, 5, 120) * 10000, None if m == "1P" else pick(rng, [5, 8, 12, 15]), pick(rng, ["delivered"] * 6 + ["cancelled"])))
    return {"orders": rows}


_TAKE = """
    SELECT category, SUM(amount) AS gmv, ROUND(SUM({rev}), 0) AS platform_revenue,
           ROUND(SUM({rev}) FILTER (WHERE model = '3P') * 100.0 / NULLIF(SUM(amount) FILTER (WHERE {den}), 0), 2) AS take_rate_pct
    FROM orders WHERE status = 'delivered' GROUP BY category ORDER BY category;
"""
_REV = "CASE WHEN model = '1P' THEN amount ELSE amount * commission_pct / 100.0 END"
P990 = P(
    "990", "platform-revenue-take-rate", "Platform Revenue and Take Rate", "Doanh thu nền tảng và take rate", "easy", LUMO,
    "Lumo Mart sells its own goods (1P) and hosts other sellers (3P). For 1P the whole price is revenue; for 3P only the commission is.",
    "Lumo Mart vừa bán hàng của mình (1P) vừa cho seller khác bán (3P). Với 1P, toàn bộ giá bán là doanh thu; với 3P, chỉ hoa hồng là doanh thu.",
    {"orders": [("order_id", "INTEGER", "order", "đơn hàng"), ("category", "TEXT", "category", "ngành hàng"), ("model", "TEXT", "'1P' or '3P'", "'1P' hoặc '3P'"), ("amount", "INTEGER", "order value (VND)", "giá trị đơn (VND)"),
                ("commission_pct", "INTEGER", "commission in %, NULL for 1P", "hoa hồng tính theo %, NULL với 1P"), ("status", "TEXT", "'delivered' or 'cancelled'", "'delivered' hoặc 'cancelled'")]}, _take,
    ["Use `delivered` orders only.", "`platform_revenue` = `amount` for 1P, `amount` × `commission_pct` / 100 for 3P, 0 decimals.", "`take_rate_pct` = 3P commission / **3P** amount × 100, 2 decimals. NULL when the category has no 3P order."],
    ["Chỉ dùng đơn `delivered`.", "`platform_revenue` = `amount` với 1P, `amount` × `commission_pct` / 100 với 3P, 0 chữ số thập phân.", "`take_rate_pct` = hoa hồng 3P / giá trị đơn **3P** × 100, 2 chữ số. NULL khi ngành hàng không có đơn 3P."],
    [("category", "category", "ngành hàng"), ("gmv", "delivered value, 1P + 3P", "giá trị đã giao, 1P + 3P"), ("platform_revenue", "revenue of the platform", "doanh thu của nền tảng"), ("take_rate_pct", "take rate on 3P", "take rate trên 3P")],
    _TAKE.format(rev=_REV, den="model = '3P'"),
    [("all_gmv", "divides the commission by the whole GMV, 1P included", "chia hoa hồng cho toàn bộ GMV, gồm cả 1P", _TAKE.format(rev=_REV, den="TRUE")),
     ("gmv_as_revenue", "books the full 3P price as revenue", "ghi toàn bộ giá trị 3P là doanh thu", _TAKE.format(rev="amount", den="model = '3P'"))],
    ["Filter the status first.", "One `CASE` gives the revenue of a line.", "`FILTER (WHERE model = '3P')` on both parts of the take rate."],
    ["Lọc trạng thái trước.", "Một `CASE` cho ra doanh thu của từng dòng.", "`FILTER (WHERE model = '3P')` ở cả hai vế của take rate."],
    "A category moves from 1P to 3P. GMV stays flat and revenue falls by 80%. Is the business worse?", "Một ngành hàng chuyển từ 1P sang 3P. GMV không đổi còn doanh thu giảm 80%. Kinh doanh có tệ đi không?",
    ["ecommerce", "marketplace", "take-rate"], "By `category` A→Z.", "Theo `category` A→Z.")


# ------------------------------------------------------------------ 991 voucher quality
def _voucher(rng, t):
    rows, i = [], 0
    for c in range(1, ri(rng, 26, 36)):
        d = date(2026, 5, 1) + timedelta(days=ri(rng, 0, 20))
        for _ in range(ri(rng, 1, 4)):
            i += 1
            v = pick(rng, [None, None, "HELLO50", "MAY10", "SHIP0"])
            rows.append((i, c, d, v, {"HELLO50": 50000, "MAY10": 10000, "SHIP0": 25000}.get(v, 0)))
            d += timedelta(days=ri(rng, 1, 12))
    order = list(range(len(rows)))
    rng.shuffle(order)
    return {"orders": [(k + 1, *rows[j][1:]) for k, j in enumerate(order)]}


_VOU = """
    WITH o AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY {by}) AS n FROM orders {inner})
    SELECT voucher_code, COUNT(*) AS orders, COUNT(*) FILTER (WHERE n = 1) AS new_customers,
           ROUND(COUNT(*) FILTER (WHERE n = 1) * 100.0 / COUNT(*), 2) AS new_customer_pct,
           ROUND({cost} / NULLIF(COUNT(*) FILTER (WHERE n = 1), 0), 0) AS cost_per_new_customer
    FROM o WHERE voucher_code IS NOT NULL GROUP BY voucher_code ORDER BY voucher_code;
"""
P991 = P(
    "991", "voucher-new-customers", "Which Voucher Brings New Customers?", "Voucher nào mang về khách mới?", "medium", LUMO,
    "Three vouchers ran in May. The team says each one \"acquired\" hundreds of customers. Many of them had already bought before.",
    "Tháng 5 có ba voucher chạy cùng lúc. Team nói mỗi voucher \"mang về\" hàng trăm khách. Nhiều người trong số đó đã từng mua trước đó.",
    {"orders": [("order_id", "INTEGER", "order (not in date order)", "đơn hàng (không theo thứ tự ngày)"), ("customer_id", "INTEGER", "customer", "khách hàng"), ("order_date", "DATE", "day; at most one order per customer and day", "ngày; mỗi khách tối đa một đơn mỗi ngày"),
                ("voucher_code", "TEXT", "voucher, NULL when none was used", "voucher, NULL khi không dùng"), ("discount", "INTEGER", "voucher cost (VND)", "chi phí voucher (VND)")]}, _voucher,
    ["A customer is new on their **first order by date**, with or without a voucher.", "`new_customers` = orders with this voucher that are the customer's first order; `new_customer_pct` = share of the voucher's orders, 2 decimals.", "`cost_per_new_customer` = **all** the discount given with this voucher / `new_customers`, 0 decimals, NULL when there are none."],
    ["Khách là mới ở **đơn đầu tiên theo ngày**, dù có dùng voucher hay không.", "`new_customers` = số đơn dùng voucher này và là đơn đầu của khách; `new_customer_pct` = tỷ lệ trên số đơn của voucher, 2 chữ số.", "`cost_per_new_customer` = **toàn bộ** tiền giảm của voucher / `new_customers`, 0 chữ số, NULL khi không có khách mới."],
    [("voucher_code", "voucher", "voucher"), ("orders", "orders with the voucher", "số đơn dùng voucher"), ("new_customers", "first orders", "số đơn đầu tiên"), ("new_customer_pct", "% new", "% khách mới"), ("cost_per_new_customer", "VND per new customer", "VND mỗi khách mới")],
    _VOU.format(by="order_date", inner="", cost="SUM(discount) * 1.0"),
    [("first_voucher_order", "ranks only the orders with a voucher, so old customers look new", "chỉ xếp hạng đơn có voucher nên khách cũ trông như khách mới", _VOU.format(by="order_date", inner="WHERE voucher_code IS NOT NULL", cost="SUM(discount) * 1.0")),
     ("orders_by_id", "uses the order number instead of the date", "dùng mã đơn thay cho ngày đặt", _VOU.format(by="order_id", inner="", cost="SUM(discount) * 1.0")),
     ("only_new_cost", "ignores the discount given to existing customers", "bỏ qua tiền giảm cho khách cũ", _VOU.format(by="order_date", inner="", cost="SUM(discount) FILTER (WHERE n = 1) * 1.0"))],
    ["Rank **all** the orders of a customer by date, then filter the vouchers.", "The filter must come after the window function, so use a CTE.", "Everybody's discount is part of the price of the new customers."],
    ["Xếp hạng **mọi** đơn của khách theo ngày, sau đó mới lọc voucher.", "Điều kiện lọc phải đứng sau window function, nên dùng CTE.", "Tiền giảm cho mọi người đều là cái giá để có khách mới."],
    "The cheapest voucher per new customer has the lowest repeat rate. Which one would you keep?", "Voucher rẻ nhất trên mỗi khách mới lại có tỷ lệ mua lại thấp nhất. Bạn sẽ giữ voucher nào?",
    ["promotion", "acquisition", "window-function"], "By `voucher_code` A→Z.", "Theo `voucher_code` A→Z.")


# ------------------------------------------------------------------ 992 lost sales
def _lost(rng, t):
    prod, rows = [], []
    for i in range(1, ri(rng, 6, 9)):
        sku, dem = f"SKU-{i:02d}", ri(rng, 3, 20)
        prod.append((sku, ri(rng, 5, 60) * 10000))
        p = 1.0 if i == 1 else pick(rng, [0, 0.15, 0.4])
        for d in range(14):
            out = rng.random() < p
            rows.append((sku, date(2026, 6, 1) + timedelta(days=d), 0 if out else max(0, dem + ri(rng, -3, 3)) * (0 if rng.random() < 0.1 else 1), 0 if out else 1))
    return {"products": prod, "daily_stock": rows}


_LOST = """
    WITH d AS (SELECT sku, COUNT(*) FILTER (WHERE in_stock = 0) AS days_out, {avg} AS avg_demand FROM daily_stock GROUP BY sku)
    SELECT d.sku, d.days_out, ROUND(d.avg_demand, 2) AS avg_daily_demand, ROUND(d.avg_demand * d.days_out, 1) AS lost_units,
           ROUND(d.avg_demand * d.days_out * p.price, 0) AS lost_revenue
    FROM d JOIN products p ON p.sku = d.sku WHERE d.days_out > 0 ORDER BY lost_revenue DESC NULLS LAST, d.sku;
"""
P992 = P(
    "992", "lost-sales-stockout", "The Price of an Empty Shelf", "Cái giá của kệ hàng trống", "hard", LUMO,
    "When a product is out of stock the sales table shows 0, which looks like no demand. The buyer wants an estimate of the revenue lost from 1 to 14 June 2026.",
    "Khi hết hàng, bảng bán hàng ghi 0, trông như không ai cần. Bộ phận mua hàng muốn ước lượng doanh thu bị mất từ 1 đến 14/6/2026.",
    {"products": [("sku", "TEXT", "product", "sản phẩm"), ("price", "INTEGER", "price (VND)", "giá bán (VND)")],
     "daily_stock": [("sku", "TEXT", "product", "sản phẩm"), ("day", "DATE", "day", "ngày"), ("units_sold", "INTEGER", "units sold; can be 0 even with stock", "số bán; có thể bằng 0 dù còn hàng"), ("in_stock", "INTEGER", "1 = available all day, 0 = out of stock", "1 = có hàng cả ngày, 0 = hết hàng")]}, _lost,
    ["`avg_daily_demand` = average `units_sold` on the days **in stock**, days with 0 sales included, 2 decimals.", "`lost_units` = average demand (not rounded) × days out of stock, 1 decimal; `lost_revenue` = the same × `price`, 0 decimals.",
     "Only products with at least one day out. When a product was **never** in stock the demand is unknown: return NULL, not 0."],
    ["`avg_daily_demand` = trung bình `units_sold` của những ngày **còn hàng**, tính cả ngày bán được 0, 2 chữ số.", "`lost_units` = nhu cầu trung bình (chưa làm tròn) × số ngày hết hàng, 1 chữ số; `lost_revenue` = kết quả đó × `price`, 0 chữ số.",
     "Chỉ lấy sản phẩm hết hàng ít nhất một ngày. Sản phẩm **chưa từng** có hàng thì không biết nhu cầu: trả về NULL, không phải 0."],
    [("sku", "product", "sản phẩm"), ("days_out", "days out of stock", "số ngày hết hàng"), ("avg_daily_demand", "demand per day in stock", "nhu cầu mỗi ngày còn hàng"), ("lost_units", "units not sold", "số lượng mất"), ("lost_revenue", "revenue lost (VND)", "doanh thu mất (VND)")],
    _LOST.format(avg="AVG(units_sold) FILTER (WHERE in_stock = 1)"),
    [("average_all_days", "includes the empty days in the average, which hides the problem", "tính cả ngày hết hàng vào trung bình nên che mất vấn đề", _LOST.format(avg="AVG(units_sold)")),
     ("drops_zero_days", "leaves out days with stock but no sale", "bỏ những ngày còn hàng nhưng không bán được", _LOST.format(avg="AVG(units_sold) FILTER (WHERE units_sold > 0)")),
     ("unknown_as_zero", "shows 0 for a product that was never available", "ghi 0 cho sản phẩm chưa từng có hàng", _LOST.format(avg="COALESCE(AVG(units_sold) FILTER (WHERE in_stock = 1), 0)"))],
    ["`AVG(…) FILTER (WHERE in_stock = 1)` separates the two kinds of zero.", "An average over no row is NULL: let it travel through the formula.", "Join the price last and round once."],
    ["`AVG(…) FILTER (WHERE in_stock = 1)` tách hai loại số 0.", "Trung bình trên không dòng nào là NULL: cứ để nó đi qua công thức.", "Join giá sau cùng và chỉ làm tròn một lần."],
    "Some customers bought another product instead. Is your estimate too high or too low?", "Một số khách đã mua sản phẩm khác thay thế. Ước lượng của bạn đang cao hay thấp hơn thực tế?",
    ["retail", "stockout", "lost-sales"], "By `lost_revenue` descending, NULL last, then `sku` A→Z.", "Theo `lost_revenue` giảm dần, NULL ở cuối, rồi `sku` A→Z.")


# ------------------------------------------------------------------ 993 pareto of return reasons
def _reasons(rng, t):
    rows = [(i, pick(rng, ["Wrong size"] * 7 + ["Damaged"] * 4 + ["Not as described"] * 3 + ["Late"] * 2 + ["Changed mind"] * 2 + [None] * 2), ri(rng, 5, 90) * 10000) for i in range(1, ri(rng, 40, 60))]
    return {"returns": rows}


_PAR = """
    WITH r AS (SELECT {label} AS reason, COUNT(*) AS returns, SUM(refund_amount) AS refunded FROM returns {where} GROUP BY 1)
    SELECT reason, returns, refunded, ROUND(refunded * 100.0 / SUM(refunded) OVER (), 2) AS share_pct,
           ROUND(SUM(refunded) OVER (ORDER BY {order}, reason ROWS UNBOUNDED PRECEDING) * 100.0 / SUM(refunded) OVER (), 2) AS cumulative_pct
    FROM r ORDER BY refunded DESC, reason;
"""
P993 = P(
    "993", "return-reasons-pareto", "Pareto of Return Reasons", "Pareto lý do hoàn trả", "medium", LUMO,
    "The operations team can fix two causes of returns this quarter. A Pareto table shows which ones cost the most money.",
    "Quý này team vận hành chỉ đủ sức xử lý hai nguyên nhân hoàn trả. Bảng Pareto cho biết nguyên nhân nào tốn tiền nhất.",
    {"returns": [("return_id", "INTEGER", "return", "lượt trả"), ("reason", "TEXT", "reason chosen by the customer, can be NULL", "lý do khách chọn, có thể NULL"), ("refund_amount", "INTEGER", "refund (VND)", "tiền hoàn (VND)")]}, _reasons,
    ["Show a missing reason as `Unknown`; do not drop it.", "`share_pct` = share of the total refunded **amount**, 2 decimals.", "`cumulative_pct` = running share from the largest amount to the smallest, 2 decimals. The last row is 100."],
    ["Lý do bị thiếu ghi là `Unknown`, không được bỏ.", "`share_pct` = tỷ trọng trên tổng **số tiền** hoàn, 2 chữ số.", "`cumulative_pct` = tỷ trọng cộng dồn từ số tiền lớn nhất đến nhỏ nhất, 2 chữ số. Dòng cuối bằng 100."],
    [("reason", "reason", "lý do"), ("returns", "number of returns", "số lượt trả"), ("refunded", "amount refunded", "số tiền hoàn"), ("share_pct", "% of the amount", "% số tiền"), ("cumulative_pct", "running %", "% cộng dồn")],
    _PAR.format(label="COALESCE(reason, 'Unknown')", where="", order="refunded DESC"),
    [("drops_unknown", "removes the returns without a reason, so every share is too high", "bỏ lượt trả không có lý do nên mọi tỷ trọng đều cao hơn thật", _PAR.format(label="reason", where="WHERE reason IS NOT NULL", order="refunded DESC")),
     ("running_order", "accumulates in alphabetical order", "cộng dồn theo thứ tự bảng chữ cái", _PAR.format(label="COALESCE(reason, 'Unknown')", where="", order="1"))],
    ["Aggregate first, then use window functions on the small table.", "`SUM(x) OVER ()` is the total, `SUM(x) OVER (ORDER BY …)` the running sum.", "Use the same order in the window and in the final `ORDER BY`."],
    ["Gộp nhóm trước, rồi dùng window function trên bảng nhỏ.", "`SUM(x) OVER ()` là tổng, `SUM(x) OVER (ORDER BY …)` là tổng cộng dồn.", "Thứ tự trong window phải giống `ORDER BY` cuối cùng."],
    "`Unknown` is the third largest reason. What would you change in the return form?", "`Unknown` là lý do lớn thứ ba. Bạn sẽ thay đổi gì trong biểu mẫu trả hàng?",
    ["ecommerce", "returns", "pareto"], "By `refunded` descending, then `reason` A→Z.", "Theo `refunded` giảm dần, rồi `reason` A→Z.")


# ------------------------------------------------------------------ 994 products per customer
def _cross(rng, t):
    cust, acc, k = [], [], 0
    for c in range(1, ri(rng, 26, 36)):
        cust.append((c, pick(rng, ["Mass", "Affluent", "Student"])))
        for _ in range(ri(rng, 0, 4)):
            k += 1
            acc.append((k, c, pick(rng, ["current", "card", "loan", "savings"]), pick(rng, ["active"] * 4 + ["closed"])))
    return {"customers": cust, "accounts": acc}


_CRO = """
    WITH p AS (SELECT customer_id, COUNT({what}) AS n FROM accounts {where} GROUP BY customer_id)
    SELECT c.segment, COUNT(*) AS customers, ROUND(AVG(COALESCE(p.n, 0)), 2) AS products_per_customer,
           ROUND(COUNT(*) FILTER (WHERE COALESCE(p.n, 0) >= 2) * 100.0 / COUNT(*), 2) AS multi_product_pct
    FROM customers c {join} p ON p.customer_id = c.customer_id GROUP BY c.segment ORDER BY c.segment;
"""
P994 = P(
    "994", "products-per-customer", "Products per Customer", "Số sản phẩm trên mỗi khách hàng", "easy", SEN,
    "A customer with three products rarely leaves the bank. Management follows the cross-sell ratio for each segment.",
    "Khách dùng ba sản phẩm hiếm khi rời ngân hàng. Ban lãnh đạo theo dõi tỷ lệ bán chéo của từng phân khúc.",
    {"customers": [("customer_id", "INTEGER", "customer", "khách hàng"), ("segment", "TEXT", "segment", "phân khúc")],
     "accounts": [("account_id", "INTEGER", "account", "tài khoản"), ("customer_id", "INTEGER", "owner", "chủ tài khoản"), ("product", "TEXT", "'current', 'card', 'loan' or 'savings'; a customer can hold several of the same", "'current', 'card', 'loan' hoặc 'savings'; một khách có thể có nhiều tài khoản cùng loại"), ("status", "TEXT", "'active' or 'closed'", "'active' hoặc 'closed'")]}, _cross,
    ["Count **different** products with at least one `active` account. Two cards are one product.", "`products_per_customer` = average over **all** customers of the segment, 2 decimals; a customer without a product counts as 0.", "`multi_product_pct` = share of customers with 2 or more products, 2 decimals."],
    ["Đếm số sản phẩm **khác nhau** có ít nhất một tài khoản `active`. Hai thẻ vẫn là một sản phẩm.", "`products_per_customer` = trung bình trên **mọi** khách của phân khúc, 2 chữ số; khách không có sản phẩm tính là 0.", "`multi_product_pct` = tỷ lệ khách có từ 2 sản phẩm, 2 chữ số."],
    [("segment", "segment", "phân khúc"), ("customers", "customers", "số khách"), ("products_per_customer", "average number of products", "số sản phẩm trung bình"), ("multi_product_pct", "% with 2 or more", "% có từ 2 sản phẩm")],
    _CRO.format(what="DISTINCT product", where="WHERE status = 'active'", join="LEFT JOIN"),
    [("counts_accounts", "counts accounts instead of different products", "đếm số tài khoản thay cho số sản phẩm khác nhau", _CRO.format(what="*", where="WHERE status = 'active'", join="LEFT JOIN")),
     ("inner_join", "loses the customers without any active product", "làm mất khách không có sản phẩm nào đang hoạt động", _CRO.format(what="DISTINCT product", where="WHERE status = 'active'", join="JOIN")),
     ("closed_accounts", "includes closed accounts", "tính cả tài khoản đã đóng", _CRO.format(what="DISTINCT product", where="", join="LEFT JOIN"))],
    ["Count per customer first, average afterwards.", "Start from `customers` with a `LEFT JOIN`.", "`COALESCE(n, 0)` keeps customers without a product in the average."],
    ["Đếm theo từng khách trước, tính trung bình sau.", "Bắt đầu từ `customers` bằng `LEFT JOIN`.", "`COALESCE(n, 0)` giữ khách không có sản phẩm trong phép tính trung bình."],
    "Customers with more products leave less often. Does selling them another product make them stay?", "Khách có nhiều sản phẩm ít rời đi hơn. Vậy bán thêm một sản phẩm có khiến họ ở lại không?",
    ["banking", "cross-sell", "left-join"], "By `segment` A→Z.", "Theo `segment` A→Z.")


# ------------------------------------------------------------------ 995 roll rate
def _roll(rng, t):
    rows = []
    for ln in range(1, ri(rng, 26, 36)):
        dpd = pick(rng, [0, 0, 15, 45, 75])
        for m in (date(2026, 1, 31), date(2026, 2, 28), date(2026, 3, 31), date(2026, 4, 30)):
            rows.append((ln, m, dpd, ri(rng, 5, 80) * 1000000))
            if rng.random() < 0.06:
                break
            r = rng.random()
            if dpd == 0:
                dpd = 15 if r < 0.35 else 0
            else:
                dpd = 0 if r < 0.3 else dpd if r < 0.6 else min(120, dpd + 30)  # cured, unchanged or worse
    return {"loan_status": rows}


_ROLL = """
    WITH b AS (SELECT *, CASE WHEN dpd = 0 THEN '0 current' WHEN dpd <= 30 THEN '1 1-30' WHEN dpd <= 60 THEN '2 31-60' WHEN dpd <= 90 THEN '3 61-90' ELSE '4 90+' END AS bucket,
                      LEAD(dpd) OVER (PARTITION BY loan_id ORDER BY month_end) AS next_dpd FROM loan_status)
    SELECT bucket, SUM(outstanding) AS balance, COALESCE(SUM(outstanding) FILTER (WHERE {worse}), 0) AS rolled_balance,
           ROUND(COALESCE({num} FILTER (WHERE {worse}), 0) * 100.0 / {den}, 2) AS roll_rate_pct
    FROM b WHERE bucket <> '4 90+' {mature} GROUP BY bucket ORDER BY bucket;
"""
_WORSE = "CEIL(next_dpd / 30.0) > CEIL(dpd / 30.0)"
P995 = P(
    "995", "roll-rate", "Roll Rate Between Buckets", "Roll rate giữa các nhóm nợ", "hard", SEN,
    "The collection team wants an early warning: which share of each bucket gets worse during the following month?",
    "Team thu hồi nợ cần tín hiệu sớm: trong mỗi nhóm nợ, bao nhiêu phần trở xấu hơn ở tháng kế tiếp?",
    {"loan_status": [("loan_id", "INTEGER", "loan", "khoản vay"), ("month_end", "DATE", "month end; consecutive until the loan is closed", "cuối tháng; liên tục cho đến khi khoản vay đóng"), ("dpd", "INTEGER", "days past due", "số ngày quá hạn"), ("outstanding", "BIGINT", "outstanding (VND)", "dư nợ (VND)")]}, _roll,
    ["Buckets: `0 current` (0), `1 1-30`, `2 31-60`, `3 61-90`. Loans above 90 days cannot roll further: leave them out.", "Keep only the loan-months that have a **next month** in the data.", "`rolled_balance` = outstanding of the loans in a worse bucket next month (0 when none). `roll_rate_pct` = `rolled_balance` / `balance` × 100, 2 decimals, on the balance of the **starting** month."],
    ["Các nhóm: `0 current` (0), `1 1-30`, `2 31-60`, `3 61-90`. Khoản trên 90 ngày không thể xấu thêm nhóm nào nữa: bỏ ra.", "Chỉ giữ các dòng khoản vay có **tháng kế tiếp** trong dữ liệu.", "`rolled_balance` = dư nợ của khoản vay rơi vào nhóm xấu hơn ở tháng sau (0 khi không có). `roll_rate_pct` = `rolled_balance` / `balance` × 100, 2 chữ số, tính theo dư nợ tháng **bắt đầu**."],
    [("bucket", "starting bucket", "nhóm ban đầu"), ("balance", "outstanding observed", "dư nợ được quan sát"), ("rolled_balance", "outstanding that got worse", "dư nợ trở xấu hơn"), ("roll_rate_pct", "roll rate", "roll rate")],
    _ROLL.format(worse=_WORSE, num="SUM(outstanding)", den="SUM(outstanding)", mature="AND next_dpd IS NOT NULL"),
    [("last_month_included", "keeps the last month, whose future is unknown", "giữ cả tháng cuối, khi tương lai chưa biết", _ROLL.format(worse=_WORSE, num="SUM(outstanding)", den="SUM(outstanding)", mature="")),
     ("counts_loans", "measures the number of loans, not the money", "đo theo số khoản vay thay vì số tiền", _ROLL.format(worse=_WORSE, num="COUNT(*)", den="COUNT(*)", mature="AND next_dpd IS NOT NULL")),
     ("still_late", "counts every loan that is still late, even if its bucket did not change", "tính mọi khoản còn trễ, kể cả khi nhóm nợ không đổi", _ROLL.format(worse="next_dpd > 0", num="SUM(outstanding)", den="SUM(outstanding)", mature="AND next_dpd IS NOT NULL"))],
    ["`LEAD(dpd)` brings next month onto the same row.", "Compare buckets, not days: 10 → 25 days is the same bucket.", "Rows without a next month have no result yet, so exclude them."],
    ["`LEAD(dpd)` đưa tháng sau về cùng dòng.", "So sánh nhóm nợ, không so số ngày: 10 → 25 ngày vẫn cùng nhóm.", "Dòng không có tháng kế tiếp chưa có kết quả nên phải loại."],
    "The 1-30 roll rate doubles while the NPL ratio is stable. When will you see it in the NPL ratio?", "Roll rate của nhóm 1-30 tăng gấp đôi trong khi NPL ratio đứng yên. Khi nào điều đó hiện ra ở NPL ratio?",
    ["banking", "roll-rate", "window-function"], "By `bucket` ascending.", "Theo `bucket` tăng dần.")


# ------------------------------------------------------------------ 996 success rate by bank
def _succ(rng, t):
    rows = []
    for i in range(1, ri(rng, 70, 100)):
        b = pick(rng, ["Bank A", "Bank B", "Bank C"])
        r = rng.random()
        s = "success" if r < (0.6 if b == "Bank B" else 0.82) else "failed"
        rows.append((i, ri(rng, 1, 45), b, s, None if s == "success" else pick(rng, ["timeout", "timeout", "system_error", "insufficient_funds", "wrong_otp"])))
    return {"payments": rows}


_SUC = """
    SELECT bank, COUNT(*) AS attempts, ROUND(COUNT(*) FILTER (WHERE status = 'success') * 100.0 / COUNT(*), 2) AS success_rate_pct,
           ROUND(COUNT(*) FILTER (WHERE {tech}) * 100.0 / {den}, 2) AS technical_fail_pct,
           ROUND(COUNT(DISTINCT order_id) FILTER (WHERE status = 'success') * 100.0 / {orders}, 2) AS order_success_pct
    FROM payments GROUP BY bank ORDER BY success_rate_pct, bank;
"""
_TECH = "failure_reason IN ('timeout', 'system_error')"
P996 = P(
    "996", "payment-success-by-bank", "Payment Success Rate by Bank", "Tỷ lệ thanh toán thành công theo ngân hàng", "easy", SEN,
    "Payments fail for two very different reasons: the customer (no money, wrong code) or the system (timeout, error). Only the second one is ours to repair.",
    "Thanh toán thất bại vì hai loại lý do rất khác nhau: khách hàng (không đủ tiền, sai mã) hoặc hệ thống (timeout, lỗi). Chỉ loại thứ hai là việc ta phải sửa.",
    {"payments": [("payment_id", "INTEGER", "payment attempt", "lần thử thanh toán"), ("order_id", "INTEGER", "order; can be tried several times", "đơn hàng; có thể thử nhiều lần"), ("bank", "TEXT", "bank", "ngân hàng"), ("status", "TEXT", "'success' or 'failed'", "'success' hoặc 'failed'"),
                  ("failure_reason", "TEXT", "'timeout', 'system_error', 'insufficient_funds', 'wrong_otp'; NULL on success", "'timeout', 'system_error', 'insufficient_funds', 'wrong_otp'; NULL khi thành công")]}, _succ,
    ["`success_rate_pct` = successful attempts / **all attempts** × 100, 2 decimals.", "`technical_fail_pct` = attempts failed with `timeout` or `system_error` / **all attempts** × 100, 2 decimals.", "`order_success_pct` = different orders with at least one success at this bank / different orders tried at this bank × 100, 2 decimals."],
    ["`success_rate_pct` = số lần thành công / **mọi lần thử** × 100, 2 chữ số.", "`technical_fail_pct` = số lần thất bại do `timeout` hoặc `system_error` / **mọi lần thử** × 100, 2 chữ số.", "`order_success_pct` = số đơn khác nhau có ít nhất một lần thành công ở ngân hàng này / số đơn khác nhau đã thử ở ngân hàng này × 100, 2 chữ số."],
    [("bank", "bank", "ngân hàng"), ("attempts", "attempts", "số lần thử"), ("success_rate_pct", "success per attempt", "thành công theo lần thử"), ("technical_fail_pct", "our failures", "lỗi hệ thống"), ("order_success_pct", "success per order", "thành công theo đơn")],
    _SUC.format(tech=_TECH, den="COUNT(*)", orders="COUNT(DISTINCT order_id)"),
    [("share_of_failures", "divides technical failures by failures, not by attempts", "chia lỗi hệ thống cho số lần thất bại thay vì mọi lần thử", _SUC.format(tech=_TECH, den="NULLIF(COUNT(*) FILTER (WHERE status = 'failed'), 0)", orders="COUNT(DISTINCT order_id)")),
     ("all_failures", "counts customer failures as technical", "tính lỗi của khách là lỗi hệ thống", _SUC.format(tech="status = 'failed'", den="COUNT(*)", orders="COUNT(DISTINCT order_id)")),
     ("orders_over_attempts", "divides orders by attempts", "chia số đơn cho số lần thử", _SUC.format(tech=_TECH, den="COUNT(*)", orders="COUNT(*)"))],
    ["`COUNT(*) FILTER (WHERE …)` gives each numerator.", "Attempts and orders are two levels: use `COUNT(DISTINCT order_id)` for the second."],
    ["`COUNT(*) FILTER (WHERE …)` cho từng tử số.", "Lần thử và đơn hàng là hai cấp khác nhau: dùng `COUNT(DISTINCT order_id)` cho cấp thứ hai."],
    "Success per attempt falls but success per order is stable. What are customers doing?", "Tỷ lệ theo lần thử giảm nhưng theo đơn vẫn ổn định. Khách hàng đang làm gì?",
    ["payments", "success-rate", "filter"], "By `success_rate_pct` ascending (worst first), then `bank` A→Z.", "Theo `success_rate_pct` tăng dần (tệ nhất trước), rồi `bank` A→Z.")


# ------------------------------------------------------------------ 997 application funnel
def _appl(rng, t):
    rows = []
    for i in range(1, ri(rng, 60, 85)):
        ch = pick(rng, ["Branch", "Mobile app", "Partner"])
        dec = pick(rng, ["approved"] * 5 + ["rejected"] * 3 + ["pending"] * 2)
        d = date(2026, 5, 1) + timedelta(days=ri(rng, 0, 25))
        dis = d + timedelta(days=ri(rng, 1, 9)) if dec == "approved" and rng.random() < 0.7 else None
        rows.append((i, ch, d, dec, ri(rng, 10, 200) * 1000000, dis))
    return {"applications": rows}


_APP = """
    SELECT channel, COUNT(*) AS applications, ROUND(COUNT(*) FILTER (WHERE decision = 'approved') * 100.0 / {dec}, 2) AS approval_rate_pct,
           ROUND(COUNT(disbursed_date) * 100.0 / {app}, 2) AS take_up_rate_pct,
           ROUND(AVG(disbursed_date - applied_date), 1) AS avg_days_to_cash
    FROM applications GROUP BY channel ORDER BY channel;
"""
_DEC, _APR = "NULLIF(COUNT(*) FILTER (WHERE decision <> 'pending'), 0)", "NULLIF(COUNT(*) FILTER (WHERE decision = 'approved'), 0)"
P997 = P(
    "997", "loan-application-funnel", "The Loan Application Funnel", "Phễu hồ sơ vay", "easy", SEN,
    "Sales says the approval rules are too strict. Risk says customers leave after approval because the process is slow. The funnel shows who is right in each channel.",
    "Sales nói điều kiện duyệt quá chặt. Risk nói khách bỏ đi sau khi được duyệt vì quy trình chậm. Phễu hồ sơ sẽ cho biết ai đúng ở từng kênh.",
    {"applications": [("application_id", "INTEGER", "application", "hồ sơ"), ("channel", "TEXT", "channel", "kênh"), ("applied_date", "DATE", "application day", "ngày nộp"), ("decision", "TEXT", "'approved', 'rejected' or 'pending'", "'approved', 'rejected' hoặc 'pending'"),
                      ("amount", "BIGINT", "amount requested (VND)", "số tiền xin vay (VND)"), ("disbursed_date", "DATE", "day the money was paid out, NULL if not", "ngày giải ngân, NULL nếu chưa")]}, _appl,
    ["`approval_rate_pct` = approved / **decided** applications (approved + rejected) × 100, 2 decimals. Pending files are not decided yet.", "`take_up_rate_pct` = disbursed / **approved** × 100, 2 decimals.", "`avg_days_to_cash` = average number of days from application to disbursement, 1 decimal."],
    ["`approval_rate_pct` = số duyệt / số hồ sơ **đã có quyết định** (duyệt + từ chối) × 100, 2 chữ số. Hồ sơ pending chưa có quyết định.", "`take_up_rate_pct` = số giải ngân / số **được duyệt** × 100, 2 chữ số.", "`avg_days_to_cash` = số ngày trung bình từ lúc nộp đến lúc giải ngân, 1 chữ số."],
    [("channel", "channel", "kênh"), ("applications", "applications received", "số hồ sơ nhận"), ("approval_rate_pct", "approval rate", "tỷ lệ duyệt"), ("take_up_rate_pct", "take-up rate", "tỷ lệ nhận vay"), ("avg_days_to_cash", "days to disbursement", "số ngày đến khi giải ngân")],
    _APP.format(dec=_DEC, app=_APR),
    [("pending_in_base", "divides by all applications, pending ones included", "chia cho mọi hồ sơ, gồm cả pending", _APP.format(dec="COUNT(*)", app=_APR)),
     ("take_up_of_all", "divides disbursed loans by all applications", "chia số giải ngân cho mọi hồ sơ", _APP.format(dec=_DEC, app="COUNT(*)"))],
    ["Each step of a funnel is divided by the step before it.", "`COUNT(disbursed_date)` ignores NULL.", "Subtracting two dates in PostgreSQL gives days."],
    ["Mỗi bước của phễu chia cho bước liền trước.", "`COUNT(disbursed_date)` bỏ qua NULL.", "Trừ hai ngày trong PostgreSQL cho ra số ngày."],
    "The channel with the best approval rate has the worst take-up. What would you test?", "Kênh có tỷ lệ duyệt cao nhất lại có take-up thấp nhất. Bạn sẽ thử nghiệm điều gì?",
    ["lending", "funnel", "approval-rate"], "By `channel` A→Z.", "Theo `channel` A→Z.")


# ------------------------------------------------------------------ 998 backlog ageing
def _back(rng, t):
    rows = []
    for i in range(1, ri(rng, 55, 75)):
        p = date(2026, 6, 1) + timedelta(days=ri(rng, 0, 40))
        st = pick(rng, ["delivered"] * 3 + ["in_transit"] * 4 + ["cancelled"])
        rows.append((i, pick(rng, ["Hub East", "Hub North", "Hub South"]), p, st))
    rows.append((len(rows) + 1, "Hub East", date(2026, 6, 30), "in_transit"))
    rows.append((len(rows) + 1, "Hub North", date(2026, 6, 27), "in_transit"))
    return {"orders": rows}


_BAC = """
    WITH o AS (SELECT hub, DATE '2026-06-30' - promised_date AS late FROM orders WHERE {st})
    SELECT hub, COUNT(*) AS open_orders, COUNT(*) FILTER (WHERE late {z} 0) AS not_late, COUNT(*) FILTER (WHERE late > 0 AND late <= 3) AS late_1_3,
           COUNT(*) FILTER (WHERE late > 3) AS late_over_3, ROUND(COUNT(*) FILTER (WHERE late > 0) * 100.0 / COUNT(*), 2) AS late_pct
    FROM o GROUP BY hub ORDER BY late_pct DESC, hub;
"""
P998 = P(
    "998", "late-order-backlog", "Ageing of the Late Backlog", "Tuổi của các đơn đang trễ", "easy", VELA,
    "It is the evening of 30 June 2026. The operations manager wants to see the parcels still on the road, and how late they already are.",
    "Bây giờ là tối 30/6/2026. Quản lý vận hành muốn xem các kiện còn trên đường và chúng đã trễ bao lâu.",
    {"orders": [("order_id", "INTEGER", "order", "đơn hàng"), ("hub", "TEXT", "hub", "hub"), ("promised_date", "DATE", "delivery day promised to the customer", "ngày giao đã hứa với khách"), ("status", "TEXT", "'in_transit', 'delivered' or 'cancelled'", "'in_transit', 'delivered' hoặc 'cancelled'")]}, _back,
    ["Only `in_transit` orders are open.", "Days late = 30 June 2026 − `promised_date`. An order promised for 30 June is **not late** yet.", "Buckets: not late (≤ 0), 1 to 3 days, more than 3 days. `late_pct` = late / open × 100, 2 decimals."],
    ["Chỉ đơn `in_transit` là đơn đang mở.", "Số ngày trễ = 30/6/2026 − `promised_date`. Đơn hẹn đúng ngày 30/6 **chưa trễ**.", "Các nhóm: chưa trễ (≤ 0), 1 đến 3 ngày, trên 3 ngày. `late_pct` = số trễ / số đang mở × 100, 2 chữ số."],
    [("hub", "hub", "hub"), ("open_orders", "orders on the road", "đơn đang đi"), ("not_late", "still in time", "còn kịp"), ("late_1_3", "1 to 3 days late", "trễ 1 đến 3 ngày"), ("late_over_3", "more than 3 days late", "trễ trên 3 ngày"), ("late_pct", "% late", "% trễ")],
    _BAC.format(st="status = 'in_transit'", z="<="),
    [("cancelled_open", "keeps cancelled orders in the backlog", "giữ đơn đã hủy trong danh sách đang mở", _BAC.format(st="status <> 'delivered'", z="<=")),
     ("today_forgotten", "loses the orders promised for today: the buckets do not add up", "làm mất đơn hẹn đúng hôm nay: các nhóm cộng lại không đủ", _BAC.format(st="status = 'in_transit'", z="<"))],
    ["Compute the days late once in a CTE.", "Check that the three buckets add up to `open_orders`."],
    ["Tính số ngày trễ một lần trong CTE.", "Kiểm tra ba nhóm cộng lại bằng `open_orders`."],
    "Tomorrow morning you can call 20 customers. Which orders do you choose?", "Sáng mai bạn chỉ gọi được cho 20 khách. Bạn chọn những đơn nào?",
    ["logistics", "backlog", "ageing"], "By `late_pct` descending, then `hub` A→Z.", "Theo `late_pct` giảm dần, rồi `hub` A→Z.")


# ------------------------------------------------------------------ 999 inventory accuracy
def _count(rng, t):
    rows, k = [], 0
    for z in ("Zone A", "Zone B", "Zone C"):
        for _ in range(ri(rng, 9, 14)):
            k += 1
            s = ri(rng, 10, 200)
            rows.append((k, z, f"SKU-{k:02d}", s, s if rng.random() < 0.55 else max(0, s + ri(rng, -9, 9)), ri(rng, 2, 40) * 10000))
    return {"stock_count": rows}


_CNT = """
    SELECT zone, COUNT(*) AS locations, ROUND(COUNT(*) FILTER (WHERE counted_units = system_units) * 100.0 / COUNT(*), 2) AS accuracy_pct,
           SUM((counted_units - system_units) * unit_cost) AS net_variance, SUM({abs}) AS gross_variance
    FROM stock_count GROUP BY zone ORDER BY {order}, zone;
"""
P999 = P(
    "999", "inventory-accuracy", "Can You Trust the Stock Figures?", "Số liệu tồn kho có đáng tin không?", "easy", VELA,
    "The warehouse was counted by hand last night. The manager is happy because the net difference is almost zero. Pluses and minuses may simply cancel out.",
    "Đêm qua kho được kiểm đếm bằng tay. Quản lý hài lòng vì chênh lệch ròng gần bằng 0. Có thể chỉ là thừa và thiếu triệt tiêu nhau.",
    {"stock_count": [("location_id", "INTEGER", "shelf location", "vị trí kệ"), ("zone", "TEXT", "zone", "khu vực"), ("sku", "TEXT", "product", "sản phẩm"), ("system_units", "INTEGER", "units in the system", "số lượng trên hệ thống"), ("counted_units", "INTEGER", "units counted", "số lượng đếm được"), ("unit_cost", "INTEGER", "cost of one unit (VND)", "giá vốn một đơn vị (VND)")]}, _count,
    ["`accuracy_pct` = locations where both numbers are **equal** / all locations × 100, 2 decimals.", "`net_variance` = sum of (counted − system) × `unit_cost`. It can be negative.", "`gross_variance` = sum of the **absolute** differences × `unit_cost`."],
    ["`accuracy_pct` = số vị trí có hai con số **bằng nhau** / mọi vị trí × 100, 2 chữ số.", "`net_variance` = tổng (đếm được − hệ thống) × `unit_cost`. Có thể âm.", "`gross_variance` = tổng chênh lệch **tuyệt đối** × `unit_cost`."],
    [("zone", "zone", "khu vực"), ("locations", "locations counted", "số vị trí đã đếm"), ("accuracy_pct", "locations without error", "vị trí không sai lệch"), ("net_variance", "net value (VND)", "giá trị ròng (VND)"), ("gross_variance", "absolute value (VND)", "giá trị tuyệt đối (VND)")],
    _CNT.format(abs="ABS(counted_units - system_units) * unit_cost", order="gross_variance DESC"),
    [("abs_of_sum", "takes the absolute value after the sum, so errors cancel out first", "lấy trị tuyệt đối sau khi cộng nên sai lệch đã triệt tiêu trước", _CNT.format(abs="counted_units - system_units) * 0 + ABS(SUM((counted_units - system_units) * unit_cost)", order="gross_variance DESC")),
     ("missing_only", "adds only the missing units", "chỉ cộng phần bị thiếu", _CNT.format(abs="GREATEST(system_units - counted_units, 0) * unit_cost", order="gross_variance DESC"))],
    ["Put `ABS` inside the `SUM`.", "Net tells you the effect on the accounts, gross tells you how reliable the process is."],
    ["Đặt `ABS` bên trong `SUM`.", "Số ròng cho biết ảnh hưởng lên sổ sách, số tuyệt đối cho biết quy trình đáng tin đến đâu."],
    "Two neighbouring shelves have +6 and −6 of similar products. What probably happened?", "Hai kệ cạnh nhau lệch +6 và −6 ở hai sản phẩm giống nhau. Có lẽ chuyện gì đã xảy ra?",
    ["warehouse", "cycle-count", "accuracy"], "By `gross_variance` descending, then `zone` A→Z.", "Theo `gross_variance` giảm dần, rồi `zone` A→Z.")


# ------------------------------------------------------------------ 978 seasonal naive
def _seas(rng, t):
    rows = []
    for sku in ("Fan", "Heater", "Rice", "Tea")[: ri(rng, 3, 4)]:
        base = ri(rng, 80, 300)
        for y in (2025, 2026):
            for m in range(1, 7):
                if y == 2025 and rng.random() < 0.12:
                    continue
                f = {"Fan": 0.4 + m * 0.25, "Heater": 2.0 - m * 0.28}.get(sku, 1.0)
                rows.append((sku, date(y, m, 1), int(base * f * (1.1 if y == 2026 else 1) * (0.85 + 0.3 * float(rng.random())))))
    return {"monthly_sales": rows}


_SEA = """
    WITH f AS (SELECT a.sku, a.month, a.units AS actual, b.units AS forecast FROM monthly_sales a {join} JOIN monthly_sales b
                 ON b.sku = a.sku AND b.month = {prev} WHERE a.month >= DATE '2026-01-01')
    SELECT sku, COUNT(*) AS months_compared, SUM(actual) AS actual_units, SUM(COALESCE(forecast, 0)) AS forecast_units,
           ROUND(SUM(ABS(COALESCE(forecast, 0) - actual)) * 100.0 / SUM(actual), 2) AS wape_pct
    FROM f GROUP BY sku ORDER BY sku;
"""
_YEAR = "(a.month - INTERVAL '1 year')::date"
P978 = P(
    "978", "seasonal-naive-forecast", "Same Month Last Year", "Bằng cùng tháng năm trước", "medium", VELA,
    "Fans sell in summer, heaters in winter. The simplest honest forecast for such products is the same month last year. Measure how good it would have been in 2026.",
    "Quạt bán vào mùa hè, máy sưởi bán vào mùa đông. Cách dự báo đơn giản nhất cho các sản phẩm này là lấy cùng tháng năm trước. Hãy đo xem nó tốt đến đâu trong năm 2026.",
    {"monthly_sales": [("sku", "TEXT", "product", "sản phẩm"), ("month", "DATE", "first day of the month; some months of 2025 are missing", "ngày đầu tháng; năm 2025 thiếu một số tháng"), ("units", "INTEGER", "units sold", "số lượng bán")]}, _seas,
    ["Forecast of a 2026 month = `units` of the **same month in 2025**.", "Keep only the 2026 months that have that value. Do not replace a missing month by 0.", "`wape_pct` = sum of |forecast − actual| / sum of actual × 100 over these months, 2 decimals."],
    ["Dự báo của một tháng 2026 = `units` của **cùng tháng năm 2025**.", "Chỉ giữ các tháng 2026 có giá trị đó. Không thay tháng bị thiếu bằng 0.", "`wape_pct` = tổng |dự báo − thực tế| / tổng thực tế × 100 trên các tháng này, 2 chữ số."],
    [("sku", "product", "sản phẩm"), ("months_compared", "months with a forecast", "số tháng có dự báo"), ("actual_units", "actual", "thực tế"), ("forecast_units", "forecast", "dự báo"), ("wape_pct", "WAPE", "WAPE")],
    _SEA.format(join="", prev=_YEAR),
    [("missing_as_zero", "treats a missing month as a forecast of 0", "coi tháng thiếu dữ liệu là dự báo bằng 0", _SEA.format(join="LEFT", prev=_YEAR)),
     ("previous_month", "uses the month before instead of the same month last year", "dùng tháng liền trước thay cho cùng tháng năm trước", _SEA.format(join="", prev="(a.month - INTERVAL '1 month')::date"))],
    ["Join the table with itself: same `sku`, month minus one year.", "`LAG(units, 12)` would break here because some months are missing.", "Put `ABS` inside the `SUM`."],
    ["Join bảng với chính nó: cùng `sku`, tháng trừ đi một năm.", "`LAG(units, 12)` sẽ sai ở đây vì có tháng bị thiếu.", "Đặt `ABS` bên trong `SUM`."],
    "Sales grow by 10% a year. How would you improve this forecast with one multiplication?", "Doanh số tăng 10% mỗi năm. Làm sao cải thiện dự báo này chỉ bằng một phép nhân?",
    ["forecast", "seasonality", "self-join"], "By `sku` A→Z.", "Theo `sku` A→Z.")


# ------------------------------------------------------------------ 979 last status of a parcel
def _last(rng, t):
    rows, k = [], 0
    for p in range(1, ri(rng, 34, 46)):
        hub = pick(rng, ["Da Nang", "Ha Noi", "Ho Chi Minh"])
        for n in range(1, 4):
            k += 1
            r = rng.random()
            out = "delivered" if r < 0.62 else "failed"
            rows.append((k, p, hub, n, out, None if out == "delivered" else pick(rng, ["no answer", "wrong address", "refused"])))
            if out == "delivered" or rng.random() < 0.15:
                break
    return {"attempts": rows}


_LAS = """
    WITH l AS (SELECT DISTINCT ON (parcel_id) parcel_id, hub, attempt_no, outcome FROM attempts ORDER BY parcel_id, attempt_no {dir})
    SELECT hub, COUNT(*) AS parcels, COUNT(*) FILTER (WHERE outcome = 'delivered') AS delivered,
           COUNT(*) FILTER (WHERE outcome = 'failed' AND attempt_no {op} 3) AS to_return, COUNT(*) FILTER (WHERE outcome = 'failed' AND NOT attempt_no {op} 3) AS to_retry,
           ROUND({avg}, 2) AS attempts_per_parcel
    FROM l GROUP BY hub ORDER BY hub;
"""
P979 = P(
    "979", "parcel-last-status", "Retry or Return?", "Giao lại hay trả về?", "medium", VELA,
    "A parcel gets at most 3 delivery attempts, then it goes back to the seller. Each morning the hub needs three piles: delivered, to try again, to send back.",
    "Mỗi kiện được giao tối đa 3 lần, sau đó trả về seller. Mỗi sáng, hub cần chia ba nhóm: đã giao, giao lại, gửi trả.",
    {"attempts": [("attempt_id", "INTEGER", "attempt", "lần giao"), ("parcel_id", "INTEGER", "parcel", "kiện hàng"), ("hub", "TEXT", "hub", "hub"), ("attempt_no", "INTEGER", "1, 2 or 3", "1, 2 hoặc 3"), ("outcome", "TEXT", "'delivered' or 'failed'", "'delivered' hoặc 'failed'"), ("fail_reason", "TEXT", "reason, NULL when delivered", "lý do, NULL khi giao được")]}, _last,
    ["The status of a parcel is the outcome of its **last** attempt.", "`to_return` = last attempt failed and it was attempt 3; `to_retry` = last attempt failed before attempt 3.", "`attempts_per_parcel` = attempts / parcels, 2 decimals."],
    ["Trạng thái của kiện là kết quả lần giao **cuối cùng**.", "`to_return` = lần cuối thất bại và đó là lần 3; `to_retry` = lần cuối thất bại nhưng chưa đến lần 3.", "`attempts_per_parcel` = số lần giao / số kiện, 2 chữ số."],
    [("hub", "hub", "hub"), ("parcels", "parcels", "số kiện"), ("delivered", "delivered", "đã giao"), ("to_return", "send back", "gửi trả"), ("to_retry", "try again", "giao lại"), ("attempts_per_parcel", "attempts per parcel", "số lần giao mỗi kiện")],
    _LAS.format(dir="DESC", op="=", avg="AVG(attempt_no)"),
    [("first_attempt", "keeps the first attempt instead of the last one", "giữ lần giao đầu thay cho lần cuối", _LAS.format(dir="", op="=", avg="AVG(attempt_no)")),
     ("counts_attempts", "counts failed attempts, not parcels", "đếm số lần thất bại thay vì số kiện", """
    SELECT hub, COUNT(DISTINCT parcel_id) AS parcels, COUNT(*) FILTER (WHERE outcome = 'delivered') AS delivered, COUNT(*) FILTER (WHERE outcome = 'failed' AND attempt_no = 3) AS to_return,
           COUNT(*) FILTER (WHERE outcome = 'failed' AND attempt_no < 3) AS to_retry, ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT parcel_id), 2) AS attempts_per_parcel
    FROM attempts GROUP BY hub ORDER BY hub;
""")],
    ["`DISTINCT ON (parcel_id) … ORDER BY parcel_id, attempt_no DESC` keeps the last row.", "On that row `attempt_no` is also the number of attempts.", "Check: delivered + to_return + to_retry = parcels."],
    ["`DISTINCT ON (parcel_id) … ORDER BY parcel_id, attempt_no DESC` giữ dòng cuối.", "Trên dòng đó, `attempt_no` cũng chính là số lần giao.", "Kiểm tra: delivered + to_return + to_retry = parcels."],
    "\"No answer\" is the main reason. Which small message could save a whole attempt?", "\"No answer\" là lý do chính. Một tin nhắn nhỏ nào có thể tiết kiệm cả một lần giao?",
    ["logistics", "last-mile", "distinct-on"], "By `hub` A→Z.", "Theo `hub` A→Z.")

SQL_PROBLEMS_2 = {
    "ecm-business-model": [P990], "ecm-promotion-basket": [P991], "ecm-assortment-inventory": [P992], "ecm-returns-sellers": [P993],
    "bnk-business-model": [P994], "bnk-credit-risk": [P995], "bnk-payments-fraud": [P996], "bnk-lending-scorecard": [P997],
    "scm-order-to-delivery": [P998], "scm-inventory-planning": [P999], "scm-demand-forecast": [P978], "scm-transport-cod": [P979],
}
