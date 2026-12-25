# scripts/authoring/domain_excel2.py
"""Domain knowledge courses, second set of Excel problems: excel-908 … excel-919. Companies and data are invented."""

from __future__ import annotations

import datetime as dt
import math

import pandas as pd

from domain_excel import MONEY, PCT, SET, C, ctx, lay, ref
from domain_sql import LUMO, SEN, VELA
from excel_authoring import Sheet, rowwise, serial, table, xround

INT, NUM = "INTEGER", "NUMERIC(8,4)"


def D(*c):
    return pd.DataFrame(dict(c))


def col(name, kind, en, vi, f):
    return (C(name, kind, en, vi), f)


def Z(*s):
    return zip(*s, strict=True)


# ---------------------------------------------------------------- 908 price and volume effects
def b908(rng, i):
    rows = []
    for n in ("Coffee", "Tea", "Snacks", "Milk", "Juice", "Noodles"):
        p0, u0 = rng.randint(20, 90), rng.randint(200, 900)
        rows.append({"product": n, "price_before": p0, "units_before": u0, "price_after": p0 + rng.choice([-12, -6, 5, 9, 14]), "units_after": u0 + rng.choice([-150, -60, 40, 130, 180])})
    if i == 2:
        rows[2].update(price_before=80, price_after=50, units_before=500, units_after=520)
    return {"sales": rows}


def r908(f):
    d = f["sales"]
    v, p = (d.units_after - d.units_before) * d.price_before, (d.price_after - d.price_before) * d.units_after
    return D(("product", d["product"]), ("revenue_change", v + p), ("volume_effect", v), ("price_effect", p), ("main_driver", ["Price" if abs(a) > abs(b) else "Volume" for a, b in Z(p, v)]))


X908 = rowwise(
    slug="excel-908-price-volume", title="Price Effect or Volume Effect?", title_vi="Do giá hay do số lượng?", difficulty="easy", tags=["revenue", "variance", "decomposition"],
    sheets=[Sheet("sales", [C("product", "TEXT", "Product", "Sản phẩm"), C("price_before", INT, "Price last month (thousand VND)", "Giá tháng trước (nghìn VND)"), C("units_before", INT, "Units last month", "Số bán tháng trước"), C("price_after", INT, "Price this month", "Giá tháng này"), C("units_after", INT, "Units this month", "Số bán tháng này")], "6 products in rows 2-7", "6 sản phẩm ở dòng 2-7")],
    build=b908, rows=range(2, 8), **lay("sales", "product"),
    cols=[ref("sales", "product", "Product", "Sản phẩm"), col("revenue_change", "number", "revenue this month − last month", "doanh thu tháng này − tháng trước", "=sales!D{r}*sales!E{r}-sales!B{r}*sales!C{r}"),
          col("volume_effect", "number", "change caused by the units", "phần do số lượng", "=(sales!E{r}-sales!C{r})*sales!B{r}"), col("price_effect", "number", "change caused by the price", "phần do giá", "=(sales!D{r}-sales!B{r})*sales!E{r}"),
          col("main_driver", "text", "Price or Volume", "Price hoặc Volume", '=IF(ABS(D{r})>ABS(C{r}),"Price","Volume")')],
    wrong={"volume_at_new_price": ("Values the units at the new price -> part of the price change is counted twice", "Nhân số lượng với giá mới -> một phần thay đổi giá bị tính hai lần", {"C": "=(sales!E{r}-sales!C{r})*sales!D{r}"}),
           "price_on_old_units": ("Applies the price change to the old units -> the two effects no longer add up", "Áp thay đổi giá lên số lượng cũ -> hai phần không còn cộng lại đủ", {"D": "=(sales!D{r}-sales!B{r})*sales!C{r}"}),
           "forgets_abs": ("Compares signed numbers -> a large price cut looks smaller than a tiny gain", "So sánh số có dấu -> đợt giảm giá mạnh trông nhỏ hơn một mức tăng rất ít", {"E": '=IF(D{r}>C{r},"Price","Volume")'})},
    reference=r908, **ctx(LUMO, "Revenue moved. The category manager asks the usual question: did we sell more, or did we only change the price?", "Doanh thu thay đổi. Category manager hỏi câu quen thuộc: ta bán được nhiều hơn, hay chỉ là đổi giá?"),
    rules=[("`volume_effect` = change in units × the **old** price.", "`volume_effect` = thay đổi số lượng × giá **cũ**.", "volume_at_new_price"), ("`price_effect` = change in price × the **new** units. Both effects add up to `revenue_change`.", "`price_effect` = thay đổi giá × số lượng **mới**. Hai phần cộng lại bằng `revenue_change`.", "price_on_old_units"),
           ("`main_driver` = the effect with the larger size, whatever its sign.", "`main_driver` = phần có độ lớn cao hơn, bất kể dấu.", "forgets_abs")],
    approach_en=["Always check that C + D = B.", "`ABS` compares sizes."], approach_vi=["Luôn kiểm tra C + D = B.", "`ABS` dùng để so độ lớn."],
    insight_en="Revenue is flat, but the volume effect is −20%. What is happening?", insight_vi="Doanh thu đi ngang nhưng volume effect là −20%. Chuyện gì đang diễn ra?", required_functions=["ABS", "IF"])


# ---------------------------------------------------------------- 909 elasticity
def b909(rng, i):
    rows = []
    for k, n in enumerate(("Rice", "Shampoo", "Chocolate", "Detergent", "Perfume", "Batteries")):
        p, u = rng.randint(50, 200), rng.randint(300, 900)
        cut = rng.uniform(0.08, 0.3)
        e = [0.4, 1.6, 2.4, 0.7, 2.1, 0.5][k] * rng.uniform(0.85, 1.15)
        rows.append({"product": n, "old_price": p, "new_price": round(p * (1 - cut)), "old_units": u, "new_units": round(u * (1 + cut * e))})
    return {"tests": rows}


def _arc(a, b):
    return (b - a) / ((a + b) / 2)


def r909(f):
    d = f["tests"]
    p = [xround(_arc(a, b), 4) for a, b in Z(d.old_price, d.new_price)]
    u = [xround(_arc(a, b), 4) for a, b in Z(d.old_units, d.new_units)]
    e = [xround(b / a, 2) for a, b in Z(p, u)]
    return D(("product", d["product"]), ("price_change", p), ("units_change", u), ("elasticity", e), ("verdict", ["Elastic" if abs(x) > 1 else "Inelastic" for x in e]))


X909 = rowwise(
    slug="excel-909-price-elasticity", title="Price Elasticity", title_vi="Độ co giãn của cầu theo giá", difficulty="medium", tags=["pricing", "elasticity"],
    sheets=[Sheet("tests", [C("product", "TEXT", "Product", "Sản phẩm"), C("old_price", INT, "Price before the test (thousand VND)", "Giá trước thử nghiệm (nghìn VND)"), C("new_price", INT, "Price during the test", "Giá khi thử nghiệm"), C("old_units", INT, "Units before", "Số bán trước"), C("new_units", INT, "Units during", "Số bán khi thử")], "6 products in rows 2-7", "6 sản phẩm ở dòng 2-7")],
    build=b909, rows=range(2, 8), **lay("tests", "product"),
    cols=[ref("tests", "product", "Product", "Sản phẩm"), col("price_change", "number", "change ÷ midpoint, 4 decimals", "thay đổi ÷ điểm giữa, 4 chữ số", "=ROUND((tests!C{r}-tests!B{r})/AVERAGE(tests!B{r}:C{r}),4)"),
          col("units_change", "number", "change ÷ midpoint, 4 decimals", "thay đổi ÷ điểm giữa, 4 chữ số", "=ROUND((tests!E{r}-tests!D{r})/AVERAGE(tests!D{r}:E{r}),4)"), col("elasticity", "number", "units change ÷ price change, 2 decimals", "thay đổi số lượng ÷ thay đổi giá, 2 chữ số", "=ROUND(C{r}/B{r},2)"),
          col("verdict", "text", "Elastic or Inelastic", "Elastic hoặc Inelastic", '=IF(ABS(D{r})>1,"Elastic","Inelastic")')],
    wrong={"old_value_base": ("Divides by the old value -> going down and back up gives two different elasticities", "Chia cho giá trị cũ -> giảm rồi tăng lại cho hai độ co giãn khác nhau", {"B": "=ROUND((tests!C{r}-tests!B{r})/tests!B{r},4)", "C": "=ROUND((tests!E{r}-tests!D{r})/tests!D{r},4)"}),
           "upside_down": ("Divides price by units", "Lấy thay đổi giá chia cho thay đổi số lượng", {"D": "=ROUND(B{r}/C{r},2)"}),
           "forgets_minus": ("Elasticity is normally negative -> without ABS nothing is ever elastic", "Độ co giãn thường là số âm -> không có ABS thì không gì là Elastic", {"E": '=IF(D{r}>1,"Elastic","Inelastic")'})},
    reference=r909, round_inputs=lambda f: [(v, 4) for a, b in (("old_price", "new_price"), ("old_units", "new_units")) for v in map(_arc, f["tests"][a], f["tests"][b])] + [(b / a, 2) for a, b in Z(r909(f).price_change, r909(f).units_change)],
    formats={"B": PCT, "C": PCT, "D": MONEY}, **ctx(LUMO, "A price test ran on six products. If customers react strongly, a lower price increases revenue. If not, the discount is simply a gift.", "Sáu sản phẩm vừa được thử giá mới. Nếu khách phản ứng mạnh, giảm giá sẽ tăng doanh thu. Nếu không, khoản giảm giá chỉ là quà tặng."),
    rules=[("Changes use the **midpoint**: (new − old) ÷ average of old and new, 4 decimals.", "Mức thay đổi tính theo **điểm giữa**: (mới − cũ) ÷ trung bình của cũ và mới, 4 chữ số.", "old_value_base"), ("`elasticity` = `units_change` ÷ `price_change` (rounded values), 2 decimals.", "`elasticity` = `units_change` ÷ `price_change` (số đã làm tròn), 2 chữ số.", "upside_down"),
           ("`verdict` = `Elastic` when the **size** of the elasticity is above 1, else `Inelastic`.", "`verdict` = `Elastic` khi **độ lớn** của elasticity trên 1, ngược lại `Inelastic`.", "forgets_minus")],
    approach_en=["`AVERAGE(B2:C2)` is the midpoint.", "Elasticity −2: a price 1% lower sells about 2% more."], approach_vi=["`AVERAGE(B2:C2)` là điểm giữa.", "Elasticity −2: giảm giá 1% thì bán thêm khoảng 2%."],
    insight_en="A product is elastic, so its revenue rises with the discount. Does its profit rise too?", insight_vi="Sản phẩm co giãn mạnh nên giảm giá làm doanh thu tăng. Lợi nhuận có tăng theo không?", required_functions=["ROUND", "ABS"])


