# scripts/authoring/domain_python2.py
"""Domain knowledge courses, second set of pandas problems: python-008 … python-019. Companies and data are invented."""

from __future__ import annotations

import pandas as pd

from domain_python import P, T
from domain_sql import LUMO, SEN, VELA
from kpi_problems import pick, ri


def DF(rows, *cols):
    return pd.DataFrame(rows, columns=list(cols))


def day(s, n):
    return pd.Timestamp(s) + pd.Timedelta(days=int(n))


# ---------------------------------------------------------------- 008 CAC payback
def m8(rng, t):
    ch, mm = [], []
    for c in ("Ads", "Affiliate", "Referral", "TV"):
        n = ri(rng, 200, 900)
        ch.append((c, n * ri(rng, 90, 260) * 1000 if c != "Referral" else n * 40000, n))
        base = 4 if c == "TV" else ri(rng, 45, 90)
        for k in range(1, 7):
            mm.append((c, k, int(n * base * 1000 * (0.9 ** k) * (0.9 + 0.2 * float(rng.random())))))
    mm = [mm[i] for i in rng.permutation(len(mm))]
    return {"channels": DF(ch, "channel", "marketing_cost", "new_customers"), "monthly_margin": DF(mm, "channel", "month_no", "contribution")}


_CAC = """
    def solve(channels, monthly_margin):
        m = monthly_margin.sort_values(["channel", "month_no"]){tail}
        m = m.merge(channels, on="channel")
        m["cum"] = {cum}
        paid = m[m["cum"] >= m["marketing_cost"]].groupby("channel")["month_no"].min()
        total = m.groupby("channel")["contribution"].sum()
        out = channels.copy()
        out["cac"] = (out["marketing_cost"] / out["new_customers"]).round(0)
        out["ltv_6m"] = (out["channel"].map(total) / {den}).round(0)
        out["ltv_to_cac"] = (out["channel"].map(total) / out["marketing_cost"]).round(2)
        out["payback_month"] = out["channel"].map(paid)
        return out[["channel", "cac", "ltv_6m", "ltv_to_cac", "payback_month"]].sort_values("channel")
"""
P8 = P("python-008-cac-payback", "ecm-business-model", "CAC, LTV and Payback", "CAC, LTV và thời gian hoàn vốn", "medium", ["cac", "ltv", "cumsum"], LUMO,
    "A new customer is an investment: Lumo Mart pays today and earns it back over the following months. Compare four channels six months after the January cohort was acquired.",
    "Khách mới là một khoản đầu tư: Lumo Mart trả tiền hôm nay và thu lại dần trong các tháng sau. Hãy so bốn kênh sau sáu tháng kể từ khi có nhóm khách tháng 1.",
    [T("channels", ("channel", "TEXT", "Channel", "Kênh"), ("marketing_cost", "INTEGER", "Cost of the January campaign (VND)", "Chi phí chiến dịch tháng 1 (VND)"), ("new_customers", "INTEGER", "Customers acquired", "Số khách có được")),
     T("monthly_margin", ("channel", "TEXT", "Channel", "Kênh"), ("month_no", "INTEGER", "1 to 6, months after acquisition (rows are not sorted)", "1 đến 6, tháng thứ mấy sau khi có khách (dòng chưa sắp xếp)"), ("contribution", "INTEGER", "Contribution margin of the whole cohort that month (VND)", "Contribution margin của cả nhóm khách trong tháng đó (VND)"))], m8,
    ["`cac` = `marketing_cost` / `new_customers`, 0 decimals.", "`ltv_6m` = contribution of the six months / `new_customers`, 0 decimals; `ltv_to_cac` = six-month contribution / `marketing_cost`, 2 decimals.", "`payback_month` = first month in which the **cumulative** contribution reaches `marketing_cost`; `NaN` when it does not happen within 6 months."],
    ["`cac` = `marketing_cost` / `new_customers`, 0 chữ số.", "`ltv_6m` = contribution của sáu tháng / `new_customers`, 0 chữ số; `ltv_to_cac` = contribution sáu tháng / `marketing_cost`, 2 chữ số.", "`payback_month` = tháng đầu tiên mà contribution **cộng dồn** đạt `marketing_cost`; `NaN` nếu chưa đạt trong 6 tháng."],
    [("channel", "Channel", "Kênh"), ("cac", "Cost per new customer", "Chi phí mỗi khách mới"), ("ltv_6m", "Six-month value per customer", "Giá trị sáu tháng mỗi khách"), ("ltv_to_cac", "Return on the investment", "Tỷ số giá trị trên chi phí"), ("payback_month", "Month the money is back", "Tháng hoàn vốn")],
    "`channel` A → Z", "`channel` A → Z",
    _CAC.format(tail="", cum='m.groupby("channel")["contribution"].cumsum()', den='out["new_customers"]'),
    [("monthly_not_cumulative", "Compares each month alone with the cost", "So từng tháng riêng lẻ với chi phí", _CAC.format(tail="", cum='m["contribution"]', den='out["new_customers"]')),
     ("running_over_channels", "Accumulates across channels, so later channels start with other channels' money", "Cộng dồn xuyên qua các kênh nên kênh sau được hưởng tiền của kênh trước", _CAC.format(tail="", cum='m["contribution"].cumsum()', den='out["new_customers"]')),
     ("monthly_average", "Gives the average month as the six-month value", "Lấy trung bình tháng làm giá trị sáu tháng", _CAC.format(tail="", cum='m.groupby("channel")["contribution"].cumsum()', den='(out["new_customers"] * 6)'))],
    ["Sort by month before `cumsum`.", "Filter the rows where the cost is covered and take the smallest month.", "`map` leaves `NaN` for channels that never pay back."],
    ["Sắp xếp theo tháng trước khi `cumsum`.", "Lọc các dòng đã đủ bù chi phí rồi lấy tháng nhỏ nhất.", "`map` để lại `NaN` cho kênh chưa hoàn vốn."])


# ---------------------------------------------------------------- 009 uplift against baseline
def m9(rng, t):
    rows = []
    for s in ("Store A", "Store B", "Store C")[: ri(rng, 2, 3)]:
        base = ri(rng, 60, 200)
        for d in range(28):
            wk = 1.7 if d % 7 >= 5 else 1.0
            pro = d in (25, 26, 27)
            rows.append((s, day("2026-06-01", d), int(base * wk * (0.9 + 0.2 * float(rng.random())) * ((1.1 + 0.6 * float(rng.random())) if pro else 1)), "yes" if pro else "no"))
    return {"daily_sales": DF(rows, "store", "sale_date", "units", "promo")}


