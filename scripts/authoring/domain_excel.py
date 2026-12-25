# scripts/authoring/domain_excel.py
"""Domain knowledge courses, Excel problems excel-901 … excel-907. Companies and data are invented."""

from __future__ import annotations

import datetime as dt
import math

import pandas as pd
from domain_sql import LUMO, SEN, VELA
from excel_authoring import Col, Sheet, rowwise, serial, summary, table, xround

PCT = {"format": "percent", "decimals": 2}
MONEY = {"format": "number", "decimals": 2}
SET = "one row (row 2)", "một dòng (dòng 2)"


def C(*c):
    return Col(*c)


def ref(sheet, col, en, vi, typ="text"):
    """First answer column: a plain reference to column A of the data sheet."""
    return (Col(col, typ, en, vi), f"={sheet}!A{{r}}")


def ctx(who, en, vi):
    return {"context_en": f"{who[0]} {en}", "context_vi": f"{who[1]} {vi}"}


def lay(sheet, col):
    return {"layout_en": f"One answer row per row of `{sheet}`; `{col}` is a reference to `{sheet}!A2`, `{sheet}!A3`…",
            "layout_vi": f"Mỗi dòng của `{sheet}` một dòng đáp án; `{col}` là tham chiếu tới `{sheet}!A2`, `{sheet}!A3`…"}


# ---------------------------------------------------------------- 901 unit economics
CH = ["App", "Website", "Social shop", "Partner site", "Store pickup", "Corporate"]


def b901(rng, i):
    rows = []
    for k, c in enumerate(CH):
        o = rng.randint(400, 3000)
        rev = o * rng.randint(180, 420)
        kind = ["good", "thin", "loss", "good", "thin", "good"][k] if i == 2 else rng.choice(["good", "thin", "loss"])
        m = {"good": rng.uniform(0.17, 0.26), "thin": rng.uniform(0.02, 0.1), "loss": rng.uniform(-0.08, -0.01)}[kind]
        ship, fee, mkt = round(rev * rng.uniform(0.06, 0.1)), round(rev * 0.02), round(rev * rng.uniform(0.05, 0.14))
        rows.append({"channel": c, "orders": o, "net_revenue": rev, "cogs": round(rev * (1 - m)) - ship - fee - mkt, "shipping_cost": ship, "payment_fee": fee, "marketing_cost": mkt})
    return {"channels": rows, "settings": [{"target_margin": 0.15}]}


def _cm(f):
    d = f["channels"]
    return d.net_revenue - d.cogs - d.shipping_cost - d.payment_fee - d.marketing_cost


def r901(f):
    d, cm, t = f["channels"], _cm(f), f["settings"].target_margin[0]
    po = [xround(a / b, 2) for a, b in zip(cm, d.orders, strict=True)]
    pc = [xround(a / b, 4) for a, b in zip(cm, d.net_revenue, strict=True)]
    return pd.DataFrame({"channel": d.channel, "cm_per_order": po, "cm_pct": pc, "verdict": ["Losing" if a < 0 else "Healthy" if b >= t else "Thin" for a, b in zip(po, pc, strict=True)]})


_N = "(channels!C{r}-SUM(channels!D{r}:G{r}))"
X901 = rowwise(
    slug="excel-901-unit-economics", title="Unit Economics by Channel", title_vi="Unit economics theo kênh bán", difficulty="medium", tags=["ecommerce", "contribution-margin"],
    sheets=[Sheet("channels", [C("channel", "TEXT", "Sales channel", "Kênh bán"), C("orders", "INTEGER", "Orders delivered", "Số đơn đã giao"), C("net_revenue", "INTEGER", "Net revenue (thousand VND)", "Net revenue (nghìn VND)"),
                               C("cogs", "INTEGER", "Cost of the goods", "Giá vốn hàng bán"), C("shipping_cost", "INTEGER", "Shipping paid by Lumo Mart", "Phí ship Lumo Mart chịu"), C("payment_fee", "INTEGER", "Payment fee", "Phí thanh toán"),
                               C("marketing_cost", "INTEGER", "Marketing spent on the channel", "Chi phí marketing của kênh")], "6 channels in rows 2-7", "6 kênh ở dòng 2-7"),
            Sheet("settings", [C("target_margin", "NUMERIC(5,3)", "Target contribution margin (0.15 = 15%)", "Contribution margin mục tiêu (0.15 = 15%)")], *SET)],
    build=b901, rows=range(2, 8), **lay("channels", "channel"),
    cols=[ref("channels", "channel", "Channel", "Kênh"), (C("cm_per_order", "number", "contribution margin per order, 2 decimals", "contribution margin mỗi đơn, 2 chữ số"), f"=ROUND({_N}/channels!B{{r}},2)"),
          (C("cm_pct", "number", "contribution margin ÷ net revenue, 4 decimals", "contribution margin ÷ net revenue, 4 chữ số"), f"=ROUND({_N}/channels!C{{r}},4)"),
          (C("verdict", "text", "Losing, Thin or Healthy", "Losing, Thin hoặc Healthy"), '=IF(B{r}<0,"Losing",IF(C{r}>=settings!$A$2,"Healthy","Thin"))')],
    wrong={"forgets_marketing": ("Leaves marketing out -> the variable cost of winning the order is missing", "Bỏ quên marketing -> thiếu chi phí biến đổi để có được đơn hàng",
                                 {"B": "=ROUND((channels!C{r}-SUM(channels!D{r}:F{r}))/channels!B{r},2)", "C": "=ROUND((channels!C{r}-SUM(channels!D{r}:F{r}))/channels!C{r},4)"}),
           "margin_on_cost": ("Divides by the cost of goods -> that is a markup; a margin is measured on revenue", "Chia cho giá vốn -> đó là markup; margin được tính trên doanh thu", {"C": f"=ROUND({_N}/channels!D{{r}},4)"}),
           "relative_target": ("Uses settings!A2 without $ -> filled down, the target becomes an empty cell and thin channels look healthy", "Dùng settings!A2 không có $ -> khi kéo xuống, mục tiêu thành ô trống và kênh mỏng lãi trông như khỏe mạnh", {"D": '=IF(B{r}<0,"Losing",IF(C{r}>=settings!A{r},"Healthy","Thin"))'})},
    reference=r901, round_inputs=lambda f: [(a / b, 2) for a, b in zip(_cm(f), f["channels"].orders, strict=True)] + [(a / b, 4) for a, b in zip(_cm(f), f["channels"].net_revenue, strict=True)],
    formats={"B": MONEY, "C": PCT},
    **ctx(LUMO, "The channel with the highest revenue is not always the one that earns money. Compute what one order leaves after all its variable costs.", "Kênh có doanh thu cao nhất chưa chắc là kênh kiếm được tiền. Hãy tính một đơn hàng còn lại bao nhiêu sau mọi chi phí biến đổi."),
    rules=[("`cm_per_order` = (net revenue − goods − shipping − payment fee − **marketing**) ÷ `orders`, 2 decimals.", "`cm_per_order` = (net revenue − giá vốn − ship − phí thanh toán − **marketing**) ÷ `orders`, 2 chữ số.", "forgets_marketing"),
           ("`cm_pct` = the same contribution margin ÷ `net_revenue`, 4 decimals.", "`cm_pct` = cùng contribution margin đó ÷ `net_revenue`, 4 chữ số.", "margin_on_cost"),
           ("`verdict`: `Losing` when `cm_per_order` < 0, `Healthy` when `cm_pct` ≥ `target_margin`, otherwise `Thin`.", "`verdict`: `Losing` khi `cm_per_order` < 0, `Healthy` khi `cm_pct` ≥ `target_margin`, còn lại `Thin`.", "relative_target")],
    approach_en=["The four costs sit side by side: `SUM(channels!D2:G2)`.", "Same numerator, two denominators: orders, then net revenue.", "Lock the target with `settings!$A$2` before filling down."],
    approach_vi=["Bốn loại chi phí nằm cạnh nhau: `SUM(channels!D2:G2)`.", "Cùng tử số, hai mẫu số: số đơn, rồi net revenue.", "Khóa mục tiêu bằng `settings!$A$2` trước khi kéo xuống."],
    insight_en="A losing channel brings many new customers. Which extra number would you need before closing it?", insight_vi="Một kênh đang lỗ nhưng mang về nhiều khách mới. Bạn cần thêm con số nào trước khi quyết định đóng kênh?", required_functions=["ROUND"])