# ---------------------------------------------------------------- 910 GMROI
def b910(rng, i):
    rows = []
    for k, n in enumerate(("Beauty", "Toys", "Kitchen", "Garden", "Sport", "Books", "Pets")):
        s = rng.randint(300, 1500)
        m = rng.uniform(0.18, 0.5)
        g = s * m
        rows.append({"category": n, "net_sales": s, "cogs": round(s - g), "avg_inventory": round(g / rng.choice([0.7, 1.1, 1.8, 2.6, 3.4]))})
    return {"categories": rows, "settings": [{"target_gmroi": 1.5}]}


def r910(f):
    d, t = f["categories"], f["settings"].target_gmroi[0]
    g = d.net_sales - d.cogs
    r = [xround(a / b, 2) for a, b in Z(g, d.avg_inventory)]
    return D(("category", d.category), ("margin_pct", [xround(a / b, 4) for a, b in Z(g, d.net_sales)]), ("gmroi", r), ("verdict", ["Grow" if x >= t else "Review" for x in r]))


X910 = rowwise(
    slug="excel-910-gmroi", title="GMROI: What Does the Stock Earn?", title_vi="GMROI: tồn kho sinh lời bao nhiêu?", difficulty="easy", tags=["retail", "gmroi", "inventory"],
    sheets=[Sheet("categories", [C("category", "TEXT", "Category", "Ngành hàng"), C("net_sales", INT, "Net sales of the year (million VND)", "Doanh thu thuần cả năm (triệu VND)"), C("cogs", INT, "Cost of goods sold", "Giá vốn hàng bán"), C("avg_inventory", INT, "Average inventory at cost", "Tồn kho bình quân theo giá vốn")], "7 categories in rows 2-8", "7 ngành hàng ở dòng 2-8"), Sheet("settings", [C("target_gmroi", NUM, "Target GMROI", "GMROI mục tiêu")], *SET)],
    build=b910, rows=range(2, 9), **lay("categories", "category"),
    cols=[ref("categories", "category", "Category", "Ngành hàng"), col("margin_pct", "number", "gross margin ÷ net sales, 4 decimals", "lợi nhuận gộp ÷ doanh thu thuần, 4 chữ số", "=ROUND((categories!B{r}-categories!C{r})/categories!B{r},4)"),
          col("gmroi", "number", "gross margin ÷ average inventory, 2 decimals", "lợi nhuận gộp ÷ tồn kho bình quân, 2 chữ số", "=ROUND((categories!B{r}-categories!C{r})/categories!D{r},2)"), col("verdict", "text", "Grow or Review", "Grow hoặc Review", '=IF(C{r}>=settings!$A$2,"Grow","Review")')],
    wrong={"markup": ("Divides by the cost -> that is a markup, always higher than the margin", "Chia cho giá vốn -> đó là markup, luôn cao hơn margin", {"B": "=ROUND((categories!B{r}-categories!C{r})/categories!C{r},4)"}),
           "sales_over_stock": ("Uses sales instead of gross margin -> selling at cost would look profitable", "Dùng doanh thu thay cho lợi nhuận gộp -> bán bằng giá vốn cũng trông như có lãi", {"C": "=ROUND(categories!B{r}/categories!D{r},2)"}),
           "relative_target": ("Forgets the $ signs -> from row 3 the target is an empty cell", "Quên dấu $ -> từ dòng 3 mục tiêu là ô trống", {"D": '=IF(C{r}>=settings!A{r},"Grow","Review")'})},
    reference=r910, round_inputs=lambda f: [((a - b) / a, 4) for a, b in Z(f["categories"].net_sales, f["categories"].cogs)] + [((a - b) / c, 2) for a, b, c in Z(f["categories"].net_sales, f["categories"].cogs, f["categories"].avg_inventory)],
    formats={"B": PCT, "C": MONEY}, **ctx(LUMO, "Two categories have the same margin, but one needs three times more stock. GMROI shows how much gross margin each dong of stock brings.", "Hai ngành hàng có cùng margin, nhưng một ngành cần lượng tồn gấp ba. GMROI cho biết mỗi đồng tồn kho mang về bao nhiêu lợi nhuận gộp."),
    rules=[("`margin_pct` = (net sales − cost) ÷ **net sales**, 4 decimals.", "`margin_pct` = (doanh thu − giá vốn) ÷ **doanh thu**, 4 chữ số.", "markup"), ("`gmroi` = **gross margin** ÷ average inventory at cost, 2 decimals.", "`gmroi` = **lợi nhuận gộp** ÷ tồn kho bình quân theo giá vốn, 2 chữ số.", "sales_over_stock"),
           ("`verdict` = `Grow` when `gmroi` ≥ `target_gmroi` (one setting for all rows), else `Review`.", "`verdict` = `Grow` khi `gmroi` ≥ `target_gmroi` (một thiết lập cho mọi dòng), ngược lại `Review`.", "relative_target")],
    approach_en=["Same numerator, two denominators.", "Lock the target with `$A$2`."], approach_vi=["Cùng tử số, hai mẫu số.", "Khóa mục tiêu bằng `$A$2`."],
    insight_en="Beauty has a low GMROI and a high margin. Would you change the price or the stock?", insight_vi="Beauty có GMROI thấp nhưng margin cao. Bạn sẽ thay đổi giá hay lượng tồn?", required_functions=["ROUND", "IF"])


# ---------------------------------------------------------------- 911 seller payout
def b911(rng, i):
    rows = []
    for k in range(7):
        g = rng.randint(200, 900) * 10
        rows.append({"seller": f"Seller {'ABCDEFG'[k]}", "gmv": g, "refunds": round(g * rng.choice([0, 0.05, 0.1, 0.2])), "commission_rate": rng.choice([0.06, 0.08, 0.12]), "late_orders": rng.choice([0, 1, 2, 3])})
    rows[1]["refunds"] = round(rows[1]["gmv"] * 0.15)
    rows[3].update(gmv=600, refunds=420, commission_rate=0.12, late_orders=1)
    if i == 1:
        rows[2]["late_orders"] = 14
        rows[5]["late_orders"] = 9
    return {"sellers": rows, "settings": [{"fee_per_late": 50, "fee_cap": 300, "min_payout": 500}]}


def r911(f):
    d, s = f["sellers"], f["settings"].iloc[0]
    cm = [xround((g - r) * c, 0) for g, r, c in Z(d.gmv, d.refunds, d.commission_rate)]
    fee = [min(x * s.fee_per_late, s.fee_cap) for x in d.late_orders]
    pay = [g - r - c - x for g, r, c, x in Z(d.gmv, d.refunds, cm, fee)]
    return D(("seller", d.seller), ("commission", cm), ("late_fee", fee), ("payout", pay), ("status", ["Pay" if p >= s.min_payout else "Hold" for p in pay]))