_UPL = """
    def solve(daily_sales):
        d = daily_sales.copy()
        d["dow"] = d["sale_date"].dt.dayofweek
        base = d{f}.groupby({by})["units"].mean().rename("base").reset_index()
        p = d[d["promo"] == "yes"].merge(base, on={by})
        g = p.groupby("store").agg(promo_units=("units", "sum"), baseline_units=("base", "sum"))
        g["incremental_units"] = g["promo_units"] - g["baseline_units"]
        g["uplift_pct"] = (g["incremental_units"] / g["{den}"] * 100).round(2)
        g[["baseline_units", "incremental_units"]] = g[["baseline_units", "incremental_units"]].round(1)
        return g.reset_index().sort_values("store")
"""
_BY = '["store", "dow"]'
P9 = P("python-009-promo-uplift", "ecm-promotion-basket", "Uplift Against a Weekday Baseline", "Uplift so với baseline theo thứ", "medium", ["promotion", "baseline", "groupby"], LUMO,
    "A promotion ran from Friday 26 to Sunday 28 June 2026. Weekends always sell more, so comparing it with an average day would flatter the campaign.",
    "Khuyến mãi chạy từ thứ Sáu 26 đến Chủ nhật 28/6/2026. Cuối tuần lúc nào cũng bán nhiều hơn, nên so với một ngày trung bình sẽ tô hồng chiến dịch.",
    [T("daily_sales", ("store", "TEXT", "Store", "Cửa hàng"), ("sale_date", "DATE", "Day, 1 to 28 June 2026", "Ngày, 1 đến 28/6/2026"), ("units", "INTEGER", "Units sold", "Số lượng bán"), ("promo", "TEXT", "'yes' on promotion days", "'yes' vào ngày khuyến mãi"))], m9,
    ["Baseline of a promotion day = average `units` of the same store on the **same weekday**, using only days **without** promotion.", "`baseline_units` and `promo_units` = sum over the promotion days; `incremental_units` = the difference. Baseline and increment: 1 decimal.", "`uplift_pct` = `incremental_units` / `baseline_units` × 100 (from unrounded values), 2 decimals."],
    ["Baseline của một ngày khuyến mãi = trung bình `units` của cùng cửa hàng vào **cùng thứ trong tuần**, chỉ dùng ngày **không** khuyến mãi.", "`baseline_units` và `promo_units` = tổng trên các ngày khuyến mãi; `incremental_units` = phần chênh lệch. Baseline và phần tăng thêm: 1 chữ số.", "`uplift_pct` = `incremental_units` / `baseline_units` × 100 (từ số chưa làm tròn), 2 chữ số."],
    [("store", "Store", "Cửa hàng"), ("promo_units", "Units on promotion days", "Số bán ngày khuyến mãi"), ("baseline_units", "Expected without promotion", "Dự kiến nếu không khuyến mãi"), ("incremental_units", "Extra units", "Số bán thêm"), ("uplift_pct", "Uplift (%)", "Uplift (%)")],
    "`store` A → Z", "`store` A → Z",
    _UPL.format(f='[d["promo"] == "no"]', by=_BY, den="baseline_units"),
    [("all_days_average", "Uses one average for all weekdays, so the weekend effect is credited to the promotion", "Dùng một trung bình cho mọi thứ nên hiệu ứng cuối tuần bị tính cho khuyến mãi", _UPL.format(f='[d["promo"] == "no"]', by='["store"]', den="baseline_units")),
     ("promo_in_baseline", "Leaves the promotion days in the baseline", "Để ngày khuyến mãi lẫn trong baseline", _UPL.format(f="", by=_BY, den="baseline_units")),
     ("share_of_promo", "Divides by the promotion units", "Chia cho số bán khi khuyến mãi", _UPL.format(f='[d["promo"] == "no"]', by=_BY, den="promo_units"))],
    ["`dt.dayofweek` gives the weekday.", "Build a small baseline table per store and weekday, then merge it on the promotion days.", "Round at the very end."],
    ["`dt.dayofweek` cho biết thứ trong tuần.", "Tạo bảng baseline nhỏ theo cửa hàng và thứ, rồi merge vào các ngày khuyến mãi.", "Chỉ làm tròn ở bước cuối."])


# ---------------------------------------------------------------- 010 FIFO ageing
def m10(rng, t):
    rec, out = [], []
    for i in range(1, ri(rng, 6, 8)):
        s, tot = f"SKU-{i:02d}", 0
        for d in sorted({ri(rng, 0, 175) for _ in range(4)} | {5, 170}):
            q = ri(rng, 20, 90)
            tot += q
            rec.append((s, day("2026-01-01", d), q))
        out.append((s, tot if i == 1 else int(tot * pick(rng, [0, 30, 55, 75]) / 100)))
    rec = [rec[i] for i in rng.permutation(len(rec))]
    return {"receipts": DF(rec, "sku", "received_date", "units"), "sales": DF(out, "sku", "units_sold")}


_FIFO = """
    def solve(receipts, sales):
        r = receipts.sort_values(["sku", "received_date"], ascending=[True, {asc}]).merge(sales, on="sku")
        r["cum"] = r.groupby("sku")["units"].cumsum()
        r["left"] = (r["cum"] - r["units_sold"]).clip(lower=0)
        r["left"] = np.minimum(r["left"], r["units"])
        age = (pd.Timestamp("2026-06-30") - r["received_date"]).dt.days
        r["d0"] = r["left"].where(age <= 60, 0)
        r["d61"] = r["left"].where((age > 60) & (age <= 120), 0)
        r["d121"] = r["left"].where(age > 120, 0)
        g = r.groupby("sku")[["left", "d0", "d61", "d121"]].sum()
        g.columns = ["stock_units", "age_0_60", "age_61_120", "age_over_120"]
        g["old_stock_pct"] = (g["age_over_120"] / g["stock_units"]{z} * 100).round(2)
        return g.reset_index().sort_values("sku")
"""
P10 = P("python-010-stock-ageing-fifo", "ecm-assortment-inventory", "How Old Is the Stock? (FIFO)", "Hàng tồn đã bao nhiêu tuổi? (FIFO)", "hard", ["fifo", "ageing", "cumsum"], LUMO,
    "Finance must write down old stock. The system knows when goods arrived and how many units were sold, but not which ones are left. With FIFO (first in, first out), the oldest units leave first.",
    "Finance phải giảm giá trị hàng tồn lâu. Hệ thống biết ngày nhập và tổng số đã bán, nhưng không biết còn lại những cái nào. Theo FIFO (nhập trước, xuất trước), hàng cũ nhất ra trước.",
    [T("receipts", ("sku", "TEXT", "Product", "Sản phẩm"), ("received_date", "DATE", "Day received (rows are not sorted)", "Ngày nhập (dòng chưa sắp xếp)"), ("units", "INTEGER", "Units received", "Số lượng nhập")),
     T("sales", ("sku", "TEXT", "Product", "Sản phẩm"), ("units_sold", "INTEGER", "Units sold from 1 January to 30 June 2026", "Tổng số bán từ 1/1 đến 30/6/2026"))], m10,
    ["The units sold come from the **oldest** receipts first. There was no stock before 1 January.", "Age on **30 June 2026**: `age_0_60` (≤ 60 days), `age_61_120` (61 to 120), `age_over_120` (more than 120). All in units.", "`old_stock_pct` = `age_over_120` / `stock_units` × 100, 2 decimals; `NaN` when no stock is left. Keep that product in the result."],
    ["Số đã bán được lấy từ các lô nhập **cũ nhất** trước. Trước ngày 1/1 không có tồn kho.", "Tuổi tính đến **30/6/2026**: `age_0_60` (≤ 60 ngày), `age_61_120` (61 đến 120), `age_over_120` (trên 120). Đều tính bằng số lượng.", "`old_stock_pct` = `age_over_120` / `stock_units` × 100, 2 chữ số; `NaN` khi không còn tồn. Vẫn giữ sản phẩm đó trong kết quả."],
    [("sku", "Product", "Sản phẩm"), ("stock_units", "Units left", "Số lượng còn lại"), ("age_0_60", "0 to 60 days", "0 đến 60 ngày"), ("age_61_120", "61 to 120 days", "61 đến 120 ngày"), ("age_over_120", "More than 120 days", "Trên 120 ngày"), ("old_stock_pct", "% older than 120 days", "% trên 120 ngày")],
    "`sku` A → Z", "`sku` A → Z",
    _FIFO.format(asc="True", z=".replace(0, np.nan)"),
    [("lifo", "Consumes the newest receipts first (LIFO)", "Trừ lô mới nhất trước (LIFO)", _FIFO.format(asc="False", z=".replace(0, np.nan)")),
     ("ignores_sales", "Ages everything that was received, sold or not", "Tính tuổi mọi thứ đã nhập, dù đã bán hay chưa", _FIFO.format(asc="True", z=".replace(0, np.nan)").replace('r["cum"] - r["units_sold"]', 'r["cum"]'))],
    ["Cumulative receipts (oldest first) − units sold = units left up to this receipt.", "Clip that number between 0 and the size of the receipt.", "Spread the remaining units over the age buckets, then sum per product."],
    ["Nhập cộng dồn (cũ nhất trước) − số đã bán = số còn lại tính đến lô này.", "Chặn số đó trong khoảng từ 0 đến số lượng của lô.", "Chia số còn lại vào các nhóm tuổi rồi cộng theo sản phẩm."])