# ---------------------------------------------------------------- 902 promotion
def b902(rng, i):
    rows = []
    for n in ["Flash Friday", "Buy more", "Payday", "Weekend", "Birthday", "Clearance"]:
        cost = rng.randint(60, 140)
        price = cost + rng.randint(45, 90)
        base = rng.randint(200, 900)
        rows.append({"promo": n, "baseline_units": base, "promo_units": int(base * rng.uniform(1.2, 3.2)), "normal_price": price, "promo_price": price - rng.randint(12, 30), "unit_cost": cost, "fixed_cost": rng.randint(5, 30) * 100})
    return {"promos": rows}


def r902(f):
    d = f["promos"]
    m0, m1 = d.normal_price - d.unit_cost, d.promo_price - d.unit_cost
    be = [math.ceil(xround(a / b, 9)) for a, b in zip(d.baseline_units * m0 + d.fixed_cost, m1, strict=True)]
    return pd.DataFrame({"promo": d.promo, "incremental_units": d.promo_units - d.baseline_units, "incremental_profit": d.promo_units * m1 - d.baseline_units * m0 - d.fixed_cost, "break_even_units": be, "worth_it": ["Yes" if u >= b else "No" for u, b in zip(d.promo_units, be, strict=True)]})


X902 = rowwise(
    slug="excel-902-promotion-break-even", title="Did the Promotion Make Money?", title_vi="Chương trình khuyến mãi có lãi không?", difficulty="medium", tags=["promotion", "incrementality", "break-even"],
    sheets=[Sheet("promos", [C("promo", "TEXT", "Promotion", "Chương trình"), C("baseline_units", "INTEGER", "Units expected without promotion", "Số lượng dự kiến nếu không khuyến mãi"), C("promo_units", "INTEGER", "Units sold during the promotion", "Số lượng bán trong khuyến mãi"),
                             C("normal_price", "INTEGER", "Normal price (thousand VND)", "Giá thường (nghìn VND)"), C("promo_price", "INTEGER", "Promotion price", "Giá khuyến mãi"), C("unit_cost", "INTEGER", "Cost of one unit", "Giá vốn một sản phẩm"), C("fixed_cost", "INTEGER", "Banner, staff, setup", "Banner, nhân sự, setup")], "6 promotions in rows 2-7", "6 chương trình ở dòng 2-7")],
    build=b902, rows=range(2, 8), **lay("promos", "promo"),
    cols=[ref("promos", "promo", "Promotion", "Chương trình"), (C("incremental_units", "number", "extra units thanks to the promotion", "số lượng bán thêm nhờ khuyến mãi"), "=promos!C{r}-promos!B{r}"),
          (C("incremental_profit", "number", "profit with the promotion − profit without it", "lợi nhuận khi có khuyến mãi − lợi nhuận khi không có"), "=promos!C{r}*(promos!E{r}-promos!F{r})-promos!B{r}*(promos!D{r}-promos!F{r})-promos!G{r}"),
          (C("break_even_units", "number", "smallest number of units that loses nothing", "số lượng nhỏ nhất để không bị lỗ"), "=ROUNDUP((promos!B{r}*(promos!D{r}-promos!F{r})+promos!G{r})/(promos!E{r}-promos!F{r}),0)"),
          (C("worth_it", "text", "Yes or No", "Yes hoặc No"), '=IF(promos!C{r}>=D{r},"Yes","No")')],
    wrong={"total_as_incremental": ("Counts all promotion units as extra -> many would have been sold anyway", "Tính toàn bộ số lượng khuyến mãi là bán thêm -> nhiều sản phẩm đằng nào cũng bán được", {"B": "=promos!C{r}"}),
           "ignores_discounted_baseline": ("Counts only the margin of the extra units -> forgets the discount given to customers who would have paid the normal price", "Chỉ tính lãi của số bán thêm -> quên phần giảm giá cho khách vốn sẵn sàng trả giá thường", {"C": "=(promos!C{r}-promos!B{r})*(promos!E{r}-promos!F{r})-promos!G{r}"}),
           "rounds_nearest": ("ROUND can round down -> one unit too few and the promotion still loses money", "ROUND có thể làm tròn xuống -> thiếu một sản phẩm và chương trình vẫn lỗ", {"D": "=ROUND((promos!B{r}*(promos!D{r}-promos!F{r})+promos!G{r})/(promos!E{r}-promos!F{r}),0)"})},
    reference=r902, **ctx(LUMO, "\"Sales doubled!\" says the campaign report. You check what really matters: the profit compared with doing nothing.", "\"Doanh số tăng gấp đôi!\" là câu mở đầu báo cáo chiến dịch. Bạn kiểm tra điều thật sự quan trọng: lợi nhuận so với khi không làm gì."),
    rules=[("`incremental_units` = `promo_units` − `baseline_units`.", "`incremental_units` = `promo_units` − `baseline_units`.", "total_as_incremental"),
           ("`incremental_profit` = `promo_units` × (promotion price − cost) − `baseline_units` × (normal price − cost) − `fixed_cost`.", "`incremental_profit` = `promo_units` × (giá khuyến mãi − giá vốn) − `baseline_units` × (giá thường − giá vốn) − `fixed_cost`.", "ignores_discounted_baseline"),
           ("`break_even_units` = (baseline profit + `fixed_cost`) ÷ promotion margin per unit, rounded **up** to a whole unit; `worth_it` = `Yes` when `promo_units` reaches it.", "`break_even_units` = (lợi nhuận baseline + `fixed_cost`) ÷ lãi mỗi sản phẩm khi khuyến mãi, làm tròn **lên**; `worth_it` = `Yes` khi `promo_units` đạt mức đó.", "rounds_nearest")],
    approach_en=["Write two situations: with and without the promotion. The difference is the result.", "Every baseline customer also gets the discount: that is the hidden cost.", "Units are whole: use `ROUNDUP(…,0)`."],
    approach_vi=["Viết ra hai tình huống: có và không có khuyến mãi. Phần chênh lệch là kết quả.", "Khách baseline cũng được giảm giá: đó là chi phí ẩn.", "Số lượng phải là số nguyên: dùng `ROUNDUP(…,0)`."],
    insight_en="How would you estimate the baseline when the product also has a weekly season?", insight_vi="Bạn ước lượng baseline thế nào khi sản phẩm còn có tính mùa vụ theo tuần?", required_functions=["ROUNDUP"])