X911 = rowwise(
    slug="excel-911-seller-payout", title="Weekly Seller Payout", title_vi="Bảng thanh toán hằng tuần cho seller", difficulty="easy", tags=["marketplace", "payout", "min"],
    sheets=[Sheet("sellers", [C("seller", "TEXT", "Seller", "Người bán"), C("gmv", INT, "Delivered value (thousand VND)", "Giá trị đã giao (nghìn VND)"), C("refunds", INT, "Refunds of the week", "Hoàn tiền trong tuần"), C("commission_rate", NUM, "Commission (0.08 = 8%)", "Hoa hồng (0.08 = 8%)"), C("late_orders", INT, "Orders shipped late", "Số đơn gửi trễ")], "7 sellers in rows 2-8", "7 seller ở dòng 2-8"),
            Sheet("settings", [C("fee_per_late", INT, "Fee per late order", "Phí mỗi đơn trễ"), C("fee_cap", INT, "Highest late fee per week", "Mức phí trễ tối đa mỗi tuần"), C("min_payout", INT, "Smallest amount transferred", "Số tiền tối thiểu để chuyển khoản")], *SET)],
    build=b911, rows=range(2, 9), **lay("sellers", "seller"),
    cols=[ref("sellers", "seller", "Seller", "Người bán"), col("commission", "number", "0 decimals", "0 chữ số", "=ROUND((sellers!B{r}-sellers!C{r})*sellers!D{r},0)"), col("late_fee", "number", "capped fee", "phí đã áp mức trần", "=MIN(sellers!E{r}*settings!$A$2,settings!$B$2)"),
          col("payout", "number", "amount owed to the seller", "số tiền phải trả seller", "=sellers!B{r}-sellers!C{r}-B{r}-C{r}"), col("status", "text", "Pay or Hold", "Pay hoặc Hold", '=IF(D{r}>=settings!$C$2,"Pay","Hold")')],
    wrong={"commission_on_gmv": ("Charges commission on refunded orders too", "Thu hoa hồng cả trên đơn đã hoàn tiền", {"B": "=ROUND(sellers!B{r}*sellers!D{r},0)"}),
           "no_cap": ("Forgets the weekly cap", "Quên mức trần hằng tuần", {"C": "=sellers!E{r}*settings!$A$2"}),
           "refund_not_deducted": ("Pays the seller for refunded orders", "Trả tiền cho seller cả phần đơn đã hoàn", {"D": "=sellers!B{r}-B{r}-C{r}"})},
    reference=r911, round_inputs=lambda f: [((g - r) * c, 0) for g, r, c in Z(f["sellers"].gmv, f["sellers"].refunds, f["sellers"].commission_rate)],
    **ctx(LUMO, "Every Monday the marketplace pays its sellers. One wrong formula means hundreds of angry messages.", "Mỗi thứ Hai, sàn thanh toán cho seller. Một công thức sai là hàng trăm tin nhắn giận dữ."),
    rules=[("`commission` = (`gmv` − `refunds`) × `commission_rate`, 0 decimals.", "`commission` = (`gmv` − `refunds`) × `commission_rate`, 0 chữ số.", "commission_on_gmv"), ("`late_fee` = `late_orders` × `fee_per_late`, at most `fee_cap`.", "`late_fee` = `late_orders` × `fee_per_late`, tối đa bằng `fee_cap`.", "no_cap"),
           ("`payout` = `gmv` − `refunds` − `commission` − `late_fee`. `status` = `Pay` when it reaches `min_payout`, else `Hold` (carried to next week).", "`payout` = `gmv` − `refunds` − `commission` − `late_fee`. `status` = `Pay` khi đạt `min_payout`, ngược lại `Hold` (chuyển sang tuần sau).", "refund_not_deducted")],
    approach_en=["`MIN(fee, cap)` sets a ceiling.", "Lock every setting with `$`."], approach_vi=["`MIN(phí, trần)` đặt mức tối đa.", "Khóa mọi thiết lập bằng `$`."],
    insight_en="A refund arrives after the seller was paid. How should next week's sheet handle it?", insight_vi="Khách được hoàn tiền sau khi seller đã nhận thanh toán. Bảng tuần sau nên xử lý thế nào?", required_functions=["MIN", "ROUND"])


# ---------------------------------------------------------------- 912 loan schedule
def b912(rng, i):
    return {"loan": [{"principal": rng.randint(24, 120) * 1000 + rng.randint(1, 99) * 10 + 7, "annual_rate": rng.choice([0.09, 0.105, 0.12, 0.144]), "months": 12}]}


def _sched(f):
    p, a = float(f["loan"].principal[0]), float(f["loan"].annual_rate[0])
    r = a / 12
    raw = p * r / (1 - (1 + r) ** -12)
    pay, bal, rows, ties = xround(raw, 0), p, [], [(raw, 0)]
    for k in range(1, 13):
        ties.append((bal * r, 0))
        it = xround(bal * r, 0)
        x = pay if k < 12 else bal + it
        rows.append((k, x, it, x - it, bal - (x - it)))
        bal -= x - it
    return rows, ties


R12 = range(2, 14)


def _loan(first="loan!$A$2", rate="loan!$B$2/12", base="{open}", last="{open}+C{r}"):
    out = {}
    for r in R12:
        o = "loan!$A$2" if r == 2 else f"E{r - 1}"
        fm = {"A": str(r - 1) if r == 2 else f"=A{r - 1}+1", "B": f"=ROUND(-PMT({rate},12,loan!$A$2),0)" if r < 13 else "=" + last, "C": f"=ROUND({base}*{rate},0)", "D": "=B{r}-C{r}", "E": "={open}-D{r}"}
        out |= {f"{k}{r}": v.replace("{open}", o).replace("{r}", str(r)) for k, v in fm.items()}
    out["A2"] = "=1"
    return out


_ok912 = _loan()


def _diff(**k):
    w = _loan(**k)
    return {c: v for c, v in w.items() if v != _ok912[c]}


X912 = table(
    slug="excel-912-loan-schedule", title="Building a Loan Repayment Schedule", title_vi="Lập lịch trả nợ khoản vay", difficulty="medium", tags=["banking", "pmt", "amortisation"],
    sheets=[Sheet("loan", [C("principal", INT, "Amount borrowed (thousand VND)", "Số tiền vay (nghìn VND)"), C("annual_rate", NUM, "Yearly interest rate (0.12 = 12%)", "Lãi suất năm (0.12 = 12%)"), C("months", INT, "Number of instalments, always 12", "Số kỳ trả, luôn là 12")], *SET)], build=b912, rows=R12,
    cols=[C("month_no", "number", "1 to 12", "1 đến 12"), C("payment", "number", "amount paid, 0 decimals", "số tiền trả, 0 chữ số"), C("interest", "number", "interest part, 0 decimals", "phần lãi, 0 chữ số"), C("principal_paid", "number", "principal part", "phần gốc"), C("closing_balance", "number", "still owed after the payment", "dư nợ sau khi trả")],
    solution=_ok912,
    wrong={"yearly_rate": ("Uses the yearly rate every month -> the customer pays twelve times too much interest", "Dùng lãi suất năm cho từng tháng -> khách phải trả lãi gấp mười hai lần", _diff(rate="loan!$B$2")),
           "flat_interest": ("Computes interest on the original loan every month -> the borrower pays for money already returned", "Tính lãi trên số vay ban đầu mỗi tháng -> khách trả lãi cho cả phần đã trả", _diff(base="loan!$A$2")),
           "last_not_adjusted": ("Repeats the same payment in month 12 -> rounding leaves a few dong open", "Lặp lại cùng số tiền ở tháng 12 -> làm tròn để lại một khoản lẻ", {"B13": "=ROUND(-PMT(loan!$B$2/12,12,loan!$A$2),0)"})},
    reference=lambda f: pd.DataFrame(_sched(f)[0], columns=["month_no", "payment", "interest", "principal_paid", "closing_balance"]), round_inputs=lambda f: _sched(f)[1],
    order_note_en="Month 1 to 12, one row per month.", order_note_vi="Tháng 1 đến 12, mỗi tháng một dòng.", layout_en="Row 2 is month 1. The opening balance of a month is the closing balance of the month before.", layout_vi="Dòng 2 là tháng 1. Dư nợ đầu tháng là dư nợ cuối của tháng trước.",
    **ctx(SEN, "A customer asks why the first payments contain so much interest. Build the schedule and the answer becomes visible.", "Khách hỏi vì sao những kỳ đầu lại nhiều tiền lãi đến vậy. Lập lịch trả nợ là câu trả lời hiện ra ngay."),
    rules=[("Monthly rate = `annual_rate` ÷ 12. `payment` of months 1 to 11 = the constant payment given by `PMT`, 0 decimals, shown as a positive number.", "Lãi suất tháng = `annual_rate` ÷ 12. `payment` của tháng 1 đến 11 = số tiền trả đều theo `PMT`, 0 chữ số, hiển thị số dương.", "yearly_rate"),
           ("`interest` = **opening balance** of the month × monthly rate, 0 decimals. `principal_paid` = `payment` − `interest`.", "`interest` = **dư nợ đầu tháng** × lãi suất tháng, 0 chữ số. `principal_paid` = `payment` − `interest`.", "flat_interest"),
           ("In month 12 the payment = opening balance + interest, so that `closing_balance` is exactly 0.", "Ở tháng 12, số tiền trả = dư nợ đầu tháng + lãi, để `closing_balance` đúng bằng 0.", "last_not_adjusted")],
    approach_en=["`PMT(rate, 12, principal)` returns a negative number: put a minus sign in front.", "Row 2 opens with the loan amount, row 3 with `E2`.", "Rounding every month leaves a small rest: the last payment absorbs it."],
    approach_vi=["`PMT(lãi suất, 12, số vay)` trả về số âm: đặt dấu trừ phía trước.", "Dòng 2 bắt đầu bằng số tiền vay, dòng 3 bắt đầu bằng `E2`.", "Làm tròn hằng tháng để lại số lẻ: kỳ cuối sẽ gánh phần này."],
    insight_en="The customer pays 10 million extra in month 3. Which columns change, and how much interest is saved?", insight_vi="Khách trả thêm 10 triệu ở tháng 3. Cột nào thay đổi và tiết kiệm được bao nhiêu tiền lãi?", required_functions=["PMT", "ROUND"])