# ---------------------------------------------------------------- 011 true margin after returns
def m11(rng, t):
    items, ret, k = [], [], 0
    prods = [("Dress", 420, 0.35), ("Shoes", 780, 0.25), ("T-shirt", 180, 0.08), ("Jacket", 950, 0.3), ("Socks", 60, 0.03)][: ri(rng, 4, 5)]
    for n, price, rr in prods:
        for _ in range(ri(rng, 16, 26)):
            k += 1
            items.append((k, n, price * 1000, int(price * 0.62) * 1000, 25000))
            if rng.random() < rr or (n == "Dress" and k <= 3):
                ret.append((k, 30000, "yes" if rng.random() < 0.6 else "no"))
    return {"order_items": DF(items, "item_id", "product", "price", "unit_cost", "shipping_cost"), "returns": DF(ret, "item_id", "return_cost", "resellable")}


_TM = """
    def solve(order_items, returns):
        d = order_items.merge(returns, on="item_id", how="{how}")
        back = d["resellable"].notna()
        d["gross"] = d["price"] - d["unit_cost"] - d["shipping_cost"]
        lost_goods = d["unit_cost"].where({lost}, 0)
        d["net"] = np.where(back, -d["shipping_cost"] - {rc} - lost_goods, d["gross"])
        d["back"] = back.astype(int)
        g = d.groupby("product").agg(items=("item_id", "count"), return_rate_pct=("back", "mean"), margin_before=("gross", "sum"), margin_after=("net", "sum"))
        g["return_rate_pct"] = (g["return_rate_pct"] * 100).round(2)
        g["margin_after"] = g["margin_after"].astype("int64")
        g["profit_per_item"] = (g["margin_after"] / g["items"]).round(0)
        return g.reset_index().sort_values(["profit_per_item", "product"])
"""
P11 = P("python-011-margin-after-returns", "ecm-returns-sellers", "Margin After Returns", "Lợi nhuận sau hoàn trả", "medium", ["returns", "margin", "np-where"], LUMO,
    "A best-seller with many returns can earn less than a modest product that stays with the customer. Compute what each product really leaves.",
    "Một sản phẩm bán chạy nhưng bị trả nhiều có thể lãi ít hơn một sản phẩm bình thường mà khách giữ lại. Hãy tính số tiền thật sự còn lại của từng sản phẩm.",
    [T("order_items", ("item_id", "INTEGER", "Item sold", "Món hàng đã bán"), ("product", "TEXT", "Product", "Sản phẩm"), ("price", "INTEGER", "Price paid (VND)", "Giá khách trả (VND)"), ("unit_cost", "INTEGER", "Cost of the item", "Giá vốn"), ("shipping_cost", "INTEGER", "Outbound shipping", "Phí giao đi")),
     T("returns", ("item_id", "INTEGER", "Item returned", "Món bị trả"), ("return_cost", "INTEGER", "Shipping back and inspection", "Phí gửi về và kiểm hàng"), ("resellable", "TEXT", "'yes' = back on the shelf, 'no' = lost", "'yes' = bán lại được, 'no' = bỏ đi"))], m11,
    ["`margin_before` = sum of price − cost − shipping, as if nothing came back.", "A returned item is refunded in full, so it brings no revenue. It costs `shipping_cost` + `return_cost`, plus `unit_cost` **only when it cannot be resold**.", "`margin_after` = sum with that rule. `return_rate_pct` = returned / sold items × 100, 2 decimals. `profit_per_item` = `margin_after` / items sold, 0 decimals."],
    ["`margin_before` = tổng giá bán − giá vốn − ship, như thể không món nào bị trả.", "Món bị trả được hoàn tiền toàn bộ nên không có doanh thu. Nó tốn `shipping_cost` + `return_cost`, cộng `unit_cost` **chỉ khi không bán lại được**.", "`margin_after` = tổng theo quy tắc đó. `return_rate_pct` = số món trả / số món bán × 100, 2 chữ số. `profit_per_item` = `margin_after` / số món bán, 0 chữ số."],
    [("product", "Product", "Sản phẩm"), ("items", "Items sold", "Số món bán"), ("return_rate_pct", "Return rate (%)", "Tỷ lệ hoàn trả (%)"), ("margin_before", "Margin before returns (VND)", "Lợi nhuận trước hoàn trả (VND)"), ("margin_after", "Margin after returns (VND)", "Lợi nhuận sau hoàn trả (VND)"), ("profit_per_item", "Per item sold (VND)", "Mỗi món bán (VND)")],
    "`profit_per_item` ascending (worst first), then `product` A → Z", "`profit_per_item` tăng dần (tệ nhất trước), rồi `product` A → Z",
    _TM.format(how="left", lost='d["resellable"] == "no"', rc='d["return_cost"]'),
    [("always_lost", "Writes off every returned item, even the ones back on the shelf", "Xóa sổ mọi món bị trả, kể cả món bán lại được", _TM.format(how="left", lost="back", rc='d["return_cost"]')),
     ("free_returns", "Forgets the cost of the way back", "Quên chi phí chiều về", _TM.format(how="left", lost='d["resellable"] == "no"', rc="0")),
     ("returned_only", "An inner merge keeps only the returned items", "Inner merge chỉ giữ lại món bị trả", _TM.format(how="inner", lost='d["resellable"] == "no"', rc='d["return_cost"]'))],
    ["Left merge: items without a return get `NaN`.", "Write one formula for kept items and one for returned items, then choose with `np.where`.", "Divide by all items sold."],
    ["Left merge: món không bị trả nhận `NaN`.", "Viết một công thức cho món được giữ, một cho món bị trả, rồi chọn bằng `np.where`.", "Chia cho mọi món đã bán."])


# ---------------------------------------------------------------- 012 average daily balance
def m12(rng, t):
    rows = []
    for a in range(1, ri(rng, 6, 9)):
        rows.append((a, day("2026-05-20", ri(rng, 0, 8)), ri(rng, 5, 80) * 1000000))
        for d in sorted({ri(rng, 1, 29) for _ in range(ri(rng, 1, 4))}):
            rows.append((a, day("2026-06-01", d), ri(rng, 0, 90) * 1000000))
    rows = [rows[i] for i in rng.permutation(len(rows))]
    return {"balance_changes": DF(rows, "account_id", "change_date", "balance")}