# ---------------------------------------------------------------- 903 seller scorecard
def b903(rng, i):
    rows = []
    for k in range(8):
        o = rng.randint(120, 900)
        c = int(o * rng.choice([0.005, 0.012, 0.03, 0.05]))
        rows.append({"seller": f"Seller {'ABCDEFGH'[k]}", "orders": o, "cancelled": c, "late": int((o - c) * rng.choice([0.01, 0.03, 0.045, 0.08, 0.12])), "rating": rng.choice([3.9, 4.2, 4.4, 4.5, 4.7, 4.8])})
    if i == 1:  # exactly on the limits: allowed
        rows[3].update(orders=400, cancelled=8, late=10, rating=4.5)
        rows[5].update(orders=202, cancelled=2, late=10, rating=4.7)
    if i == 2:  # below row 2, sellers over the limits
        rows[4].update(orders=300, cancelled=3, late=40, rating=4.8)
        rows[6].update(orders=500, cancelled=5, late=9, rating=4.1)
    return {"sellers": rows, "settings": [{"max_late": 0.05, "max_cancel": 0.02, "min_rating": 4.5}]}


def r903(f):
    d, s = f["sellers"], f["settings"].iloc[0]
    late = [xround(a / (o - c), 4) for a, o, c in zip(d.late, d.orders, d.cancelled, strict=True)]
    can = [xround(c / o, 4) for c, o in zip(d.cancelled, d.orders, strict=True)]
    br = [int(a > s.max_late) + int(b > s.max_cancel) + int(r < s.min_rating) for a, b, r in zip(late, can, d.rating, strict=True)]
    return pd.DataFrame({"seller": d.seller, "late_rate": late, "cancel_rate": can, "breaches": br, "action": ["Keep" if b == 0 else "Coach" if b == 1 else "Suspend ads" for b in br]})