# ---------------------------------------------------------------- 913 provisions
RATES = [(0, "Current", 0.01), (10, "Watch", 0.05), (91, "Substandard", 0.2), (181, "Doubtful", 0.5), (361, "Loss", 1.0)]


def b913(rng, i):
    rows = []
    for k in range(9):
        b = rng.randint(20, 300) * 10
        rows.append({"loan": f"L-{k + 201}", "balance": b, "dpd": rng.choice([0, 4, 25, 75, 120, 160, 200, 400]), "collateral": rng.choice([0, 0, round(b * 0.4)])})
    rows[2]["collateral"] = round(rows[2]["balance"] * 0.6)
    if i == 0:
        for k, d in ((1, 10), (4, 91), (6, 361)):
            rows[k]["dpd"] = d
    if i == 2:
        for k in (3, 7):
            rows[k]["collateral"] = rows[k]["balance"] + 500
    return {"loans": rows, "rates": [{"min_dpd": a, "group": g, "rate": r} for a, g, r in RATES]}


def r913(f):
    d = f["loans"]
    g = [[x for x in RATES if x[0] <= v][-1] for v in d.dpd]
    e = [max(0, b - c) for b, c in Z(d.balance, d.collateral)]
    return D(("loan", d.loan), ("risk_group", [x[1] for x in g]), ("exposure", e), ("provision", [xround(a * x[2], 1) for a, x in Z(e, g)]))


X913 = rowwise(
    slug="excel-913-loan-provision", title="Loan Loss Provisions", title_vi="Trích lập dự phòng rủi ro", difficulty="medium", tags=["banking", "provision", "vlookup"],
    sheets=[Sheet("loans", [C("loan", "TEXT", "Loan", "Khoản vay"), C("balance", INT, "Outstanding (million VND)", "Dư nợ (triệu VND)"), C("dpd", INT, "Days past due", "Số ngày quá hạn"), C("collateral", INT, "Accepted value of the collateral", "Giá trị tài sản bảo đảm được chấp nhận")], "9 loans in rows 2-10", "9 khoản vay ở dòng 2-10"),
            Sheet("rates", [C("min_dpd", INT, "First day of the group", "Ngày bắt đầu của nhóm"), C("group", "TEXT", "Risk group", "Nhóm rủi ro"), C("rate", NUM, "Provision rate (simplified for this exercise)", "Tỷ lệ trích lập (đã đơn giản hóa cho bài tập)")], "5 groups in rows 2-6, ascending", "5 nhóm ở dòng 2-6, tăng dần")],
    build=b913, rows=range(2, 11), **lay("loans", "loan"),
    cols=[ref("loans", "loan", "Loan", "Khoản vay"), col("risk_group", "text", "group from `rates`", "nhóm lấy từ `rates`", "=VLOOKUP(loans!C{r},rates!$A$2:$C$6,2,TRUE)"), col("exposure", "number", "balance not covered", "phần dư nợ chưa được bảo đảm", "=MAX(0,loans!B{r}-loans!D{r})"),
          col("provision", "number", "1 decimal", "1 chữ số", "=ROUND(C{r}*VLOOKUP(loans!C{r},rates!$A$2:$C$6,3,TRUE),1)")],
    wrong={"border_day": ("Moves the border by one day -> a loan exactly on the first day stays in the better group", "Lệch biên một ngày -> khoản vay đúng ngày đầu nhóm vẫn nằm ở nhóm tốt hơn", {"B": "=VLOOKUP(MAX(0,loans!C{r}-1),rates!$A$2:$C$6,2,TRUE)", "D": "=ROUND(C{r}*VLOOKUP(MAX(0,loans!C{r}-1),rates!$A$2:$C$6,3,TRUE),1)"}),
           "ignores_collateral": ("Provides for the whole balance", "Trích lập trên toàn bộ dư nợ", {"C": "=loans!B{r}"}),
           "negative_exposure": ("Has no floor -> an over-secured loan gives a negative provision", "Không chặn dưới -> khoản vay thừa tài sản bảo đảm cho dự phòng âm", {"C": "=loans!B{r}-loans!D{r}"})},
    reference=r913, round_inputs=lambda f: [(e * [x for x in RATES if x[0] <= v][-1][2], 1) for e, v in Z(r913(f).exposure, f["loans"].dpd)], formats={"D": {"format": "number", "decimals": 1}},
    **ctx(SEN, "At the end of the quarter the bank sets money aside for loans that may not be repaid. The later the payment, the higher the rate.", "Cuối quý, ngân hàng để dành tiền cho các khoản vay có thể không thu hồi được. Trễ càng lâu, tỷ lệ trích càng cao."),
    rules=[("`risk_group` = the last row of `rates` whose `min_dpd` is **not above** `dpd`. Day 10 is already `Watch`.", "`risk_group` = dòng cuối của `rates` có `min_dpd` **không vượt quá** `dpd`. Đúng ngày 10 đã là `Watch`.", "border_day"), ("`exposure` = `balance` − `collateral`.", "`exposure` = `balance` − `collateral`.", "ignores_collateral"),
           ("`exposure` is never below **0**. `provision` = `exposure` × rate of the group, 1 decimal.", "`exposure` không bao giờ dưới **0**. `provision` = `exposure` × tỷ lệ của nhóm, 1 chữ số.", "negative_exposure")],
    approach_en=["`VLOOKUP(…, TRUE)` finds the last value that is not above yours. The table must be sorted.", "Lock the table with `$`.", "`MAX(0, …)` sets the floor."],
    approach_vi=["`VLOOKUP(…, TRUE)` tìm giá trị cuối cùng không vượt quá số của bạn. Bảng phải được sắp tăng dần.", "Khóa bảng bằng `$`.", "`MAX(0, …)` chặn dưới."],
    insight_en="Provisions reduce this year's profit. Who may be tempted to move a loan from day 91 to day 90, and how would you detect it?", insight_vi="Dự phòng làm giảm lợi nhuận năm nay. Ai có thể muốn đưa một khoản vay từ ngày 91 về ngày 90, và bạn phát hiện bằng cách nào?", required_functions=["VLOOKUP", "MAX"])


# ---------------------------------------------------------------- 914 merchant risk
def b914(rng, i):
    rows = []
    for k, n in enumerate(("Travel", "Games", "Fashion", "Grocery", "Tickets", "Phones", "Books")):
        t, v = rng.randint(2000, 9000), rng.randint(800, 6000)
        rows.append({"merchant": n, "transactions": t, "volume": v, "chargebacks": round(t * rng.choice([0.001, 0.003, 0.005])), "fraud_amount": round(v * rng.choice([0.0004, 0.0009, 0.0015]), 2)})
    rows[1]["chargebacks"], rows[1]["fraud_amount"] = round(rows[1]["transactions"] * 0.016), round(rows[1]["volume"] * 0.0005, 2)
    rows[5]["fraud_amount"], rows[5]["chargebacks"] = round(rows[5]["volume"] * 0.0045, 2), round(rows[5]["transactions"] * 0.002)
    return {"merchants": rows, "settings": [{"max_chargeback": 0.01, "max_bp": 20}]}


def r914(f):
    d, s = f["merchants"], f["settings"].iloc[0]
    c, b = [xround(a / t, 4) for a, t in Z(d.chargebacks, d.transactions)], [xround(a / v * 10000, 1) for a, v in Z(d.fraud_amount, d.volume)]
    return D(("merchant", d.merchant), ("chargeback_rate", c), ("fraud_bp", b), ("status", ["Alert" if x > s.max_chargeback or y > s.max_bp else "OK" for x, y in Z(c, b)]))