_ADB = """
    def solve(balance_changes):
        days = pd.date_range("2026-06-01", "2026-06-30")
        w = balance_changes.pivot(index="change_date", columns="account_id", values="balance")
        w = w.reindex(w.index.union(days)).sort_index(){fill}.loc[days]
        out = pd.DataFrame({{"average_balance": {avg}, "month_end_balance": w.iloc[-1]}})
        out["average_balance"] = out["average_balance"].round(0)
        out["interest"] = (out["average_balance"] * 0.024 * 30 / 365).round(0)
        out.index.name = "account_id"
        return out.reset_index().sort_values("account_id")
"""
P12 = P("python-012-average-daily-balance", "bnk-business-model", "Average Daily Balance", "Số dư bình quân ngày", "hard", ["time-series", "ffill", "balance"], SEN,
    "Interest is paid on the average daily balance, not on the last day. The core system stores a row only when a balance **changes**, so most days are missing.",
    "Tiền lãi được trả theo số dư bình quân ngày, không theo ngày cuối. Hệ thống chỉ lưu một dòng khi số dư **thay đổi**, nên phần lớn các ngày bị thiếu.",
    [T("balance_changes", ("account_id", "INTEGER", "Account", "Tài khoản"), ("change_date", "DATE", "Day of the change; at most one per account and day", "Ngày thay đổi; mỗi tài khoản tối đa một dòng mỗi ngày"), ("balance", "INTEGER", "Balance at the end of that day; it stays the same until the next change (VND)", "Số dư cuối ngày đó; giữ nguyên đến lần thay đổi tiếp theo (VND)"))], m12,
    ["Rebuild the balance of every day from **1 to 30 June 2026**. The balance on 1 June comes from the last change in May.", "`average_balance` = mean of the 30 daily balances, 0 decimals; `month_end_balance` = balance on 30 June.", "`interest` = `average_balance` × 2.4% × 30 / 365, 0 decimals."],
    ["Dựng lại số dư của từng ngày từ **1 đến 30/6/2026**. Số dư ngày 1/6 lấy từ lần thay đổi cuối trong tháng 5.", "`average_balance` = trung bình của 30 số dư ngày, 0 chữ số; `month_end_balance` = số dư ngày 30/6.", "`interest` = `average_balance` × 2,4% × 30 / 365, 0 chữ số."],
    [("account_id", "Account", "Tài khoản"), ("average_balance", "Average daily balance (VND)", "Số dư bình quân ngày (VND)"), ("month_end_balance", "Balance on 30 June (VND)", "Số dư ngày 30/6 (VND)"), ("interest", "Interest of June (VND)", "Tiền lãi tháng 6 (VND)")],
    "`account_id` ascending", "`account_id` tăng dần",
    _ADB.format(fill=".ffill()", avg="w.mean()"),
    [("mean_of_changes", "Averages the rows that exist, so a balance held 20 days weighs as much as one held 1 day", "Lấy trung bình các dòng có sẵn nên số dư giữ 20 ngày nặng bằng số dư giữ 1 ngày", """
    def solve(balance_changes):
        b = balance_changes.sort_values("change_date")
        g = b.groupby("account_id")["balance"]
        out = pd.DataFrame({"average_balance": g.mean().round(0), "month_end_balance": g.last()})
        out["interest"] = (out["average_balance"] * 0.024 * 30 / 365).round(0)
        return out.reset_index()
"""), ("month_end_for_all", "Pays interest on the last balance", "Trả lãi theo số dư cuối tháng", _ADB.format(fill=".ffill()", avg="w.iloc[-1]")),
     ("backward_fill", "Fills backwards: a deposit counts before it was made", "Điền ngược: tiền gửi được tính trước cả ngày gửi", _ADB.format(fill=".bfill().ffill()", avg="w.mean()"))],
    ["Pivot: one column per account, one row per change day.", "Add all the days of June to the index, sort, then `ffill()`.", "Cut out June **after** the fill, otherwise the May balance is lost."],
    ["Pivot: mỗi tài khoản một cột, mỗi ngày thay đổi một dòng.", "Thêm đủ các ngày của tháng 6 vào index, sắp xếp rồi `ffill()`.", "Cắt lấy tháng 6 **sau khi** điền, nếu không sẽ mất số dư của tháng 5."])


# ---------------------------------------------------------------- 013 DPD from payments
def m13(rng, t):
    due, pay = [], []
    for ln in range(1, ri(rng, 12, 17)):
        amt, d0, n = ri(rng, 10, 40) * 100000, ri(rng, 1, 25), 5
        for k in range(n):
            due.append((ln, k + 1, pd.Timestamp(2026, 2 + k, d0), amt))
        total = amt * n if ln == 1 else int(amt * pick(rng, [1, 2, 2.5, 3, 3.5, 4, 5]))
        while total > 0 and ln != 2:
            p = min(total, int(amt * pick(rng, [0.5, 1, 1.5])))
            pay.append((ln, day("2026-02-01", ri(rng, 0, 145)), p))
            total -= p
    return {"schedule": DF(due, "loan_id", "instalment_no", "due_date", "amount_due"), "payments": DF(pay, "loan_id", "paid_date", "amount")}


_DPD = """
    def solve(schedule, payments):
        today = pd.Timestamp("2026-06-30")
        s = schedule{due}.sort_values(["loan_id", "instalment_no"]).copy()
        s["cum_due"] = s.groupby("loan_id")["amount_due"].cumsum()
        paid = payments.groupby("loan_id")["amount"].sum()
        s["paid"] = s["loan_id"].map(paid).fillna(0)
        late = s[{late}]
        oldest = late.groupby("loan_id")["due_date"].{which}()
        g = s.groupby("loan_id").agg(due=("amount_due", "sum"), paid_amount=("paid", "first"))
        out = pd.DataFrame({{"overdue_amount": (g["due"] - g["paid_amount"]).clip(lower=0).astype("int64")}})
        out["dpd"] = (today - oldest).dt.days.reindex(out.index).fillna(0).astype(int)
        out["risk_group"] = np.select([out["dpd"] == 0, out["dpd"] <= 30, out["dpd"] <= 90], ["current", "1-30", "31-90"], "90+")
        return out.reset_index().sort_values(["dpd", "loan_id"], ascending=[False, True])
"""
P13 = P("python-013-days-past-due", "bnk-credit-risk", "Computing Days Past Due", "Tính số ngày quá hạn (DPD)", "hard", ["dpd", "allocation", "cumsum"], SEN,
    "DPD does not come ready-made. It must be derived from the repayment schedule and the payments, where each payment first covers the oldest unpaid instalment.",
    "DPD không có sẵn. Phải suy ra từ lịch trả nợ và các khoản đã trả, trong đó mỗi khoản trả sẽ bù cho kỳ nợ lâu nhất chưa thanh toán.",
    [T("schedule", ("loan_id", "INTEGER", "Loan", "Khoản vay"), ("instalment_no", "INTEGER", "1 to 5", "1 đến 5"), ("due_date", "DATE", "Due day", "Ngày đến hạn"), ("amount_due", "INTEGER", "Amount of the instalment (VND)", "Số tiền của kỳ (VND)")),
     T("payments", ("loan_id", "INTEGER", "Loan", "Khoản vay"), ("paid_date", "DATE", "Payment day, all before 30 June 2026", "Ngày trả, đều trước 30/6/2026"), ("amount", "INTEGER", "Amount paid; can cover part of an instalment or several (VND)", "Số tiền trả; có thể chỉ đủ một phần hoặc đủ nhiều kỳ (VND)"))], m13,
    ["As of **30 June 2026**, all five instalments are due. Payments cover the oldest instalment first.", "`overdue_amount` = total due − total paid (0 when fully paid). A loan may have no payment at all.", "`dpd` = days from the due date of the **oldest instalment not fully covered** to 30 June; 0 when nothing is overdue. `risk_group`: `current` (0), `1-30`, `31-90`, `90+`."],
    ["Tính đến **30/6/2026**, cả năm kỳ đều đã đến hạn. Tiền trả bù cho kỳ lâu nhất trước.", "`overdue_amount` = tổng phải trả − tổng đã trả (0 khi đã trả đủ). Có khoản vay chưa trả lần nào.", "`dpd` = số ngày từ hạn của **kỳ lâu nhất chưa được bù đủ** đến 30/6; 0 khi không còn nợ quá hạn. `risk_group`: `current` (0), `1-30`, `31-90`, `90+`."],
    [("loan_id", "Loan", "Khoản vay"), ("overdue_amount", "Amount overdue (VND)", "Số tiền quá hạn (VND)"), ("dpd", "Days past due", "Số ngày quá hạn"), ("risk_group", "Risk group", "Nhóm rủi ro")],
    "`dpd` descending, then `loan_id` ascending", "`dpd` giảm dần, rồi `loan_id` tăng dần",
    _DPD.format(due="", late='s["cum_due"] > s["paid"]', which="min"),
    [("newest_instalment", "Counts from the newest unpaid instalment, which makes every loan look better", "Đếm từ kỳ chưa trả mới nhất nên khoản vay nào cũng trông tốt hơn", _DPD.format(due="", late='s["cum_due"] > s["paid"]', which="max")),
     ("no_accumulation", "Compares the total paid with each single instalment", "So tổng đã trả với từng kỳ riêng lẻ", _DPD.format(due="", late='s["amount_due"] > s["paid"]', which="min")),
     ("partial_is_enough", "Treats a partly paid instalment as covered", "Coi kỳ mới trả một phần là đã trả đủ", _DPD.format(due="", late='s["cum_due"] - s["amount_due"] >= s["paid"]', which="min"))],
    ["Cumulative amount due per loan against total paid: an instalment is covered when `cum_due <= paid`.", "The first instalment not covered gives the due date to count from.", "`reindex` and `fillna(0)` keep the loans that are up to date."],
    ["So số phải trả cộng dồn với tổng đã trả: kỳ được bù đủ khi `cum_due <= paid`.", "Kỳ đầu tiên chưa được bù cho ngày hạn để bắt đầu đếm.", "`reindex` và `fillna(0)` giữ các khoản vay đang trả đúng hạn."])