_B903 = "=IF(B{r}>settings!$A$2,1,0)+IF(C{r}>settings!$B$2,1,0)+IF(sellers!E{r}<settings!$C$2,1,0)"
X903 = rowwise(
    slug="excel-903-seller-scorecard", title="Seller Scorecard", title_vi="Scorecard đánh giá seller", difficulty="medium", tags=["marketplace", "scorecard", "sla"],
    sheets=[Sheet("sellers", [C("seller", "TEXT", "Seller", "Người bán"), C("orders", "INTEGER", "Orders received", "Số đơn nhận"), C("cancelled", "INTEGER", "Orders cancelled by the seller", "Số đơn seller tự hủy"), C("late", "INTEGER", "Orders shipped late", "Số đơn gửi trễ"), C("rating", "NUMERIC(5,3)", "Average rating, 1 to 5", "Điểm đánh giá trung bình, 1 đến 5")], "8 sellers in rows 2-9", "8 seller ở dòng 2-9"),
            Sheet("settings", [C("max_late", "NUMERIC(5,3)", "Highest late rate allowed", "Tỷ lệ gửi trễ tối đa cho phép"), C("max_cancel", "NUMERIC(5,3)", "Highest cancel rate allowed", "Tỷ lệ hủy tối đa cho phép"), C("min_rating", "NUMERIC(5,3)", "Lowest rating allowed", "Điểm đánh giá tối thiểu cho phép")], *SET)],
    build=b903, rows=range(2, 10), **lay("sellers", "seller"),
    cols=[ref("sellers", "seller", "Seller", "Người bán"), (C("late_rate", "number", "late ÷ shipped orders, 4 decimals", "gửi trễ ÷ số đơn đã gửi, 4 chữ số"), "=ROUND(sellers!D{r}/(sellers!B{r}-sellers!C{r}),4)"),
          (C("cancel_rate", "number", "cancelled ÷ orders, 4 decimals", "đơn hủy ÷ tổng đơn, 4 chữ số"), "=ROUND(sellers!C{r}/sellers!B{r},4)"), (C("breaches", "number", "rules broken, 0 to 3", "số quy tắc vi phạm, 0 đến 3"), _B903),
          (C("action", "text", "Keep, Coach or Suspend ads", "Keep, Coach hoặc Suspend ads"), '=IF(D{r}=0,"Keep",IF(D{r}=1,"Coach","Suspend ads"))')],
    wrong={"late_over_all": ("Divides late orders by all orders -> a cancelled order was never shipped, so it cannot be late", "Chia đơn trễ cho mọi đơn -> đơn đã hủy chưa từng gửi nên không thể trễ", {"B": "=ROUND(sellers!D{r}/sellers!B{r},4)"}),
           "limit_is_breach": ("Uses >= and <= -> a seller exactly on the limit is punished", "Dùng >= và <= -> seller đúng bằng giới hạn bị phạt oan", {"D": "=IF(B{r}>=settings!$A$2,1,0)+IF(C{r}>=settings!$B$2,1,0)+IF(sellers!E{r}<=settings!$C$2,1,0)"}),
           "relative_limits": ("Forgets the $ signs -> from row 3 the limits are empty cells", "Quên dấu $ -> từ dòng 3 các giới hạn là ô trống", {"D": "=IF(B{r}>settings!A{r},1,0)+IF(C{r}>settings!B{r},1,0)+IF(sellers!E{r}<settings!C{r},1,0)"})},
    reference=r903, round_inputs=lambda f: [(a / (o - c), 4) for a, o, c in zip(f["sellers"].late, f["sellers"].orders, f["sellers"].cancelled, strict=True)] + [(c / o, 4) for c, o in zip(f["sellers"].cancelled, f["sellers"].orders, strict=True)],
    formats={"B": PCT, "C": PCT}, **ctx(LUMO, "Customers blame Lumo Mart when a seller ships late. The marketplace team applies the same three rules to every seller.", "Khi seller gửi trễ, khách sẽ trách Lumo Mart. Team marketplace áp dụng cùng ba quy tắc cho mọi seller."),
    rules=[("`late_rate` = `late` ÷ orders **really shipped** (`orders` − `cancelled`); `cancel_rate` = `cancelled` ÷ `orders`; 4 decimals.", "`late_rate` = `late` ÷ số đơn **thật sự đã gửi** (`orders` − `cancelled`); `cancel_rate` = `cancelled` ÷ `orders`; 4 chữ số.", "late_over_all"),
           ("`breaches` counts the broken rules: late rate **above** `max_late`, cancel rate **above** `max_cancel`, rating **below** `min_rating`. Exactly on the limit is allowed.", "`breaches` đếm số quy tắc vi phạm: tỷ lệ trễ **vượt** `max_late`, tỷ lệ hủy **vượt** `max_cancel`, rating **dưới** `min_rating`. Đúng bằng giới hạn thì vẫn đạt.", "limit_is_breach"),
           ("All limits come from `settings`, the same row for every seller. `action`: 0 → `Keep`, 1 → `Coach`, 2 or 3 → `Suspend ads`.", "Mọi giới hạn lấy từ `settings`, cùng một dòng cho mọi seller. `action`: 0 → `Keep`, 1 → `Coach`, 2 hoặc 3 → `Suspend ads`.", "relative_limits")],
    approach_en=["Choose each denominator with one question: which orders could have failed this rule?", "Add three `IF(…,1,0)` to count the breaches.", "Lock the settings row with `$`."],
    approach_vi=["Chọn từng mẫu số bằng một câu hỏi: đơn nào có khả năng vi phạm quy tắc này?", "Cộng ba `IF(…,1,0)` để đếm số vi phạm.", "Khóa dòng settings bằng `$`."],
    insight_en="A seller with 12 orders has one late parcel: 8.3%. Is it fair to coach them? What minimum volume would you require?", insight_vi="Một seller có 12 đơn, trễ một đơn: 8,3%. Nhắc nhở họ có công bằng không? Bạn sẽ yêu cầu số đơn tối thiểu là bao nhiêu?", required_functions=["ROUND", "IF"])


# ---------------------------------------------------------------- 904 NIM
def b904(rng, i):
    m = [3, 6, 9][i]
    items = [("Retail loans", "earning_asset", 800, 0.11), ("Business loans", "earning_asset", 700, 0.085), ("Government bonds", "earning_asset", 260, 0.035), ("Buildings and cash", "other_asset", 180, 0),
             ("Current accounts", "liability", 420, 0.002), ("Term deposits", "liability", 900, 0.052), ("Bonds issued", "liability", 220, 0.066)]
    rows = []
    for n, k, b, r in items:
        bal = round(b * rng.uniform(0.7, 1.3)) * 10
        rows.append({"item": n, "kind": k, "avg_balance": bal, "interest": round(bal * r * rng.uniform(0.9, 1.1) * m / 12, 1)})
    return {"book": rows, "settings": [{"months": m}]}


def _nim(f):
    d, m = f["book"], f["settings"].months[0]
    a, li = d[d.kind == "earning_asset"], d[d.kind == "liability"]
    nii = float(a.interest.sum() - li.interest.sum())
    return nii, nii * 12 / m / a.avg_balance.sum(), a.interest.sum() * 12 / m / a.avg_balance.sum(), li.interest.sum() * 12 / m / li.avg_balance.sum()