X914 = rowwise(
    slug="excel-914-merchant-risk", title="Merchant Risk: Chargebacks and Basis Points", title_vi="Rủi ro điểm bán: chargeback và basis point", difficulty="easy", tags=["payments", "chargeback", "basis-point"],
    sheets=[Sheet("merchants", [C("merchant", "TEXT", "Merchant group", "Nhóm điểm bán"), C("transactions", INT, "Number of payments", "Số giao dịch"), C("volume", INT, "Payment value (million VND)", "Giá trị giao dịch (triệu VND)"), C("chargebacks", INT, "Payments disputed by the customer", "Số giao dịch khách khiếu nại đòi tiền"), C("fraud_amount", "NUMERIC(10,2)", "Confirmed fraud (million VND)", "Gian lận đã xác nhận (triệu VND)")], "7 groups in rows 2-8", "7 nhóm ở dòng 2-8"),
            Sheet("settings", [C("max_chargeback", NUM, "Highest chargeback rate (0.01 = 1%)", "Tỷ lệ chargeback tối đa (0.01 = 1%)"), C("max_bp", INT, "Highest fraud rate in basis points", "Tỷ lệ gian lận tối đa theo basis point")], *SET)],
    build=b914, rows=range(2, 9), **lay("merchants", "merchant"),
    cols=[ref("merchants", "merchant", "Merchant group", "Nhóm điểm bán"), col("chargeback_rate", "number", "chargebacks ÷ payments, 4 decimals", "chargeback ÷ số giao dịch, 4 chữ số", "=ROUND(merchants!D{r}/merchants!B{r},4)"), col("fraud_bp", "number", "basis points, 1 decimal", "basis point, 1 chữ số", "=ROUND(merchants!E{r}/merchants!C{r}*10000,1)"),
          col("status", "text", "Alert or OK", "Alert hoặc OK", '=IF(OR(B{r}>settings!$A$2,C{r}>settings!$B$2),"Alert","OK")')],
    wrong={"count_over_value": ("Divides a number of disputes by an amount of money", "Chia số vụ khiếu nại cho một số tiền", {"B": "=ROUND(merchants!D{r}/merchants!C{r},4)"}),
           "percent_not_bp": ("Multiplies by 100 -> that is a percentage; 1% is 100 basis points", "Nhân với 100 -> đó là phần trăm; 1% bằng 100 basis point", {"C": "=ROUND(merchants!E{r}/merchants!C{r}*100,1)"}),
           "both_needed": ("Uses AND -> a merchant must break both limits before anyone looks", "Dùng AND -> phải vi phạm cả hai giới hạn mới có người xem", {"D": '=IF(AND(B{r}>settings!$A$2,C{r}>settings!$B$2),"Alert","OK")'})},
    reference=r914, round_inputs=lambda f: [(a / t, 4) for a, t in Z(f["merchants"].chargebacks, f["merchants"].transactions)] + [(a / v * 10000, 1) for a, v in Z(f["merchants"].fraud_amount, f["merchants"].volume)], formats={"B": PCT, "C": {"format": "number", "decimals": 1}},
    **ctx(SEN, "Card networks fine a bank when one of its merchants has too many disputes. Two indicators are checked every month.", "Tổ chức thẻ phạt ngân hàng khi điểm bán có quá nhiều khiếu nại. Mỗi tháng có hai chỉ số được kiểm tra."),
    rules=[("`chargeback_rate` = `chargebacks` ÷ number of `transactions`, 4 decimals.", "`chargeback_rate` = `chargebacks` ÷ số `transactions`, 4 chữ số.", "count_over_value"), ("`fraud_bp` = `fraud_amount` ÷ `volume` in **basis points** (1 bp = 0.01%), 1 decimal.", "`fraud_bp` = `fraud_amount` ÷ `volume` tính bằng **basis point** (1 bp = 0,01%), 1 chữ số.", "percent_not_bp"),
           ("`status` = `Alert` when **at least one** indicator is above its limit, else `OK`.", "`status` = `Alert` khi **ít nhất một** chỉ số vượt giới hạn, ngược lại `OK`.", "both_needed")],
    approach_en=["Count over count, money over money.", "0.0025 = 0.25% = 25 bp."], approach_vi=["Số lượng chia số lượng, tiền chia tiền.", "0.0025 = 0,25% = 25 bp."],
    insight_en="Chargebacks arrive up to three months after the payment. Is this month's rate final?", insight_vi="Chargeback có thể đến sau giao dịch tới ba tháng. Tỷ lệ của tháng này đã là số cuối cùng chưa?", required_functions=["ROUND", "OR"])


# ---------------------------------------------------------------- 915 pricing and affordability
def b915(rng, i):
    rows = []
    for k, n in enumerate(("An", "Binh", "Chi", "Dung", "Giang", "Hoa", "Khanh", "Lan")):
        inc = rng.randint(12, 60)
        rows.append({"customer": n, "income": inc, "existing_debt": round(inc * rng.choice([0, 0.1, 0.15]), 1), "new_payment": round(inc * rng.choice([0.12, 0.2, 0.24]), 1), "pd": rng.choice([0.01, 0.02, 0.04]), "lgd": rng.choice([0.3, 0.45, 0.6])})
    rows[2].update(existing_debt=round(rows[2]["income"] * 0.3, 1), new_payment=round(rows[2]["income"] * 0.25, 1), pd=0.01)
    rows[5].update(existing_debt=0, new_payment=round(rows[5]["income"] * 0.15, 1), pd=0.15, lgd=0.6)
    return {"applicants": rows, "settings": [{"cost_of_funds": 0.052, "operating_cost": 0.02, "profit_margin": 0.015, "max_dti": 0.4, "rate_cap": 0.16}]}


def r915(f):
    d, s = f["applicants"], f["settings"].iloc[0]
    m = [xround(s.cost_of_funds + s.operating_cost + s.profit_margin + p * g, 4) for p, g in Z(d.pd, d.lgd)]
    t = [xround((e + n) / i, 4) for e, n, i in Z(d.existing_debt, d.new_payment, d.income)]
    return D(("customer", d.customer), ("minimum_rate", m), ("dti", t), ("decision", ["Decline" if b > s.max_dti or a > s.rate_cap else "Offer" for a, b in Z(m, t)]))