# ---------------------------------------------------------------- 014 double charges
def m14(rng, t):
    rows, m = [], 0
    for _ in range(ri(rng, 40, 55)):
        m += ri(rng, 1, 25)
        c, s, a = ri(rng, 1, 12), pick(rng, ["Cafe", "Cinema", "Fuel", "Market"]), ri(rng, 3, 60) * 10000
        rows.append((c, s, a, m, "success"))
        r = rng.random()
        if r < 0.3:
            rows.append((c, s, a, m + ri(rng, 1, 5), "success"))
        elif r < 0.45:
            rows.append((c, s, a, m + ri(rng, 6, 40), "success"))
        elif r < 0.6:
            rows[-1] = (c, s, a, m, "failed")
            rows.append((c, s, a, m + 1, "success"))
    rows.append((3, "Fuel", 500000, m + 60, "success"))
    rows.append((3, "Fuel", 500000, m + 65, "success"))
    rows = [(i + 1, *rows[j]) for i, j in enumerate(rng.permutation(len(rows)))]
    return {"payments": DF(rows, "payment_id", "card_id", "merchant", "amount", "minute", "status")}


_DBL = """
    def solve(payments):
        p = payments{ok}.sort_values(["card_id", "merchant", "amount", "minute", "payment_id"])
        gap = p.groupby({keys})["minute"].diff()
        d = p[gap {op} 5]
        g = d.groupby("merchant").agg(double_charges=("payment_id", "count"), amount_to_refund=("amount", "sum"))
        n = payments[payments["status"] == "success"].groupby("merchant")["payment_id"].count().rename("successful_payments")
        out = n.to_frame().join(g).fillna(0).astype("int64").reset_index()
        out["double_rate_pct"] = (out["double_charges"] / out["successful_payments"] * 100).round(2)
        return out.sort_values("merchant")
"""
_OK, _K = '[payments["status"] == "success"]', '["card_id", "merchant", "amount"]'
P14 = P("python-014-double-charges", "bnk-payments-fraud", "Finding Double Charges", "Tìm giao dịch bị trừ tiền hai lần", "medium", ["duplicates", "diff", "payments"], SEN,
    "Customers complain that they were charged twice for one purchase. A slow terminal sends the same payment again a few minutes later. Find these payments before the next complaint.",
    "Khách phàn nàn bị trừ tiền hai lần cho một lần mua. Máy POS chậm gửi lại cùng một giao dịch sau vài phút. Hãy tìm ra các giao dịch này trước khi có khiếu nại tiếp theo.",
    [T("payments", ("payment_id", "INTEGER", "Payment (not in time order)", "Giao dịch (không theo thứ tự thời gian)"), ("card_id", "INTEGER", "Card", "Thẻ"), ("merchant", "TEXT", "Merchant", "Điểm bán"), ("amount", "INTEGER", "Amount (VND)", "Số tiền (VND)"), ("minute", "INTEGER", "Minutes since the start of the month", "Số phút tính từ đầu tháng"), ("status", "TEXT", "'success' or 'failed'", "'success' hoặc 'failed'"))], m14,
    ["Use successful payments only: a failed payment followed by a success is a normal retry.", "A payment is a double charge when the **previous successful** payment with the same card, merchant **and** amount was at most **5 minutes** earlier (5 included). Only the later one is counted.", "One row per merchant with a successful payment, 0 when it has no double charge. `double_rate_pct` = double charges / successful payments × 100, 2 decimals."],
    ["Chỉ dùng giao dịch thành công: thất bại rồi thành công là thử lại bình thường.", "Giao dịch bị tính là trừ hai lần khi giao dịch **thành công liền trước** có cùng thẻ, điểm bán **và** số tiền cách đó tối đa **5 phút** (tính cả 5). Chỉ đếm giao dịch sau.", "Mỗi điểm bán có giao dịch thành công là một dòng, ghi 0 khi không có lần trừ đôi nào. `double_rate_pct` = số lần trừ đôi / số giao dịch thành công × 100, 2 chữ số."],
    [("merchant", "Merchant", "Điểm bán"), ("successful_payments", "Successful payments", "Số giao dịch thành công"), ("double_charges", "Double charges", "Số lần trừ đôi"), ("amount_to_refund", "Amount to refund (VND)", "Số tiền cần hoàn (VND)"), ("double_rate_pct", "Rate (%)", "Tỷ lệ (%)")],
    "`merchant` A → Z", "`merchant` A → Z",
    _DBL.format(ok=_OK, keys=_K, op="<="),
    [("includes_failed", "Keeps failed payments, so a normal retry looks like a double charge", "Giữ giao dịch thất bại nên lần thử lại bình thường trông như trừ đôi", _DBL.format(ok="", keys=_K, op="<=")),
     ("strict_window", "Uses < 5 and misses the payments exactly 5 minutes later", "Dùng < 5 nên bỏ sót giao dịch cách đúng 5 phút", _DBL.format(ok=_OK, keys=_K, op="<")),
     ("no_window", "Treats any repeated purchase as a double charge", "Coi mọi lần mua lặp lại là trừ đôi", _DBL.format(ok=_OK, keys=_K, op="< 1e9 + 0 *"))],
    ["Sort by card, merchant, amount and time.", "`groupby(…)['minute'].diff()` gives the gap with the previous payment of the group.", "Start from all merchants, join the double charges and fill with 0."],
    ["Sắp xếp theo thẻ, điểm bán, số tiền và thời gian.", "`groupby(…)['minute'].diff()` cho khoảng cách với giao dịch trước trong nhóm.", "Bắt đầu từ mọi điểm bán, join số lần trừ đôi rồi điền 0."])