def r904(f):
    n = _nim(f)
    return pd.DataFrame([{"net_interest_income": xround(n[0], 1), "nim": xround(n[1], 4), "asset_yield": xround(n[2], 4), "cost_of_funds": xround(n[3], 4)}])


def _s(col, kind):
    return f'SUMIFS(book!{col}2:{col}8,book!B2:B8,"{kind}")'


_NII = f'({_s("D", "earning_asset")}-{_s("D", "liability")})'
X904 = summary(
    slug="excel-904-net-interest-margin", title="Net Interest Margin", title_vi="Net interest margin (NIM)", difficulty="medium", tags=["banking", "nim", "sumifs"],
    sheets=[Sheet("book", [C("item", "TEXT", "Balance sheet item", "Khoản mục"), C("kind", "TEXT", "earning_asset, other_asset or liability", "earning_asset, other_asset hoặc liability"), C("avg_balance", "INTEGER", "Average balance (billion VND)", "Số dư bình quân (tỷ VND)"), C("interest", "NUMERIC(10,2)", "Interest received (assets) or paid (liabilities) in the period", "Lãi thu (tài sản) hoặc lãi trả (nguồn vốn) trong kỳ")], "7 items in rows 2-8", "7 khoản mục ở dòng 2-8"),
            Sheet("settings", [C("months", "INTEGER", "Length of the period in months", "Độ dài kỳ báo cáo tính theo tháng")], *SET)],
    build=b904,
    cols=[(C("net_interest_income", "number", "interest received − interest paid, 1 decimal", "lãi thu − lãi trả, 1 chữ số"), f"=ROUND({_NII},1)"), (C("nim", "number", "annualised NIM, 4 decimals", "NIM quy năm, 4 chữ số"), f'=ROUND({_NII}*12/settings!A2/{_s("C", "earning_asset")},4)'),
          (C("asset_yield", "number", "annualised yield of the earning assets, 4 decimals", "lợi suất quy năm của tài sản sinh lãi, 4 chữ số"), f'=ROUND({_s("D", "earning_asset")}*12/settings!A2/{_s("C", "earning_asset")},4)'),
          (C("cost_of_funds", "number", "annualised cost of the liabilities, 4 decimals", "chi phí vốn quy năm, 4 chữ số"), f'=ROUND({_s("D", "liability")}*12/settings!A2/{_s("C", "liability")},4)')],
    wrong={"adds_interest_paid": ("Adds the interest paid to the interest received -> interest on deposits is a cost", "Cộng lãi trả vào lãi thu -> lãi trả cho tiền gửi là chi phí", {"A": "=ROUND(SUM(book!D2:D8),1)"}),
           "not_annualised": ("Forgets to annualise -> a 3 or 6 month margin looks tiny next to a yearly rate", "Quên quy năm -> margin của 3 hoặc 6 tháng trông rất nhỏ khi so với lãi suất năm", {"B": f'=ROUND({_NII}/{_s("C", "earning_asset")},4)'}),
           "all_assets": ("Divides by all assets -> buildings and cash earn no interest, NIM uses earning assets", "Chia cho mọi tài sản -> tòa nhà và tiền mặt không sinh lãi, NIM dùng tài sản sinh lãi", {"B": f'=ROUND({_NII}*12/settings!A2/({_s("C", "earning_asset")}+{_s("C", "other_asset")}),4)'})},
    reference=r904, round_inputs=lambda f: [(v, 4) for v in _nim(f)[1:]], formats={"A": {"format": "number", "decimals": 1}, "B": PCT, "C": PCT, "D": PCT},
    **ctx(SEN, "NIM is the first number investors read in a bank report: how much interest the bank keeps for each unit of money that earns interest.", "NIM là con số nhà đầu tư đọc đầu tiên trong báo cáo ngân hàng: ngân hàng giữ lại bao nhiêu lãi trên mỗi đồng tài sản sinh lãi."),
    rules=[("`net_interest_income` = interest of the `earning_asset` rows − interest of the `liability` rows.", "`net_interest_income` = lãi của các dòng `earning_asset` − lãi của các dòng `liability`.", "adds_interest_paid"),
           ("Every rate is **annualised**: × 12 ÷ `months`. `asset_yield` and `cost_of_funds` use their own interest and balance.", "Mọi tỷ lệ đều **quy năm**: × 12 ÷ `months`. `asset_yield` và `cost_of_funds` dùng lãi và số dư của riêng nhóm đó.", "not_annualised"),
           ("`nim` = annualised net interest income ÷ average balance of the **earning assets** only.", "`nim` = net interest income quy năm ÷ số dư bình quân của riêng **tài sản sinh lãi**.", "all_assets")],
    approach_en=["Use `SUMIFS` on `kind` to total the interest and the balances.", "Annualise with `*12/settings!A2`.", "Compute NIM from the unrounded income, then round once."],
    approach_vi=["Dùng `SUMIFS` theo `kind` để cộng lãi và số dư.", "Quy năm bằng `*12/settings!A2`.", "Tính NIM từ thu nhập lãi chưa làm tròn rồi mới làm tròn một lần."],
    insight_en="Interest rates rise. Term deposits are repriced in 3 months, home loans in 12. What happens to NIM in the meantime?", insight_vi="Lãi suất tăng. Tiền gửi có kỳ hạn đổi lãi suất sau 3 tháng, vay mua nhà sau 12 tháng. NIM sẽ thế nào trong khoảng giữa?", required_functions=["SUMIFS"])


# ---------------------------------------------------------------- 905 expected loss
def b905(rng, i):
    rows = []
    for k in range(8):
        lim = rng.randint(10, 90) * 10
        dr = round(lim * rng.uniform(0.4, 0.9) / 10) * 10
        col = rng.choice([0, 0, round(lim * rng.uniform(0.2, 0.6))])
        rows.append({"loan": f"L-{k + 101}", "credit_limit": lim, "drawn": dr, "pd": rng.choice([0.01, 0.025, 0.04, 0.08, 0.15]), "collateral": col})
    if i == 1:
        for k in (2, 5):
            rows[k]["collateral"] = rows[k]["credit_limit"] * 2
    if i == 2:
        for k in (1, 4, 6):
            rows[k]["collateral"] = round(rows[k]["credit_limit"] * 0.5)
    return {"loans": rows, "settings": [{"ccf": 0.5, "haircut": 0.3}]}