X915 = rowwise(
    slug="excel-915-risk-based-pricing", title="Risk-Based Pricing and Affordability", title_vi="Định giá theo rủi ro và khả năng trả nợ", difficulty="medium", tags=["lending", "pricing", "dti"],
    sheets=[Sheet("applicants", [C("customer", "TEXT", "Customer (invented)", "Khách hàng (hư cấu)"), C("income", INT, "Monthly income (million VND)", "Thu nhập tháng (triệu VND)"), C("existing_debt", "NUMERIC(8,2)", "Monthly payments on other loans", "Tiền trả hằng tháng cho các khoản vay khác"), C("new_payment", "NUMERIC(8,2)", "Monthly payment of the new loan", "Tiền trả hằng tháng của khoản vay mới"), C("pd", NUM, "Probability of default in one year", "Xác suất vỡ nợ trong một năm"), C("lgd", NUM, "Share lost at default", "Tỷ lệ mất khi vỡ nợ")], "8 customers in rows 2-9", "8 khách ở dòng 2-9"),
            Sheet("settings", [C("cost_of_funds", NUM, "Interest paid on deposits", "Lãi trả cho tiền gửi"), C("operating_cost", NUM, "Cost of service", "Chi phí vận hành"), C("profit_margin", NUM, "Target margin", "Biên lợi nhuận mục tiêu"), C("max_dti", NUM, "Highest debt-to-income ratio", "Tỷ lệ nợ trên thu nhập tối đa"), C("rate_cap", NUM, "Highest rate the bank accepts to offer", "Lãi suất cao nhất ngân hàng chấp nhận chào")], *SET)],
    build=b915, rows=range(2, 10), **lay("applicants", "customer"),
    cols=[ref("applicants", "customer", "Customer", "Khách hàng"), col("minimum_rate", "number", "yearly rate, 4 decimals", "lãi suất năm, 4 chữ số", "=ROUND(SUM(settings!$A$2:$C$2)+applicants!E{r}*applicants!F{r},4)"), col("dti", "number", "debt-to-income ratio, 4 decimals", "tỷ lệ nợ trên thu nhập, 4 chữ số", "=ROUND((applicants!C{r}+applicants!D{r})/applicants!B{r},4)"),
          col("decision", "text", "Offer or Decline", "Offer hoặc Decline", '=IF(OR(C{r}>settings!$D$2,B{r}>settings!$E$2),"Decline","Offer")')],
    wrong={"full_pd": ("Adds the whole PD -> a default does not lose 100% of the loan", "Cộng nguyên PD -> vỡ nợ không làm mất 100% khoản vay", {"B": "=ROUND(SUM(settings!$A$2:$C$2)+applicants!E{r},4)"}),
           "new_loan_only": ("Forgets the loans the customer already repays", "Quên các khoản vay khách đang trả", {"C": "=ROUND(applicants!D{r}/applicants!B{r},4)"}),
           "ignores_cap": ("Checks the income only -> offers a rate above the limit", "Chỉ kiểm tra thu nhập -> chào mức lãi suất vượt trần", {"D": '=IF(C{r}>settings!$D$2,"Decline","Offer")'})},
    reference=r915, round_inputs=lambda f: [((e + n) / i, 4) for e, n, i in Z(f["applicants"].existing_debt, f["applicants"].new_payment, f["applicants"].income)], formats={"B": PCT, "C": PCT},
    **ctx(SEN, "One rate for everybody means that good customers pay for bad ones. The bank prices each loan by its risk, then checks that the customer can afford it.", "Một mức lãi suất cho tất cả nghĩa là khách tốt trả thay khách xấu. Ngân hàng định giá từng khoản vay theo rủi ro, rồi kiểm tra khách có trả nổi không."),
    rules=[("`minimum_rate` = cost of funds + operating cost + margin + expected loss (`pd` × `lgd`), 4 decimals.", "`minimum_rate` = chi phí vốn + chi phí vận hành + biên lợi nhuận + expected loss (`pd` × `lgd`), 4 chữ số.", "full_pd"), ("`dti` = **all** monthly debt payments, existing and new, ÷ `income`, 4 decimals.", "`dti` = **mọi** khoản trả nợ hằng tháng, cũ và mới, ÷ `income`, 4 chữ số.", "new_loan_only"),
           ("`decision` = `Decline` when `dti` is above `max_dti` **or** `minimum_rate` is above `rate_cap`, else `Offer`.", "`decision` = `Decline` khi `dti` vượt `max_dti` **hoặc** `minimum_rate` vượt `rate_cap`, ngược lại `Offer`.", "ignores_cap")],
    approach_en=["The first three settings sit side by side: `SUM(settings!$A$2:$C$2)`.", "Combine two reasons to refuse with `OR`."], approach_vi=["Ba thiết lập đầu nằm cạnh nhau: `SUM(settings!$A$2:$C$2)`.", "Gộp hai lý do từ chối bằng `OR`."],
    insight_en="A higher rate raises the monthly payment, which raises the DTI and the risk. Where does this circle end?", insight_vi="Lãi suất cao hơn làm tăng tiền trả hằng tháng, kéo theo DTI và rủi ro. Vòng lặp này dừng ở đâu?", required_functions=["ROUND", "OR"])


# ---------------------------------------------------------------- 916 perfect order
STEPS = ["on_time", "complete", "undamaged", "correct_invoice"]


def b916(rng, i):
    rows = []
    for n in ("Ha Noi", "Hai Phong", "Da Nang", "Hue", "Can Tho", "Ho Chi Minh"):
        o = rng.randint(500, 3000)
        r = rng.sample([0.86, 0.9, 0.93, 0.95, 0.97, 0.985], 4)
        rows.append({"hub": n, "orders": o, **{s: round(o * x) for s, x in zip(STEPS, r, strict=True)}})
    return {"hubs": rows}


def _pr(f):
    d = f["hubs"]
    return [math.prod(getattr(x, s) / x.orders for s in STEPS) for x in d.itertuples()]


def r916(f):
    d, p = f["hubs"], [xround(x, 4) for x in _pr(f)]
    return D(("hub", d.hub), ("perfect_rate", p), ("perfect_orders", [xround(a * b, 0) for a, b in Z(d.orders, p)]), ("weakest_step", [min(STEPS, key=lambda s, x=x: getattr(x, s)) for x in d.itertuples()]))


X916 = rowwise(
    slug="excel-916-perfect-order", title="The Perfect Order Rate", title_vi="Tỷ lệ đơn hàng hoàn hảo", difficulty="medium", tags=["logistics", "perfect-order", "index-match"],
    sheets=[Sheet("hubs", [C("hub", "TEXT", "Hub", "Hub"), C("orders", INT, "Orders", "Số đơn"), C("on_time", INT, "Orders on time", "Đơn đúng hẹn"), C("complete", INT, "Orders with nothing missing", "Đơn đủ hàng"), C("undamaged", INT, "Orders without damage", "Đơn không hư hỏng"), C("correct_invoice", INT, "Orders with a correct invoice", "Đơn đúng hóa đơn")], "6 hubs in rows 2-7", "6 hub ở dòng 2-7")],
    build=b916, rows=range(2, 8), **lay("hubs", "hub"),
    cols=[ref("hubs", "hub", "Hub", "Hub"), col("perfect_rate", "number", "4 decimals", "4 chữ số", "=ROUND(hubs!C{r}/hubs!B{r}*hubs!D{r}/hubs!B{r}*hubs!E{r}/hubs!B{r}*hubs!F{r}/hubs!B{r},4)"), col("perfect_orders", "number", "estimated orders, 0 decimals", "số đơn ước tính, 0 chữ số", "=ROUND(hubs!B{r}*B{r},0)"),
          col("weakest_step", "text", "column name of the weakest step", "tên cột của khâu yếu nhất", "=INDEX(hubs!$C$1:$F$1,MATCH(MIN(hubs!C{r}:F{r}),hubs!C{r}:F{r},0))")],
    wrong={"average_rate": ("Averages the four rates -> four steps at 95% look like 95%, but only 81% of the orders are perfect", "Lấy trung bình bốn tỷ lệ -> bốn khâu 95% trông như 95%, nhưng chỉ 81% đơn là hoàn hảo", {"B": "=ROUND(AVERAGE(hubs!C{r}:F{r})/hubs!B{r},4)"}),
           "smallest_count": ("Takes the smallest step as the number of perfect orders -> the other steps fail on other orders", "Lấy khâu nhỏ nhất làm số đơn hoàn hảo -> các khâu khác còn lỗi ở những đơn khác", {"C": "=MIN(hubs!C{r}:F{r})"}),
           "strongest_step": ("Finds the best step instead of the weakest", "Tìm khâu tốt nhất thay vì yếu nhất", {"D": "=INDEX(hubs!$C$1:$F$1,MATCH(MAX(hubs!C{r}:F{r}),hubs!C{r}:F{r},0))"})},
    reference=r916, round_inputs=lambda f: [(x, 4) for x in _pr(f)] + [(a * xround(b, 4), 0) for a, b in Z(f["hubs"].orders, _pr(f))], formats={"B": PCT},
    **ctx(VELA, "Each department reports about 95% and is proud of it. The customer needs all four steps to succeed on the same order.", "Mỗi bộ phận báo cáo khoảng 95% và rất tự hào. Còn khách cần cả bốn khâu cùng thành công trên một đơn."),
    rules=[("`perfect_rate` = **product** of the four step rates (step ÷ `orders`), 4 decimals. This supposes that failures are independent.", "`perfect_rate` = **tích** của bốn tỷ lệ (từng khâu ÷ `orders`), 4 chữ số. Cách này giả định các lỗi độc lập với nhau.", "average_rate"), ("`perfect_orders` = `orders` × `perfect_rate`, 0 decimals.", "`perfect_orders` = `orders` × `perfect_rate`, 0 chữ số.", "smallest_count"),
           ("`weakest_step` = header of the step with the **lowest** value, for example `on_time`.", "`weakest_step` = tên cột của khâu có giá trị **thấp nhất**, ví dụ `on_time`.", "strongest_step")],
    approach_en=["Multiply the four ratios.", "`MATCH(MIN(…), …, 0)` gives the position, `INDEX` on row 1 gives the name."], approach_vi=["Nhân bốn tỷ số với nhau.", "`MATCH(MIN(…), …, 0)` cho vị trí, `INDEX` trên dòng 1 cho tên."],
    insight_en="With order-level data you could count perfect orders exactly. Would the result be higher or lower than this estimate?", insight_vi="Nếu có dữ liệu từng đơn, bạn đếm được chính xác đơn hoàn hảo. Kết quả sẽ cao hay thấp hơn ước tính này?", required_functions=["INDEX", "MATCH"])


# ---------------------------------------------------------------- 917 EOQ
def b917(rng, i):
    rows = []
    for k in range(7):
        rows.append({"sku": f"SKU-{k + 1:02d}", "annual_demand": rng.randint(8, 90) * 100, "order_cost": rng.randint(20, 90) * 10, "unit_cost": rng.randint(20, 180), "carton": rng.choice([12, 24, 40, 50])})
    return {"items": rows, "settings": [{"holding_rate": 0.2}]}