# ---------------------------------------------------------------- 015 KS
def m15(rng, t):
    rows = []
    for i in range(1, ri(rng, 90, 130)):
        bad = int(rng.random() < 0.22)
        rows.append((i, min(850, max(350, int(rng.normal(560 if bad else 660, 70)))) // 10 * 10, bad))
    return {"loans": DF(rows, "loan_id", "score", "is_bad")}


_KS = """
    def solve(loans):
        d = loans.copy()
        d["band"] = {band}
        g = d.groupby("band").agg(loans=("loan_id", "count"), bad=("is_bad", "sum")).reset_index().sort_values("band")
        g["good"] = g["loans"] - g["bad"]
        g["cum_bad_pct"] = g["bad"].cumsum() / {tb} * 100
        g["cum_good_pct"] = g["good"].cumsum() / {tg} * 100
        g["gap"] = (g["cum_bad_pct"] - g["cum_good_pct"]).round(2)
        g["is_ks"] = np.where(g["gap"] == g["gap"].max(), "yes", "no")
        g[["cum_bad_pct", "cum_good_pct"]] = g[["cum_bad_pct", "cum_good_pct"]].round(2)
        return g[["band", "loans", "bad", "cum_bad_pct", "cum_good_pct", "gap", "is_ks"]]
"""
P15 = P("python-015-ks-statistic", "bnk-lending-scorecard", "The KS Statistic of a Scorecard", "Chỉ số KS của scorecard", "hard", ["scorecard", "ks", "cumsum"], SEN,
    "How well does a score separate good customers from bad ones? The KS statistic answers with one number: the largest gap between the two cumulative curves.",
    "Điểm tín dụng tách khách tốt và khách xấu tốt đến mức nào? Chỉ số KS trả lời bằng một con số: khoảng cách lớn nhất giữa hai đường cộng dồn.",
    [T("loans", ("loan_id", "INTEGER", "Loan", "Khoản vay"), ("score", "INTEGER", "Score at application, 350 to 850", "Điểm khi nộp hồ sơ, 350 đến 850"), ("is_bad", "INTEGER", "1 = bad after 12 months", "1 = xấu sau 12 tháng"))], m15,
    ["`band` = lower bound of the 50-point band: 612 → 600, 650 → 650.", "From the **lowest** band up: `cum_bad_pct` = cumulative share of all **bad** loans, `cum_good_pct` = cumulative share of all **good** loans, 2 decimals.", "`gap` = `cum_bad_pct` − `cum_good_pct` (from unrounded values), 2 decimals. `is_ks` = `yes` on the band with the largest gap, else `no`."],
    ["`band` = cận dưới của nhóm 50 điểm: 612 → 600, 650 → 650.", "Từ nhóm **thấp nhất** trở lên: `cum_bad_pct` = tỷ trọng cộng dồn trên mọi khoản **xấu**, `cum_good_pct` = tỷ trọng cộng dồn trên mọi khoản **tốt**, 2 chữ số.", "`gap` = `cum_bad_pct` − `cum_good_pct` (từ số chưa làm tròn), 2 chữ số. `is_ks` = `yes` ở nhóm có khoảng cách lớn nhất, còn lại `no`."],
    [("band", "Score band", "Nhóm điểm"), ("loans", "Loans", "Số khoản vay"), ("bad", "Bad loans", "Số khoản xấu"), ("cum_bad_pct", "Cumulative % of bad", "% xấu cộng dồn"), ("cum_good_pct", "Cumulative % of good", "% tốt cộng dồn"), ("gap", "Gap", "Khoảng cách"), ("is_ks", "Largest gap?", "Khoảng cách lớn nhất?")],
    "`band` ascending", "`band` tăng dần",
    _KS.format(band='d["score"] // 50 * 50', tb='g["bad"].sum()', tg='g["good"].sum()'),
    [("share_of_all", "Divides both curves by all loans", "Chia cả hai đường cho tổng số khoản vay", _KS.format(band='d["score"] // 50 * 50', tb='g["loans"].sum()', tg='g["loans"].sum()')),
     ("rounded_band", "Rounds to the nearest 50 instead of down", "Làm tròn đến bội 50 gần nhất thay vì làm tròn xuống", _KS.format(band='(d["score"] / 50).round().astype(int) * 50', tb='g["bad"].sum()', tg='g["good"].sum()'))],
    ["Integer division gives the band: `score // 50 * 50`.", "Each curve is divided by its own total, so both end at 100%.", "KS around 40 or more usually means a useful scorecard, below 20 a weak one."],
    ["Chia nguyên cho ra nhóm: `score // 50 * 50`.", "Mỗi đường chia cho tổng của riêng nó nên cả hai kết thúc ở 100%.", "KS khoảng 40 trở lên thường là scorecard có ích, dưới 20 là yếu."])


# ---------------------------------------------------------------- 016 working-day SLA
def m16(rng, t):
    hol = ["2026-04-30", "2026-05-01"]
    ok = [d for d in pd.date_range("2026-04-20", "2026-05-08") if d.dayofweek < 5 and str(d.date()) not in hol]
    rows = []
    for i in range(1, ri(rng, 45, 60)):
        s = pick(rng, ["Express", "Standard"])
        k = ri(rng, 0, len(ok) - 1)
        e = pick(rng, [d for d in ok if d >= ok[k]][: 4 if s == "Express" else 7])
        rows.append((i, s, ok[k], e))
    return {"shipments": DF(rows, "shipment_id", "service", "pickup_date", "delivered_date"), "holidays": DF([(pd.Timestamp(h),) for h in hol], "holiday"), "sla": DF([("Express", 1), ("Standard", 3)], "service", "max_days")}


_SLA = """
    def solve(shipments, holidays, sla):
        d = shipments.merge(sla, on="service")
        a, b = d["pickup_date"].values.astype("datetime64[D]"), d["delivered_date"].values.astype("datetime64[D]")
        d["days"] = {days}
        d["ok"] = d["days"] {op} d["max_days"]
        g = d.groupby("service").agg(shipments=("shipment_id", "count"), avg_working_days=("days", "mean"), on_time=("ok", "sum")).reset_index()
        g["avg_working_days"] = g["avg_working_days"].round(2)
        g["sla_pct"] = (g["on_time"] / g["shipments"] * 100).round(2)
        return g.sort_values("service")
"""
_HOL = 'np.busday_count(a, b, holidays=holidays["holiday"].values.astype("datetime64[D]"))'
P16 = P("python-016-working-day-sla", "scm-order-to-delivery", "SLA in Working Days", "SLA tính theo ngày làm việc", "medium", ["sla", "calendar", "busday"], VELA,
    "The contract counts **working days**: Monday to Friday, without public holidays. Around 30 April and 1 May, counting calendar days would punish the drivers for a holiday.",
    "Hợp đồng tính theo **ngày làm việc**: thứ Hai đến thứ Sáu, trừ ngày lễ. Quanh dịp 30/4 và 1/5, đếm theo ngày lịch sẽ phạt oan tài xế vì ngày nghỉ.",
    [T("shipments", ("shipment_id", "INTEGER", "Shipment", "Lô hàng"), ("service", "TEXT", "Service", "Dịch vụ"), ("pickup_date", "DATE", "Pickup, always a working day", "Ngày lấy hàng, luôn là ngày làm việc"), ("delivered_date", "DATE", "Delivery, always a working day", "Ngày giao, luôn là ngày làm việc")),
     T("holidays", ("holiday", "DATE", "Public holiday", "Ngày lễ")), T("sla", ("service", "TEXT", "Service", "Dịch vụ"), ("max_days", "INTEGER", "Working days allowed", "Số ngày làm việc cho phép"))], m16,
    ["Working days used = working days **after** the pickup, up to the delivery day. Pickup Friday and delivery Monday = 1; same day = 0.", "On time when the days used are **at most** `max_days`.", "`avg_working_days` and `sla_pct` (on time / shipments × 100): 2 decimals."],
    ["Số ngày làm việc đã dùng = số ngày làm việc **sau** ngày lấy hàng, đến ngày giao. Lấy thứ Sáu, giao thứ Hai = 1; trong ngày = 0.", "Đúng hạn khi số ngày đã dùng **không quá** `max_days`.", "`avg_working_days` và `sla_pct` (đúng hạn / số lô × 100): 2 chữ số."],
    [("service", "Service", "Dịch vụ"), ("shipments", "Shipments", "Số lô hàng"), ("avg_working_days", "Average working days", "Số ngày làm việc trung bình"), ("on_time", "On time", "Đúng hạn"), ("sla_pct", "SLA (%)", "SLA (%)")],
    "`service` A → Z", "`service` A → Z",
    _SLA.format(days=_HOL, op="<="),
    [("calendar_days", "Counts weekends and holidays", "Đếm cả cuối tuần và ngày lễ", _SLA.format(days='(d["delivered_date"] - d["pickup_date"]).dt.days', op="<=")),
     ("no_holidays", "Removes weekends but forgets the holidays", "Đã trừ cuối tuần nhưng quên ngày lễ", _SLA.format(days="np.busday_count(a, b)", op="<=")),
     ("strict_limit", "Requires fewer days than the limit", "Đòi hỏi ít ngày hơn giới hạn", _SLA.format(days=_HOL, op="<"))],
    ["`np.busday_count(start, end, holidays=…)` counts the working days.", "It needs dates of type `datetime64[D]`: use `.values.astype('datetime64[D]')`.", "Merge the limit of each service, then compare."],
    ["`np.busday_count(start, end, holidays=…)` đếm số ngày làm việc.", "Hàm cần ngày kiểu `datetime64[D]`: dùng `.values.astype('datetime64[D]')`.", "Merge giới hạn của từng dịch vụ rồi so sánh."])


# ---------------------------------------------------------------- 017 replenishment simulation
def m17(rng, t):
    dem, pol = [], []
    for s in ("Coffee", "Rice", "Soap", "Tea"):
        a = ri(rng, 6, 20)
        lt = ri(rng, 2, 5)
        pol.append((s, a * ri(rng, 4, 7), max(a, int(a * lt * pick(rng, [0.6, 1.0, 1.5]))), a * ri(rng, 6, 9), lt))
        for d in range(1, 31):
            dem.append((s, d, max(0, a + ri(rng, -5, 6))))
    return {"demand": DF(dem, "sku", "day_no", "units"), "policy": DF(pol, "sku", "opening_stock", "reorder_point", "order_quantity", "lead_time_days")}


_SIM = """
    def solve(demand, policy):
        rows = []
        for p in policy.itertuples():
            d = demand[demand["sku"] == p.sku].sort_values("day_no")
            stock, coming, orders, lost, out, closing = p.opening_stock, {{}}, 0, 0, 0, []
            for x in d.itertuples():
                {receive}
                sold = min(stock, x.units)
                stock -= sold
                if x.units > sold:
                    out += 1
                    lost += x.units - sold
                if stock + {pos} <= p.reorder_point:
                    orders += 1
                    coming[x.day_no + p.lead_time_days] = coming.get(x.day_no + p.lead_time_days, 0) + p.order_quantity
                closing.append(stock)
            rows.append((p.sku, orders, out, lost, round((1 - lost / d["units"].sum()) * 100, 2), round(sum(closing) / len(closing), 1)))
        return pd.DataFrame(rows, columns=["sku", "orders", "stockout_days", "lost_units", "fill_rate_pct", "average_stock"]).sort_values("sku")
"""
P17 = P("python-017-reorder-simulation", "scm-inventory-planning", "Simulating a Reorder Policy", "Mô phỏng chính sách đặt hàng", "hard", ["simulation", "reorder-point", "loop"], VELA,
    "Before changing the reorder points in the real warehouse, test them on 30 days of past demand. A simulation shows what would have happened, day by day.",
    "Trước khi thay đổi reorder point ở kho thật, hãy thử trên 30 ngày nhu cầu trong quá khứ. Mô phỏng cho thấy điều gì sẽ xảy ra, từng ngày một.",
    [T("demand", ("sku", "TEXT", "Product", "Sản phẩm"), ("day_no", "INTEGER", "Day 1 to 30", "Ngày 1 đến 30"), ("units", "INTEGER", "Units requested", "Số lượng khách cần")),
     T("policy", ("sku", "TEXT", "Product", "Sản phẩm"), ("opening_stock", "INTEGER", "Stock on the morning of day 1", "Tồn kho sáng ngày 1"), ("reorder_point", "INTEGER", "Reorder point", "Reorder point"), ("order_quantity", "INTEGER", "Units per order", "Số lượng mỗi lần đặt"), ("lead_time_days", "INTEGER", "Lead time", "Lead time"))], m17,
    ["Each day in this order: (1) receive the orders due today, (2) serve the demand from stock; what is missing is **lost**, (3) in the evening, if stock **+ units already on order** ≤ `reorder_point`, place one order. It arrives on day + `lead_time_days`, in the morning.", "`stockout_days` = days with lost units; `fill_rate_pct` = units served / units requested × 100, 2 decimals.", "`average_stock` = mean of the 30 evening stocks, 1 decimal. Orders still on the way on day 30 are counted in `orders`."],
    ["Mỗi ngày theo thứ tự: (1) nhận các đơn về hôm nay, (2) xuất hàng theo nhu cầu; phần thiếu là **mất**, (3) buổi tối, nếu tồn kho **+ hàng đang về** ≤ `reorder_point` thì đặt một đơn. Hàng về vào sáng ngày hiện tại + `lead_time_days`.", "`stockout_days` = số ngày có hàng bị thiếu; `fill_rate_pct` = số lượng đáp ứng / số lượng cần × 100, 2 chữ số.", "`average_stock` = trung bình của 30 mức tồn buổi tối, 1 chữ số. Đơn còn đang về ở ngày 30 vẫn tính vào `orders`."],
    [("sku", "Product", "Sản phẩm"), ("orders", "Orders placed", "Số lần đặt hàng"), ("stockout_days", "Days with a stockout", "Số ngày hết hàng"), ("lost_units", "Units lost", "Số lượng mất"), ("fill_rate_pct", "Fill rate (%)", "Fill rate (%)"), ("average_stock", "Average evening stock", "Tồn trung bình buổi tối")],
    "`sku` A → Z", "`sku` A → Z",
    _SIM.format(receive="stock += coming.pop(x.day_no, 0)", pos="sum(coming.values())"),
    [("ignores_on_order", "Looks only at the shelf and orders again every evening", "Chỉ nhìn kệ hàng nên tối nào cũng đặt thêm", _SIM.format(receive="stock += coming.pop(x.day_no, 0)", pos="0")),
     ("instant_delivery", "Receives an order the next morning, whatever the lead time", "Nhận hàng ngay sáng hôm sau, bất kể lead time", _SIM.format(receive="stock += sum(coming.values()); coming.clear()", pos="sum(coming.values())"))],
    ["A loop is fine here: today's stock depends on yesterday's.", "Keep the orders on the way in a dictionary {arrival day: units}.", "Test one product by hand for five days before trusting the result."],
    ["Dùng vòng lặp ở đây là hợp lý: tồn hôm nay phụ thuộc hôm qua.", "Giữ các đơn đang về trong dictionary {ngày về: số lượng}.", "Tính tay thử một sản phẩm trong năm ngày trước khi tin kết quả."])


# ---------------------------------------------------------------- 018 seasonal index
def m18(rng, t):
    rows = []
    for s in ("Ice cream", "Soup"):
        b = ri(rng, 200, 600)
        for y in (2024, 2025):
            for q in range(1, 5):
                f = {"Ice cream": [0.5, 1.3, 1.6, 0.6], "Soup": [1.4, 0.7, 0.6, 1.3]}[s][q - 1]
                rows.append((s, y, q, int(b * (1 if y == 2024 else 1.4) * f * (0.93 + 0.14 * float(rng.random())))))
    plan = [("Ice cream", ri(rng, 20, 36) * 100), ("Soup", ri(rng, 20, 36) * 100)]
    return {"sales": DF(rows, "product", "year", "quarter", "units"), "plan_2026": DF(plan, "product", "annual_units")}


_SI = """
    def solve(sales, plan_2026):
        d = sales.copy()
        d["ratio"] = d["units"] / d.groupby({by})["units"].transform("mean")
        idx = d.groupby(["product", "quarter"])["ratio"].mean().reset_index(name="index")
        out = idx.merge(plan_2026, on="product")
        out["plan_units"] = (out["annual_units"] / {den} * out["index"]).round(0)
        out["seasonal_index"] = out["index"].round(3)
        return out[["product", "quarter", "seasonal_index", "plan_units"]].sort_values(["product", "quarter"])
"""
P18 = P("python-018-seasonal-index", "scm-demand-forecast", "Splitting an Annual Plan by Season", "Chia kế hoạch năm theo mùa vụ", "medium", ["seasonality", "index", "transform"], VELA,
    "The annual plan for 2026 is one number per product. Trucks and drivers are booked per quarter. A seasonal index turns the year into four realistic quarters.",
    "Kế hoạch năm 2026 chỉ có một con số cho mỗi sản phẩm. Xe và tài xế lại được đặt theo quý. Chỉ số mùa vụ biến con số cả năm thành bốn quý sát thực tế.",
    [T("sales", ("product", "TEXT", "Product", "Sản phẩm"), ("year", "INTEGER", "2024 or 2025", "2024 hoặc 2025"), ("quarter", "INTEGER", "1 to 4", "1 đến 4"), ("units", "INTEGER", "Pallets shipped; 2025 was much higher than 2024", "Số pallet đã gửi; năm 2025 cao hơn 2024 nhiều")),
     T("plan_2026", ("product", "TEXT", "Product", "Sản phẩm"), ("annual_units", "INTEGER", "Pallets planned for the year", "Số pallet kế hoạch cả năm"))], m18,
    ["For each year, ratio = units of the quarter / average quarter of the **same product and year**. This removes the growth.", "`seasonal_index` = average of the two ratios, 3 decimals. 1.3 means 30% above a normal quarter.", "`plan_units` = `annual_units` / 4 × index (not rounded), 0 decimals."],
    ["Với từng năm, tỷ số = số lượng của quý / quý trung bình của **cùng sản phẩm và cùng năm**. Cách này loại bỏ tăng trưởng.", "`seasonal_index` = trung bình của hai tỷ số, 3 chữ số. 1,3 nghĩa là cao hơn quý bình thường 30%.", "`plan_units` = `annual_units` / 4 × chỉ số (chưa làm tròn), 0 chữ số."],
    [("product", "Product", "Sản phẩm"), ("quarter", "Quarter", "Quý"), ("seasonal_index", "Index", "Chỉ số mùa vụ"), ("plan_units", "Plan for 2026", "Kế hoạch 2026")],
    "`product` A → Z, then `quarter`", "`product` A → Z, rồi `quarter`",
    _SI.format(by='["product", "year"]', den="4"),
    [("mixes_years", "Uses one average for both years, so the bigger year decides the season", "Dùng chung một trung bình cho hai năm nên năm lớn hơn quyết định mùa vụ", _SI.format(by='["product"]', den="4")),
     ("full_year_per_quarter", "Multiplies the index by the whole year", "Nhân chỉ số với kế hoạch cả năm", _SI.format(by='["product", "year"]', den="1"))],
    ["`transform('mean')` puts the average of the group on every row.", "Average the ratios per quarter.", "Check: the four indexes add up to 4."],
    ["`transform('mean')` đưa trung bình của nhóm về từng dòng.", "Lấy trung bình các tỷ số theo quý.", "Kiểm tra: bốn chỉ số cộng lại bằng 4."])


# ---------------------------------------------------------------- 019 COD ageing
def m19(rng, t):
    par, tr, k = [], [], 0
    for i in range(1, ri(rng, 50, 70)):
        d = day("2026-06-01", ri(rng, 0, 28))
        a = ri(rng, 10, 90) * 10000
        par.append((i, pick(rng, ["Fast Ship", "Green Go", "Star Post"]), d, a))
        r = rng.random()
        for q in ([a] if r < 0.35 else [a // 2] if r < 0.5 else [a // 2, a - a // 2] if r < 0.65 else []):
            k += 1
            tr.append((k, i, q))
    par.append((len(par) + 1, "Star Post", pd.Timestamp("2026-06-23"), 700000))
    return {"parcels": DF(par, "parcel_id", "carrier", "delivered_date", "cod_amount"), "transfers": DF(tr, "transfer_id", "parcel_id", "amount")}


_CA = """
    def solve(parcels, transfers):
        paid = transfers{agg}
        d = parcels.merge(paid, on="parcel_id", how="left")
        d["open"] = d["cod_amount"] - d["amount"].fillna(0)
        late = (pd.Timestamp("2026-06-30") - d["delivered_date"]).dt.days - {terms}
        d["not_due"] = d["open"].where(late <= 0, 0)
        d["overdue_1_7"] = d["open"].where((late > 0) & (late <= 7), 0)
        d["overdue_8_plus"] = d["open"].where(late > 7, 0)
        g = d.groupby("carrier")[["open", "not_due", "overdue_1_7", "overdue_8_plus"]].sum().astype("int64")
        g["overdue_pct"] = ((g["overdue_1_7"] + g["overdue_8_plus"]) / g["open"] * 100).round(2)
        return g.rename(columns={{"open": "open_amount"}}).reset_index().sort_values("carrier")
"""
_AG = '.groupby("parcel_id", as_index=False)["amount"].sum()'
P19 = P("python-019-cod-ageing", "scm-transport-cod", "Which COD Money Is Really Overdue?", "Tiền COD nào thật sự quá hạn?", "medium", ["cod", "ageing", "reconciliation"], VELA,
    "Carriers must transfer the cash within 7 days of delivery. On 30 June 2026 a large amount is open. Most of it may simply not be due yet.",
    "Đơn vị vận chuyển phải chuyển tiền trong vòng 7 ngày sau khi giao. Ngày 30/6/2026 còn một khoản lớn chưa về. Có thể phần lớn chỉ là chưa đến hạn.",
    [T("parcels", ("parcel_id", "INTEGER", "Parcel delivered", "Kiện đã giao"), ("carrier", "TEXT", "Carrier", "Đơn vị vận chuyển"), ("delivered_date", "DATE", "Delivery day", "Ngày giao"), ("cod_amount", "INTEGER", "Cash collected (VND)", "Tiền thu hộ (VND)")),
     T("transfers", ("transfer_id", "INTEGER", "Transfer", "Lần chuyển"), ("parcel_id", "INTEGER", "Parcel; one parcel can be paid in two parts", "Kiện hàng; một kiện có thể được trả làm hai lần"), ("amount", "INTEGER", "Amount received (VND)", "Số tiền nhận (VND)"))], m19,
    ["Open amount of a parcel = `cod_amount` − **all** its transfers.", "Due date = `delivered_date` + 7 days. On 30 June, days overdue = 30 June − due date. A parcel due **today** is not overdue.", "Split the open amount: `not_due` (≤ 0 days), `overdue_1_7`, `overdue_8_plus`. `overdue_pct` = overdue / open × 100, 2 decimals."],
    ["Số tiền còn thiếu của một kiện = `cod_amount` − **mọi** lần chuyển của kiện đó.", "Ngày đến hạn = `delivered_date` + 7 ngày. Tại 30/6, số ngày quá hạn = 30/6 − ngày đến hạn. Kiện đến hạn đúng **hôm nay** chưa quá hạn.", "Chia số tiền còn thiếu: `not_due` (≤ 0 ngày), `overdue_1_7`, `overdue_8_plus`. `overdue_pct` = quá hạn / còn thiếu × 100, 2 chữ số."],
    [("carrier", "Carrier", "Đơn vị vận chuyển"), ("open_amount", "Not transferred yet (VND)", "Chưa chuyển (VND)"), ("not_due", "Not due yet", "Chưa đến hạn"), ("overdue_1_7", "1 to 7 days overdue", "Quá hạn 1 đến 7 ngày"), ("overdue_8_plus", "8 days or more", "Quá hạn từ 8 ngày"), ("overdue_pct", "% overdue", "% quá hạn")],
    "`carrier` A → Z", "`carrier` A → Z",
    _CA.format(agg=_AG, terms="7"),
    [("fan_out", "Merges the transfers row by row: a parcel paid in two parts is counted twice", "Merge từng lần chuyển: kiện trả làm hai lần bị tính hai lần", _CA.format(agg="", terms="7")),
     ("no_terms", "Counts from the delivery day and forgets the 7 days of the contract", "Đếm từ ngày giao, quên 7 ngày theo hợp đồng", _CA.format(agg=_AG, terms="0"))],
    ["Sum the transfers per parcel before the merge.", "Days overdue = age − 7.", "Check: the three buckets add up to `open_amount`."],
    ["Cộng các lần chuyển theo kiện trước khi merge.", "Số ngày quá hạn = tuổi − 7.", "Kiểm tra: ba nhóm cộng lại bằng `open_amount`."])

PY_PROBLEMS_2 = [P8, P9, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19]