def _el(f):
    d, s = f["loans"], f["settings"].iloc[0]
    ead = d.drawn + s.ccf * (d.credit_limit - d.drawn)
    return d, ead, [max(0.0, 1 - c * (1 - s.haircut) / e) for c, e in zip(d.collateral, ead, strict=True)]


def r905(f):
    d, ead, lg = _el(f)
    lg = [xround(x, 4) for x in lg]
    return pd.DataFrame({"loan": d.loan, "ead": ead, "lgd": lg, "expected_loss": [xround(e * p * g, 2) for e, p, g in zip(ead, d.pd, lg, strict=True)]})


X905 = rowwise(
    slug="excel-905-expected-loss", title="Expected Loss = PD × LGD × EAD", title_vi="Expected loss = PD × LGD × EAD", difficulty="medium", tags=["banking", "credit-risk", "expected-loss"],
    sheets=[Sheet("loans", [C("loan", "TEXT", "Loan", "Khoản vay"), C("credit_limit", "INTEGER", "Credit limit (million VND)", "Hạn mức (triệu VND)"), C("drawn", "INTEGER", "Amount already used", "Số tiền đã dùng"), C("pd", "NUMERIC(5,3)", "Probability of default in 12 months", "Xác suất vỡ nợ trong 12 tháng"), C("collateral", "INTEGER", "Market value of the collateral, 0 = none", "Giá thị trường của tài sản bảo đảm, 0 = không có")], "8 loans in rows 2-9", "8 khoản vay ở dòng 2-9"),
            Sheet("settings", [C("ccf", "NUMERIC(5,3)", "Credit conversion factor: share of the unused limit drawn before default", "Hệ số chuyển đổi: phần hạn mức chưa dùng sẽ bị rút trước khi vỡ nợ"), C("haircut", "NUMERIC(5,3)", "Value lost when the collateral is sold (0.3 = 30%)", "Phần giá trị mất đi khi bán tài sản bảo đảm (0.3 = 30%)")], *SET)],
    build=b905, rows=range(2, 10), **lay("loans", "loan"),
    cols=[ref("loans", "loan", "Loan", "Khoản vay"), (C("ead", "number", "exposure at default", "dư nợ tại thời điểm vỡ nợ"), "=loans!C{r}+settings!$A$2*(loans!B{r}-loans!C{r})"),
          (C("lgd", "number", "share lost after selling the collateral, 4 decimals", "tỷ lệ mất sau khi bán tài sản bảo đảm, 4 chữ số"), "=ROUND(MAX(0,1-loans!E{r}*(1-settings!$B$2)/B{r}),4)"), (C("expected_loss", "number", "PD × LGD × EAD, 2 decimals", "PD × LGD × EAD, 2 chữ số"), "=ROUND(loans!D{r}*C{r}*B{r},2)")],
    wrong={"ead_is_drawn": ("Uses only the drawn amount -> customers in trouble use the rest of their limit first", "Chỉ dùng số tiền đã rút -> khách gặp khó thường rút thêm phần hạn mức còn lại trước khi vỡ nợ", {"B": "=loans!C{r}"}),
           "negative_lgd": ("Has no floor at 0 -> an over-secured loan gets a negative loss, as if a default earned money", "Không chặn ở 0 -> khoản vay thừa tài sản bảo đảm có tổn thất âm, như thể vỡ nợ lại sinh lời", {"C": "=ROUND(1-loans!E{r}*(1-settings!$B$2)/B{r},4)"}),
           "no_haircut": ("Takes the full market value of the collateral -> a forced sale brings less", "Lấy nguyên giá thị trường của tài sản -> bán phát mãi thu về ít hơn", {"C": "=ROUND(MAX(0,1-loans!E{r}/B{r}),4)"})},
    reference=r905, round_inputs=lambda f: [(x, 4) for x in _el(f)[2]] + [(e * p * xround(g, 4), 2) for e, p, g in zip(_el(f)[1], _el(f)[0].pd, _el(f)[2], strict=True)],
    formats={"C": PCT, "D": MONEY}, **ctx(SEN, "Before pricing a loan, the bank estimates how much it will lose on average. That number is the expected loss.", "Trước khi định giá một khoản vay, ngân hàng ước lượng trung bình sẽ mất bao nhiêu. Con số đó là expected loss."),
    rules=[("`ead` = `drawn` + `ccf` × unused limit (`credit_limit` − `drawn`).", "`ead` = `drawn` + `ccf` × hạn mức chưa dùng (`credit_limit` − `drawn`).", "ead_is_drawn"),
           ("`lgd` = 1 − recovered value ÷ `ead`, 4 decimals, and never below **0**.", "`lgd` = 1 − giá trị thu hồi ÷ `ead`, 4 chữ số, và không bao giờ dưới **0**.", "negative_lgd"),
           ("Recovered value = `collateral` × (1 − `haircut`). `expected_loss` = `pd` × `lgd` (rounded) × `ead`, 2 decimals.", "Giá trị thu hồi = `collateral` × (1 − `haircut`). `expected_loss` = `pd` × `lgd` (đã làm tròn) × `ead`, 2 chữ số.", "no_haircut")],
    approach_en=["Build the three parts in separate columns; each one is easy to check.", "`MAX(0, …)` sets the floor of the LGD.", "Multiply the three parts and round once."],
    approach_vi=["Tính ba thành phần ở ba cột riêng, dễ kiểm tra từng phần.", "`MAX(0, …)` chặn dưới cho LGD.", "Nhân ba thành phần rồi làm tròn một lần."],
    insight_en="Two loans have the same expected loss: one has high PD and low LGD, the other the opposite. Would you manage them the same way?", insight_vi="Hai khoản vay có cùng expected loss: một khoản PD cao, LGD thấp, khoản kia ngược lại. Bạn có quản lý chúng giống nhau không?", required_functions=["MAX", "ROUND"])