def _eoq(f):
    d, h = f["items"], f["settings"].holding_rate[0]
    e = [math.sqrt(2 * a * s / (h * c)) for a, s, c in Z(d.annual_demand, d.order_cost, d.unit_cost)]
    q = [math.ceil(xround(xround(x, 1) / k, 9)) * k for x, k in Z(e, d.carton)]
    return e, q, [a / x * s + x / 2 * h * c for a, s, c, x in Z(d.annual_demand, d.order_cost, d.unit_cost, q)]


def r917(f):
    e, q, c = _eoq(f)
    return D(("sku", f["items"].sku), ("eoq", [xround(x, 1) for x in e]), ("order_quantity", q), ("annual_cost", [xround(x, 0) for x in c]))


X917 = rowwise(
    slug="excel-917-economic-order-quantity", title="How Much to Order: EOQ", title_vi="Đặt bao nhiêu là vừa: EOQ", difficulty="medium", tags=["supply-chain", "eoq", "sqrt"],
    sheets=[Sheet("items", [C("sku", "TEXT", "Product", "Sản phẩm"), C("annual_demand", INT, "Units per year", "Nhu cầu mỗi năm"), C("order_cost", INT, "Cost of placing one order (thousand VND)", "Chi phí mỗi lần đặt hàng (nghìn VND)"), C("unit_cost", INT, "Cost of one unit (thousand VND)", "Giá vốn một đơn vị (nghìn VND)"), C("carton", INT, "Units per carton; only full cartons are sold", "Số đơn vị mỗi thùng; chỉ bán nguyên thùng")], "7 products in rows 2-8", "7 sản phẩm ở dòng 2-8"), Sheet("settings", [C("holding_rate", NUM, "Yearly holding cost, share of the unit cost (0.2 = 20%)", "Chi phí lưu kho mỗi năm, tính trên giá vốn (0.2 = 20%)")], *SET)],
    build=b917, rows=range(2, 9), **lay("items", "sku"),
    cols=[ref("items", "sku", "Product", "Sản phẩm"), col("eoq", "number", "economic order quantity, 1 decimal", "lượng đặt hàng kinh tế, 1 chữ số", "=ROUND(SQRT(2*items!B{r}*items!C{r}/(settings!$A$2*items!D{r})),1)"), col("order_quantity", "number", "full cartons, in units", "nguyên thùng, tính theo đơn vị", "=ROUNDUP(B{r}/items!E{r},0)*items!E{r}"),
          col("annual_cost", "number", "ordering + holding cost, 0 decimals", "chi phí đặt hàng + lưu kho, 0 chữ số", "=ROUND(items!B{r}/C{r}*items!C{r}+C{r}/2*settings!$A$2*items!D{r},0)")],
    wrong={"rate_only": ("Uses 0.2 as the holding cost of a unit -> an expensive product costs more to keep than a cheap one", "Dùng 0.2 làm chi phí lưu một đơn vị -> sản phẩm đắt phải tốn nhiều chi phí lưu hơn sản phẩm rẻ", {"B": "=ROUND(SQRT(2*items!B{r}*items!C{r}/settings!$A$2),1)"}),
           "half_cartons": ("Orders the exact EOQ -> the supplier does not open cartons", "Đặt đúng số EOQ -> nhà cung cấp không bán lẻ thùng", {"C": "=ROUND(B{r},0)"}),
           "full_stock": ("Holds the whole order all year -> stock falls from Q to 0, so the average is Q ÷ 2", "Tính lưu trọn lô cả năm -> tồn giảm từ Q về 0 nên trung bình chỉ là Q ÷ 2", {"D": "=ROUND(items!B{r}/C{r}*items!C{r}+C{r}*settings!$A$2*items!D{r},0)"})},
    reference=r917, round_inputs=lambda f: [(x, 1) for x in _eoq(f)[0]] + [(x, 0) for x in _eoq(f)[2]],
    **ctx(VELA, "Small orders cost a lot in deliveries, large orders cost a lot in storage. The economic order quantity sits where both costs are balanced.", "Đặt ít thì tốn phí giao nhận, đặt nhiều thì tốn phí lưu kho. Lượng đặt hàng kinh tế nằm ở điểm hai chi phí cân bằng."),
    rules=[("`eoq` = √(2 × `annual_demand` × `order_cost` ÷ (`holding_rate` × `unit_cost`)), 1 decimal.", "`eoq` = √(2 × `annual_demand` × `order_cost` ÷ (`holding_rate` × `unit_cost`)), 1 chữ số.", "rate_only"), ("`order_quantity` = `eoq` rounded **up** to full cartons.", "`order_quantity` = `eoq` làm tròn **lên** thành nguyên thùng.", "half_cartons"),
           ("`annual_cost` = orders per year × `order_cost` + **half** of `order_quantity` × `holding_rate` × `unit_cost`, 0 decimals.", "`annual_cost` = số lần đặt mỗi năm × `order_cost` + **một nửa** `order_quantity` × `holding_rate` × `unit_cost`, 0 chữ số.", "full_stock")],
    approach_en=["Holding cost of one unit for a year = rate × unit cost.", "Cartons: `ROUNDUP(eoq/carton,0)*carton`.", "Orders per year = demand ÷ order quantity (it does not have to be whole)."],
    approach_vi=["Chi phí lưu một đơn vị trong một năm = tỷ lệ × giá vốn.", "Thùng: `ROUNDUP(eoq/carton,0)*carton`.", "Số lần đặt mỗi năm = nhu cầu ÷ lượng đặt (không cần là số nguyên)."],
    insight_en="The supplier gives a 3% discount above 1,000 units. How would you decide?", insight_vi="Nhà cung cấp giảm 3% khi đặt trên 1.000 đơn vị. Bạn sẽ quyết định thế nào?", required_functions=["SQRT", "ROUNDUP"])


# ---------------------------------------------------------------- 918 exponential smoothing
def b918(rng, i):
    b = rng.randint(200, 500)
    return {"demand": [{"month": dt.date(2026, m, 1), "units": int(b * (1 + 0.03 * m) * rng.uniform(0.8, 1.25))} for m in range(1, 13)], "settings": [{"alpha": [0.3, 0.2, 0.4][i]}]}


def _es(f):
    u, a = list(f["demand"].units), f["settings"].alpha[0]
    out, raw = [float(u[0])], []
    for k in range(1, 11):
        raw.append(a * u[k] + (1 - a) * out[-1])
        out.append(xround(raw[-1], 1))
    return out, raw


def r918(f):
    e, u = _es(f)[0], list(f["demand"].units)[1:]
    return D(("month", [serial(d) for d in f["demand"].month][1:]), ("forecast", e), ("error", [xround(a - b, 1) for a, b in Z(e, u)]))


R11 = range(2, 13)
X918 = table(
    slug="excel-918-exponential-smoothing", title="Exponential Smoothing", title_vi="San bằng hàm mũ (exponential smoothing)", difficulty="medium", tags=["forecast", "smoothing"],
    sheets=[Sheet("demand", [C("month", "DATE", "First day of the month", "Ngày đầu tháng"), C("units", INT, "Parcels shipped", "Số kiện đã gửi")], "12 months in rows 2-13", "12 tháng ở dòng 2-13"), Sheet("settings", [C("alpha", NUM, "Weight of the newest month (0.3 = 30%)", "Trọng số của tháng mới nhất (0.3 = 30%)")], *SET)], build=b918, rows=R11,
    cols=[C("month", "date", "February to December", "Tháng 2 đến tháng 12"), C("forecast", "number", "1 decimal", "1 chữ số"), C("error", "number", "forecast − actual, 1 decimal", "dự báo − thực tế, 1 chữ số")],
    solution={k: v for r in R11 for k, v in ((f"A{r}", f"=demand!A{r + 1}"), (f"B{r}", "=demand!B2" if r == 2 else f"=ROUND(settings!$A$2*demand!B{r}+(1-settings!$A$2)*B{r - 1},1)"), (f"C{r}", f"=ROUND(B{r}-demand!B{r + 1},1)"))},
    wrong={"weights_swapped": ("Gives alpha to the old forecast -> the forecast reacts in the opposite way", "Gán alpha cho dự báo cũ -> dự báo phản ứng ngược", {f"B{r}": f"=ROUND((1-settings!$A$2)*demand!B{r}+settings!$A$2*B{r - 1},1)" for r in R11 if r > 2}),
           "sees_the_future": ("Uses the month being forecast -> that number is not known yet", "Dùng chính tháng đang dự báo -> con số đó chưa biết", {f"B{r}": f"=ROUND(settings!$A$2*demand!B{r + 1}+(1-settings!$A$2)*B{r - 1},1)" for r in R11 if r > 2}),
           "relative_alpha": ("Forgets the $ signs -> alpha becomes 0 and the forecast never moves", "Quên dấu $ -> alpha thành 0 và dự báo không bao giờ thay đổi", {f"B{r}": f"=ROUND(settings!A{r}*demand!B{r}+(1-settings!A{r})*B{r - 1},1)" for r in R11 if r > 2})},
    reference=r918, round_inputs=lambda f: [(x, 1) for x in _es(f)[1]], formats={"A": {"format": "date"}, "B": {"format": "number", "decimals": 1}, "C": {"format": "number", "decimals": 1}},
    order_note_en="February to December, one row per month.", order_note_vi="Tháng 2 đến tháng 12, mỗi tháng một dòng.", layout_en="Row 2 is February (`demand!A3`). Its forecast is simply the actual of January.", layout_vi="Dòng 2 là tháng 2 (`demand!A3`). Dự báo của tháng này chính là số thực tế của tháng 1.",
    **ctx(VELA, "A moving average forgets old months suddenly. Exponential smoothing forgets them slowly, with one parameter: alpha.", "Trung bình trượt quên tháng cũ một cách đột ngột. Exponential smoothing quên dần dần, chỉ với một tham số: alpha."),
    rules=[("From March: `forecast` = `alpha` × **actual of the month before** + (1 − `alpha`) × **forecast of the month before**, 1 decimal.", "Từ tháng 3: `forecast` = `alpha` × **thực tế tháng trước** + (1 − `alpha`) × **dự báo tháng trước**, 1 chữ số.", "weights_swapped"), ("Never use the actual of the month you are forecasting.", "Không bao giờ dùng số thực tế của chính tháng đang dự báo.", "sees_the_future"),
           ("`alpha` is one setting for all months. `error` = `forecast` − actual, 1 decimal.", "`alpha` là một thiết lập chung cho mọi tháng. `error` = `forecast` − thực tế, 1 chữ số.", "relative_alpha")],
    approach_en=["B2 is special: `=demand!B2`.", "B3 uses `demand!B3` (February actual) and `B2` (February forecast).", "Lock `settings!$A$2`, then fill down."], approach_vi=["B2 là trường hợp riêng: `=demand!B2`.", "B3 dùng `demand!B3` (thực tế tháng 2) và `B2` (dự báo tháng 2).", "Khóa `settings!$A$2` rồi kéo xuống."],
    insight_en="Try alpha 0.1 and 0.9. Which one follows a promotion too eagerly?", insight_vi="Thử alpha 0.1 và 0.9. Giá trị nào chạy theo đợt khuyến mãi quá vội?", required_functions=["ROUND"])