# ---------------------------------------------------------------- 906 reorder point
def b906(rng, i):
    rows = []
    for k in range(8):
        dm, lt = rng.randint(8, 60), rng.choice([2, 3, 5, 6, 7, 8, 10, 12])
        rows.append({"sku": f"SKU-{k + 1:02d}", "daily_demand": dm, "demand_sd": rng.randint(2, max(3, dm // 2)), "lead_time_days": lt, "on_hand": int(dm * lt * rng.uniform(0.5, 2.2)), "on_order": rng.choice([0, 0, dm * 5])})
    if i == 2:
        for k in (1, 5):  # low on the shelf, but a big delivery is already on its way
            rows[k].update(on_hand=rows[k]["daily_demand"] * 2, on_order=rows[k]["daily_demand"] * 40)
    return {"stock": rows, "settings": [{"z": 1.65}]}


def r906(f):
    d, z = f["stock"], f["settings"].z[0]
    ss = [math.ceil(xround(z * s * math.sqrt(lt), 9)) for s, lt in zip(d.demand_sd, d.lead_time_days, strict=True)]
    rop = [a * b + c for a, b, c in zip(d.daily_demand, d.lead_time_days, ss, strict=True)]
    return pd.DataFrame({"sku": d.sku, "safety_stock": ss, "reorder_point": rop, "decision": ["Order" if h + o <= r else "Wait" for h, o, r in zip(d.on_hand, d.on_order, rop, strict=True)]})


X906 = rowwise(
    slug="excel-906-reorder-point", title="Safety Stock and Reorder Point", title_vi="Safety stock và reorder point", difficulty="medium", tags=["supply-chain", "safety-stock", "reorder-point"],
    sheets=[Sheet("stock", [C("sku", "TEXT", "Product", "Sản phẩm"), C("daily_demand", "INTEGER", "Average units sold per day", "Lượng bán trung bình mỗi ngày"), C("demand_sd", "INTEGER", "Standard deviation of the daily demand", "Độ lệch chuẩn của nhu cầu ngày"), C("lead_time_days", "INTEGER", "Days between order and delivery", "Số ngày từ lúc đặt đến lúc nhận hàng"), C("on_hand", "INTEGER", "Units in the warehouse", "Số lượng trong kho"), C("on_order", "INTEGER", "Units already ordered, not received yet", "Số lượng đã đặt, chưa nhận")], "8 products in rows 2-9", "8 sản phẩm ở dòng 2-9"),
            Sheet("settings", [C("z", "NUMERIC(5,3)", "Service factor: 1.65 covers about 95% of the cycles", "Hệ số phục vụ: 1.65 bảo vệ khoảng 95% chu kỳ")], *SET)],
    build=b906, rows=range(2, 10), **lay("stock", "sku"),
    cols=[ref("stock", "sku", "Product", "Sản phẩm"), (C("safety_stock", "number", "buffer, rounded up", "lượng đệm, làm tròn lên"), "=ROUNDUP(settings!$A$2*stock!C{r}*SQRT(stock!D{r}),0)"), (C("reorder_point", "number", "stock level that triggers an order", "mức tồn kích hoạt đặt hàng"), "=stock!B{r}*stock!D{r}+B{r}"),
          (C("decision", "text", "Order or Wait", "Order hoặc Wait"), '=IF(stock!E{r}+stock!F{r}<=C{r},"Order","Wait")')],
    wrong={"no_square_root": ("Multiplies by the lead time itself -> daily ups and downs partly cancel out, so the risk grows with its square root", "Nhân thẳng với lead time -> biến động từng ngày bù trừ một phần cho nhau nên rủi ro chỉ tăng theo căn bậc hai", {"B": "=ROUNDUP(settings!$A$2*stock!C{r}*stock!D{r},0)"}),
           "no_buffer": ("Leaves out the safety stock -> half of the time, demand is above average and the shelf is empty", "Bỏ safety stock -> khoảng một nửa số lần nhu cầu cao hơn trung bình và kệ hàng sẽ trống", {"C": "=stock!B{r}*stock!D{r}"}),
           "ignores_on_order": ("Forgets the units already ordered -> the same need is ordered twice", "Quên hàng đang về -> đặt hai lần cho cùng một nhu cầu", {"D": '=IF(stock!E{r}<=C{r},"Order","Wait")'})},
    reference=r906, **ctx(VELA, "Ordering too late empties the shelf; ordering too early freezes cash. The reorder point says when to order.", "Đặt hàng quá trễ thì hết hàng, đặt quá sớm thì chôn vốn. Reorder point cho biết khi nào cần đặt."),
    rules=[("`safety_stock` = `z` × `demand_sd` × √`lead_time_days`, rounded **up**.", "`safety_stock` = `z` × `demand_sd` × √`lead_time_days`, làm tròn **lên**.", "no_square_root"),
           ("`reorder_point` = `daily_demand` × `lead_time_days` + `safety_stock`.", "`reorder_point` = `daily_demand` × `lead_time_days` + `safety_stock`.", "no_buffer"),
           ("`decision` = `Order` when `on_hand` + `on_order` ≤ `reorder_point`, otherwise `Wait`.", "`decision` = `Order` khi `on_hand` + `on_order` ≤ `reorder_point`, ngược lại `Wait`.", "ignores_on_order")],
    approach_en=["`SQRT` for the lead time, `ROUNDUP(…,0)` for whole units.", "Expected demand during the lead time + buffer = reorder point.", "Compare the inventory position (on hand + on order), not only the shelf."],
    approach_vi=["`SQRT` cho lead time, `ROUNDUP(…,0)` để ra số nguyên.", "Nhu cầu dự kiến trong lead time + lượng đệm = reorder point.", "So sánh inventory position (trong kho + đang về), không chỉ hàng trên kệ."],
    insight_en="Going from 95% to 99% service moves z from 1.65 to 2.33. Which products deserve it?", insight_vi="Tăng mức phục vụ từ 95% lên 99% khiến z đi từ 1.65 lên 2.33. Sản phẩm nào xứng đáng?", required_functions=["SQRT", "ROUNDUP"])


# ---------------------------------------------------------------- 907 moving average
def b907(rng, i):
    lvl = rng.randint(200, 500)
    return {"demand": [{"month": dt.date(2026, m, 1), "units": int(lvl * rng.uniform(0.75, 1.35))} for m in range(1, 13)]}


def _ma(f):
    u = list(f["demand"].units)
    return [(xround(sum(u[k - 3:k]) / 3, 1), u[k]) for k in range(3, 12)]


def r907(f):
    m = _ma(f)
    return pd.DataFrame({"month": [serial(d) for d in f["demand"].month][3:], "forecast": [a for a, _ in m], "error": [xround(a - u, 1) for a, u in m], "abs_pct_error": [xround(abs(xround(a - u, 1)) / u, 4) for a, u in m]})


R7 = range(2, 11)
X907 = table(
    slug="excel-907-moving-average-forecast", title="A Three-Month Moving Average Forecast", title_vi="Dự báo bằng trung bình trượt ba tháng", difficulty="easy", tags=["forecast", "moving-average"],
    sheets=[Sheet("demand", [C("month", "DATE", "First day of the month", "Ngày đầu tháng"), C("units", "INTEGER", "Parcels shipped", "Số kiện đã gửi")], "12 months in rows 2-13", "12 tháng ở dòng 2-13")], build=b907, rows=R7,
    cols=[C("month", "date", "April to December (`demand!A5`…)", "Tháng 4 đến tháng 12 (`demand!A5`…)"), C("forecast", "number", "mean of the three months before, 1 decimal", "trung bình ba tháng liền trước, 1 chữ số"), C("error", "number", "forecast − actual, 1 decimal", "dự báo − thực tế, 1 chữ số"), C("abs_pct_error", "number", "|error| ÷ actual, 4 decimals", "|sai số| ÷ thực tế, 4 chữ số")],
    solution={k: v for r in R7 for k, v in ((f"A{r}", f"=demand!A{r + 3}"), (f"B{r}", f"=ROUND(AVERAGE(demand!B{r}:B{r + 2}),1)"), (f"C{r}", f"=ROUND(B{r}-demand!B{r + 3},1)"), (f"D{r}", f"=ROUND(ABS(C{r})/demand!B{r + 3},4)"))},
    wrong={"uses_current_month": ("Includes the month being forecast -> on forecast day that number does not exist yet", "Dùng cả tháng đang dự báo -> vào ngày dự báo, con số đó chưa tồn tại", {f"B{r}": f"=ROUND(AVERAGE(demand!B{r + 1}:B{r + 3}),1)" for r in R7}),
           "reversed_error": ("Computes actual − forecast -> an over-forecast shows as negative", "Tính thực tế − dự báo -> dự báo cao hơn thực tế lại thành số âm", {f"C{r}": f"=ROUND(demand!B{r + 3}-B{r},1)" for r in R7}),
           "divides_by_forecast": ("Divides by the forecast -> the error is measured against what really happened", "Chia cho dự báo -> sai số phải đo so với thực tế", {f"D{r}": f"=ROUND(ABS(C{r})/B{r},4)" for r in R7})},
    reference=r907, round_inputs=lambda f: [(abs(xround(a - u, 1)) / u, 4) for a, u in _ma(f)], formats={"A": {"format": "date"}, "B": {"format": "number", "decimals": 1}, "C": {"format": "number", "decimals": 1}, "D": PCT},
    order_note_en="April to December, one row per month.", order_note_vi="Tháng 4 đến tháng 12, mỗi tháng một dòng.",
    layout_en="Row 2 is April: the first month that has three months before it.", layout_vi="Dòng 2 là tháng 4: tháng đầu tiên có đủ ba tháng trước đó.",
    **ctx(VELA, "Next month's number of drivers depends on the number of parcels. Start with the simplest honest forecast and measure how wrong it is.", "Số tài xế của tháng sau phụ thuộc vào số kiện hàng. Hãy bắt đầu bằng cách dự báo đơn giản nhất rồi đo xem nó sai bao nhiêu."),
    rules=[("`forecast` = average of the **three previous** months, 1 decimal. The forecast of April uses January to March.", "`forecast` = trung bình của **ba tháng liền trước**, 1 chữ số. Dự báo tháng 4 dùng tháng 1 đến tháng 3.", "uses_current_month"),
           ("`error` = `forecast` − actual, 1 decimal: positive means too many drivers were planned.", "`error` = `forecast` − thực tế, 1 chữ số: số dương nghĩa là đã xếp dư tài xế.", "reversed_error"),
           ("`abs_pct_error` = absolute value of `error` ÷ **actual** units, 4 decimals.", "`abs_pct_error` = giá trị tuyệt đối của `error` ÷ số kiện **thực tế**, 4 chữ số.", "divides_by_forecast")],
    approach_en=["In row 2 (April): `AVERAGE(demand!B2:B4)`; the range slides down when you fill.", "The actual of April is in `demand!B5`, three rows below.", "`ABS` removes the sign for the percentage."],
    approach_vi=["Ở dòng 2 (tháng 4): `AVERAGE(demand!B2:B4)`; vùng này trượt xuống khi kéo công thức.", "Số thực tế của tháng 4 nằm ở `demand!B5`, thấp hơn ba dòng.", "`ABS` bỏ dấu khi tính phần trăm."],
    insight_en="In a growing business, is a moving average too high or too low? Why?", insight_vi="Với doanh nghiệp đang tăng trưởng, trung bình trượt sẽ dự báo cao hơn hay thấp hơn thực tế? Vì sao?", required_functions=["AVERAGE", "ABS"])

XL_PROBLEMS = {
    "ecm-business-model": [X901], "ecm-promotion-basket": [X902], "ecm-returns-sellers": [X903], "bnk-business-model": [X904],
    "bnk-lending-scorecard": [X905], "scm-inventory-planning": [X906], "scm-demand-forecast": [X907],
}