# ---------------------------------------------------------------- 919 shipping price
def b919(rng, i):
    rows = []
    for k in range(9):
        rows.append({"parcel": f"P-{k + 1:02d}", "weight_kg": round(rng.uniform(0.3, 9), 1) + 0.03, "length_cm": rng.randint(15, 60), "width_cm": rng.randint(10, 45), "height_cm": rng.randint(5, 40)})
    rows[1].update(weight_kg=1.23, length_cm=60, width_cm=45, height_cm=40)  # light but bulky
    rows[4].update(weight_kg=4.23, length_cm=20, width_cm=15, height_cm=10)  # ROUND would go down
    rows[6].update(weight_kg=0.73, length_cm=20, width_cm=15, height_cm=8)  # below the first kilos
    for r in rows:
        r["weight_kg"] = round(r["weight_kg"], 2)
    return {"parcels": rows, "settings": [{"divisor": 6000, "base_kg": 2, "base_price": 22000, "extra_per_kg": 4500}]}


def r919(f):
    d, s = f["parcels"], f["settings"].iloc[0]
    v = [xround(a * b * c / s.divisor, 2) for a, b, c in Z(d.length_cm, d.width_cm, d.height_cm)]
    k = [math.ceil(max(a, b)) for a, b in Z(d.weight_kg, v)]
    return D(("parcel", d.parcel), ("volumetric_kg", v), ("chargeable_kg", k), ("price", [s.base_price + max(0, x - s.base_kg) * s.extra_per_kg for x in k]))


X919 = rowwise(
    slug="excel-919-shipping-price", title="Volumetric Weight and Shipping Price", title_vi="Khối lượng quy đổi và giá cước", difficulty="easy", tags=["logistics", "pricing", "roundup"],
    sheets=[Sheet("parcels", [C("parcel", "TEXT", "Parcel", "Kiện hàng"), C("weight_kg", "NUMERIC(8,2)", "Weight on the scale (kg)", "Khối lượng cân được (kg)"), C("length_cm", INT, "Length (cm)", "Dài (cm)"), C("width_cm", INT, "Width (cm)", "Rộng (cm)"), C("height_cm", INT, "Height (cm)", "Cao (cm)")], "9 parcels in rows 2-10", "9 kiện ở dòng 2-10"),
            Sheet("settings", [C("divisor", INT, "Volumetric divisor (cm³ per kg)", "Hệ số quy đổi (cm³ mỗi kg)"), C("base_kg", INT, "Kilos included in the base price", "Số kg gồm trong giá cơ bản"), C("base_price", INT, "Base price (VND)", "Giá cơ bản (VND)"), C("extra_per_kg", INT, "Price of each further kilo (VND)", "Giá mỗi kg tiếp theo (VND)")], *SET)],
    build=b919, rows=range(2, 11), **lay("parcels", "parcel"),
    cols=[ref("parcels", "parcel", "Parcel", "Kiện hàng"), col("volumetric_kg", "number", "2 decimals", "2 chữ số", "=ROUND(parcels!C{r}*parcels!D{r}*parcels!E{r}/settings!$A$2,2)"), col("chargeable_kg", "number", "whole kilos", "số kg nguyên", "=ROUNDUP(MAX(parcels!B{r},B{r}),0)"),
          col("price", "number", "VND", "VND", "=settings!$C$2+MAX(0,C{r}-settings!$B$2)*settings!$D$2")],
    wrong={"scale_only": ("Charges the weight on the scale -> a big box of pillows fills the van for the price of a letter", "Chỉ tính khối lượng cân -> thùng gối to chiếm cả xe mà trả giá như một lá thư", {"C": "=ROUNDUP(parcels!B{r},0)"}),
           "rounds_nearest": ("ROUND turns 4.23 kg into 4 -> each started kilo is charged", "ROUND biến 4,23 kg thành 4 -> mỗi kg lẻ đều phải tính tiền", {"C": "=ROUND(MAX(parcels!B{r},B{r}),0)"}),
           "extra_from_zero": ("Charges the extra price on every kilo, even the ones included", "Tính giá thêm cho mọi kg, kể cả phần đã gồm trong giá cơ bản", {"D": "=settings!$C$2+C{r}*settings!$D$2"})},
    reference=r919, round_inputs=lambda f: [(a * b * c / 6000, 2) for a, b, c in Z(f["parcels"].length_cm, f["parcels"].width_cm, f["parcels"].height_cm)], formats={"B": MONEY},
    **ctx(VELA, "A van is full long before it is heavy. That is why carriers charge for space as well as for weight.", "Xe thường đầy chỗ trước khi đủ nặng. Vì vậy đơn vị vận chuyển tính tiền cả thể tích lẫn khối lượng."),
    rules=[("`volumetric_kg` = length × width × height ÷ `divisor`, 2 decimals. The chargeable weight is the **larger** of the scale weight and the volumetric weight.", "`volumetric_kg` = dài × rộng × cao ÷ `divisor`, 2 chữ số. Khối lượng tính cước là số **lớn hơn** giữa cân nặng thật và khối lượng quy đổi.", "scale_only"), ("`chargeable_kg` is rounded **up** to a whole kilo.", "`chargeable_kg` làm tròn **lên** thành kg nguyên.", "rounds_nearest"),
           ("`price` = `base_price` + `extra_per_kg` for each kilo **above** `base_kg`.", "`price` = `base_price` + `extra_per_kg` cho mỗi kg **vượt quá** `base_kg`.", "extra_from_zero")],
    approach_en=["`MAX` picks the weight, `ROUNDUP(…,0)` the whole kilos.", "`MAX(0, kg − base)` avoids a discount for small parcels."], approach_vi=["`MAX` chọn khối lượng, `ROUNDUP(…,0)` cho số kg nguyên.", "`MAX(0, kg − mức cơ bản)` tránh giảm giá nhầm cho kiện nhỏ."],
    insight_en="A seller uses boxes twice too large. How much could a better box save on 1,000 parcels?", insight_vi="Một seller dùng thùng to gấp đôi mức cần. Đổi thùng phù hợp sẽ tiết kiệm bao nhiêu cho 1.000 kiện?", required_functions=["MAX", "ROUNDUP"])

XL_PROBLEMS_2 = {
    "ecm-business-model": [X908], "ecm-promotion-basket": [X909], "ecm-assortment-inventory": [X910], "ecm-returns-sellers": [X911],
    "bnk-business-model": [X912], "bnk-credit-risk": [X913], "bnk-payments-fraud": [X914], "bnk-lending-scorecard": [X915],
    "scm-order-to-delivery": [X916], "scm-inventory-planning": [X917], "scm-demand-forecast": [X918], "scm-transport-cod": [X919],
}
