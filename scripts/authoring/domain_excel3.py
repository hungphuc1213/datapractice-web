# scripts/authoring/domain_excel3.py
"""Marketing (mkt), HR (hrm) and Manufacturing (mfg) courses: Excel problems excel-920 … excel-931. Companies and data are invented."""

from __future__ import annotations

import datetime as dt
import math

from domain_excel import MONEY, PCT, SET, C, ctx, lay, ref
from domain_excel2 import D, INT, NUM, Z, col
from domain_sql3 import KOVA, MIRA, ORION
from excel_authoring import Sheet, rowwise, xround

TXT = "TEXT"


def note(n, en, vi):
    return f"{n} {en} in rows 2-{n + 1}", f"{n} {vi} ở dòng 2-{n + 1}"


# ---------------------------------------------------------------- 920 campaign break-even
def b920(rng, i):
    rows = []
    for k, n in enumerate(("Video", "Search", "Influencer", "Outlet ads", "Banner", "Newsletter")):
        s = rng.randint(10, 60) * 1000
        o = 0 if n == "Banner" else rng.randint(60, 600)
        mg = [0.3, 0.3, 0.45, 0.12, 0.3, 0.4][k]
        r = 0 if not o else round(s / mg * rng.choice([rng.uniform(0.5, 0.9), rng.uniform(1.15, 1.8)]))
        rows.append({"campaign": n, "spend": s, "orders": o, "revenue": r, "margin": mg})
    if i == 2:
        rows[3].update(revenue=round(rows[3]["spend"] * 5.5))
        rows[2].update(revenue=round(rows[2]["spend"] * 2.6))
    return {"campaigns": rows}


def r920(f):
    d = f["campaigns"]
    p = [xround(r * m - s, 0) for r, m, s in Z(d.revenue, d.margin, d.spend)]
    return D(("campaign", d.campaign), ("cpa", ["no orders" if not o else xround(s / o, 1) for s, o in Z(d.spend, d.orders)]), ("roas", [xround(r / s, 2) for r, s in Z(d.revenue, d.spend)]),
             ("profit", p), ("decision", ["Scale" if x > 0 else "Fix or stop" for x in p]))


X920 = rowwise(
    slug="excel-920-campaign-break-even", title="Which Campaigns Earn Money?", title_vi="Chiến dịch nào có lãi?", difficulty="easy", tags=["marketing", "roas", "cpa"],
    sheets=[Sheet("campaigns", [C("campaign", TXT, "Campaign", "Chiến dịch"), C("spend", INT, "Advertising cost (thousand VND)", "Chi phí quảng cáo (nghìn VND)"), C("orders", INT, "Orders", "Số đơn"), C("revenue", INT, "Revenue (thousand VND)", "Doanh thu (nghìn VND)"), C("margin", "NUMERIC(5,3)", "Margin before advertising (0.3 = 30%)", "Biên lãi trước quảng cáo (0.3 = 30%)")], *note(6, "campaigns", "chiến dịch"))],
    build=b920, rows=range(2, 8), **lay("campaigns", "campaign"),
    cols=[ref("campaigns", "campaign", "Campaign", "Chiến dịch"), col("cpa", "text", "spend ÷ orders, 1 decimal, or `no orders`", "chi phí ÷ số đơn, 1 chữ số, hoặc `no orders`", '=IF(campaigns!C{r}=0,"no orders",ROUND(campaigns!B{r}/campaigns!C{r},1))'),
          col("roas", "number", "revenue ÷ spend, 2 decimals", "doanh thu ÷ chi phí, 2 chữ số", "=ROUND(campaigns!D{r}/campaigns!B{r},2)"), col("profit", "number", "profit after advertising, 0 decimals", "lợi nhuận sau quảng cáo, 0 chữ số", "=ROUND(campaigns!D{r}*campaigns!E{r}-campaigns!B{r},0)"),
          col("decision", "text", "Scale or Fix or stop", "Scale hoặc Fix or stop", '=IF(D{r}>0,"Scale","Fix or stop")')],
    wrong={"zero_cpa": ("Shows 0 when there are no orders -> the worst campaign looks like the cheapest", "Ghi 0 khi không có đơn -> chiến dịch tệ nhất trông như rẻ nhất", {"B": "=IF(campaigns!C{r}=0,0,ROUND(campaigns!B{r}/campaigns!C{r},1))"}),
           "forgets_margin": ("Revenue minus spend -> the cost of the products is missing", "Doanh thu trừ chi phí quảng cáo -> thiếu giá vốn sản phẩm", {"D": "=ROUND(campaigns!D{r}-campaigns!B{r},0)"}),
           "fixed_roas": ("Uses ROAS ≥ 3 for everybody -> wrong for products with a small or a large margin", "Dùng ROAS ≥ 3 cho tất cả -> sai với sản phẩm biên lãi thấp hoặc cao", {"E": '=IF(C{r}>=3,"Scale","Fix or stop")'})},
    reference=r920, round_inputs=lambda f: [(r * m - s, 0) for r, m, s in Z(f["campaigns"].revenue, f["campaigns"].margin, f["campaigns"].spend)] + [(s / o, 1) for s, o in Z(f["campaigns"].spend, f["campaigns"].orders) if o], formats={"D": MONEY},
    **ctx(MIRA, "The weekly meeting looks at ROAS. The products behind the campaigns have very different margins, so the same ROAS can mean a profit or a loss.", "Buổi họp tuần nhìn vào ROAS. Sản phẩm phía sau các chiến dịch có biên lãi rất khác nhau, nên cùng một ROAS có thể là lãi hoặc lỗ."),
    rules=[("`cpa` = `spend` ÷ `orders`. Write `no orders` when there are none.", "`cpa` = `spend` ÷ `orders`. Ghi `no orders` khi chưa có đơn.", "zero_cpa"), ("`profit` = `revenue` × `margin` − `spend`.", "`profit` = `revenue` × `margin` − `spend`.", "forgets_margin"),
           ("`decision` = `Scale` when the profit is above 0, whatever the ROAS.", "`decision` = `Scale` khi lợi nhuận trên 0, bất kể ROAS.", "fixed_roas")],
    approach_en=["Protect the division with `IF`.", "The break-even ROAS is 1 ÷ margin."], approach_vi=["Bảo vệ phép chia bằng `IF`.", "ROAS hòa vốn là 1 ÷ biên lãi."],
    insight_en="A ROAS of 5.5 loses money and 2.6 earns it. How do you explain this in one sentence?", insight_vi="ROAS 5,5 thì lỗ còn 2,6 lại lãi. Bạn giải thích điều này trong một câu thế nào?", required_functions=["IF", "ROUND"])


# ---------------------------------------------------------------- 921 holdout
def b921(rng, i):
    rows = []
    for k, n in enumerate(("Birthday voucher", "Free shipping", "Win-back mail", "Flash sale", "New arrival", "Loyalty points")):
        a, h = rng.randint(20, 90) * 100, rng.randint(6, 18) * 100
        p0 = rng.uniform(0.02, 0.06)
        up = [0.002, 0.02, 0.012, 0.03, -0.004, 0.006][k]
        rows.append({"campaign": n, "reached": a, "buyers": round(a * (p0 + up)), "holdout": h, "holdout_buyers": round(h * p0), "cost": rng.randint(3, 20) * 1000})
    return {"campaigns": rows, "settings": [{"margin_per_order": rng.choice([90, 110, 130])}]}


def _inc(d):
    return [a * (b / a - y / x) for a, b, x, y in Z(d.reached, d.buyers, d.holdout, d.holdout_buyers)]


def r921(f):
    d, m = f["campaigns"], f["settings"].margin_per_order[0]
    n = [xround(x, 0) for x in _inc(d)]
    return D(("campaign", d.campaign), ("lift_points", [xround((b / a - y / x) * 100, 2) for a, b, x, y in Z(d.reached, d.buyers, d.holdout, d.holdout_buyers)]), ("incremental_orders", n),
             ("cost_per_incremental", [xround(c / x, 1) if x > 0 else "no effect" for c, x in Z(d.cost, n)]), ("result", [xround(x * m - c, 0) for x, c in Z(n, d.cost)]))


X921 = rowwise(
    slug="excel-921-holdout-incremental-profit", title="What Did the Voucher Really Add?", title_vi="Voucher thật sự tạo thêm được gì?", difficulty="medium", tags=["marketing", "incrementality"],
    sheets=[Sheet("campaigns", [C("campaign", TXT, "Campaign", "Chiến dịch"), C("reached", INT, "Customers reached", "Số khách được tiếp cận"), C("buyers", INT, "Buyers among them", "Số người mua trong đó"), C("holdout", INT, "Customers in the random holdout", "Số khách trong nhóm holdout ngẫu nhiên"), C("holdout_buyers", INT, "Buyers in the holdout", "Số người mua trong holdout"), C("cost", INT, "Campaign cost (thousand VND)", "Chi phí chiến dịch (nghìn VND)")], *note(6, "campaigns", "chiến dịch")),
            Sheet("settings", [C("margin_per_order", INT, "Contribution per order (thousand VND)", "Lãi đóng góp mỗi đơn (nghìn VND)")], *SET)],
    build=b921, rows=range(2, 8), **lay("campaigns", "campaign"),
    cols=[ref("campaigns", "campaign", "Campaign", "Chiến dịch"), col("lift_points", "number", "difference of the two rates in points, 2 decimals", "chênh lệch hai tỷ lệ theo điểm phần trăm, 2 chữ số", "=ROUND((campaigns!C{r}/campaigns!B{r}-campaigns!E{r}/campaigns!D{r})*100,2)"),
          col("incremental_orders", "number", "orders added, 0 decimals", "số đơn tạo thêm, 0 chữ số", "=ROUND(campaigns!C{r}-campaigns!B{r}*campaigns!E{r}/campaigns!D{r},0)"),
          col("cost_per_incremental", "text", "cost ÷ added orders, 1 decimal, or `no effect`", "chi phí ÷ số đơn tạo thêm, 1 chữ số, hoặc `no effect`", '=IF(C{r}>0,ROUND(campaigns!F{r}/C{r},1),"no effect")'),
          col("result", "number", "added orders × margin − cost", "số đơn tạo thêm × lãi − chi phí", "=ROUND(C{r}*settings!$A$2-campaigns!F{r},0)")],
    wrong={"raw_counts": ("Subtracts the buyers of two groups of different size -> the small holdout exaggerates the effect", "Trừ số người mua của hai nhóm khác quy mô -> holdout nhỏ làm phóng đại tác động", {"C": "=campaigns!C{r}-campaigns!E{r}"}),
           "all_buyers": ("Divides by all buyers -> credits the campaign with customers who would have bought anyway", "Chia cho mọi người mua -> ghi công cả khách đằng nào cũng mua", {"D": '=IF(C{r}>0,ROUND(campaigns!F{r}/campaigns!C{r},1),"no effect")'}),
           "relative_margin": ("Uses settings!A2 without $ -> filled down, the margin becomes empty", "Dùng settings!A2 không có $ -> khi kéo xuống, lãi thành ô trống", {"E": "=ROUND(C{r}*settings!A{r}-campaigns!F{r},0)"})},
    reference=r921, round_inputs=lambda f: [(x, 0) for x in _inc(f["campaigns"])] + [((b / a - y / x) * 100, 2) for a, b, x, y in Z(f["campaigns"].reached, f["campaigns"].buyers, f["campaigns"].holdout, f["campaigns"].holdout_buyers)], formats={"E": MONEY},
    **ctx(MIRA, "Each campaign kept a random group without the voucher. Now you can calculate what the voucher added, and whether it paid for itself.", "Mỗi chiến dịch giữ lại một nhóm ngẫu nhiên không nhận voucher. Nhờ vậy bạn tính được voucher tạo thêm bao nhiêu và có bù nổi chi phí không."),
    rules=[("`incremental_orders` = `buyers` − `reached` × rate of the holdout, 0 decimals.", "`incremental_orders` = `buyers` − `reached` × tỷ lệ của holdout, 0 chữ số.", "raw_counts"), ("`cost_per_incremental` divides by the **added** orders. Write `no effect` when there are none.", "`cost_per_incremental` chia cho số đơn **tạo thêm**. Ghi `no effect` khi không có.", "all_buyers"),
           ("`result` = added orders × `margin_per_order` − `cost`.", "`result` = số đơn tạo thêm × `margin_per_order` − `cost`.", "relative_margin")],
    approach_en=["The holdout rate tells you how many would have bought anyway.", "Fix the setting with `$A$2`."], approach_vi=["Tỷ lệ của holdout cho biết bao nhiêu người đằng nào cũng mua.", "Cố định ô cài đặt bằng `$A$2`."],
    insight_en="A campaign with thousands of buyers has a negative result. Would you stop it or change it?", insight_vi="Một chiến dịch có hàng nghìn người mua lại có kết quả âm. Bạn sẽ dừng hay thay đổi nó?", required_functions=["IF", "ROUND"])


# ---------------------------------------------------------------- 922 A/B test
def b922(rng, i):
    rows = []
    for n, p, d in (("Free gift", 0.04, 0.012), ("New photo", 0.06, 0.001), ("Red button", 0.05, 0.004), ("Long form", 0.07, -0.013), ("Reviews on top", 0.03, 0.009), ("Fast checkout", 0.05, 0.003)):
        a, b = rng.randint(4000, 9000), rng.randint(4000, 9000)
        rows.append({"experiment": n, "visitors_a": a, "buyers_a": round(a * p), "visitors_b": b, "buyers_b": round(b * (p + d))})
    return {"tests": rows}


def _z(d):
    out = []
    for na, a, nb, b in Z(d.visitors_a, d.buyers_a, d.visitors_b, d.buyers_b):
        p = (a + b) / (na + nb)
        out.append((b / nb - a / na) / math.sqrt(p * (1 - p) * (1 / na + 1 / nb)))
    return out


def r922(f):
    d = f["tests"]
    z = [xround(x, 2) for x in _z(d)]
    return D(("experiment", d.experiment), ("rate_a", [xround(x / n, 4) for x, n in Z(d.buyers_a, d.visitors_a)]), ("rate_b", [xround(x / n, 4) for x, n in Z(d.buyers_b, d.visitors_b)]), ("z_score", z),
             ("verdict", ["B better" if x > 1.96 else "B worse" if x < -1.96 else "Not proven" for x in z]))


_P = "((tests!C{r}+tests!E{r})/(tests!B{r}+tests!D{r}))"
X922 = rowwise(
    slug="excel-922-ab-test-z-score", title="A/B Test: Effect or Luck?", title_vi="A/B test: tác động thật hay may mắn?", difficulty="hard", tags=["marketing", "ab-test", "z-test"],
    sheets=[Sheet("tests", [C("experiment", TXT, "Experiment", "Thử nghiệm"), C("visitors_a", INT, "Visitors in A", "Số khách ở A"), C("buyers_a", INT, "Buyers in A", "Số người mua ở A"), C("visitors_b", INT, "Visitors in B", "Số khách ở B"), C("buyers_b", INT, "Buyers in B", "Số người mua ở B")], *note(6, "experiments", "thử nghiệm"))],
    build=b922, rows=range(2, 8), **lay("tests", "experiment"),
    cols=[ref("tests", "experiment", "Experiment", "Thử nghiệm"), col("rate_a", "number", "conversion of A, 4 decimals", "conversion của A, 4 chữ số", "=ROUND(tests!C{r}/tests!B{r},4)"), col("rate_b", "number", "conversion of B, 4 decimals", "conversion của B, 4 chữ số", "=ROUND(tests!E{r}/tests!D{r},4)"),
          col("z_score", "number", "z-score, 2 decimals", "z-score, 2 chữ số", f"=ROUND((tests!E{{r}}/tests!D{{r}}-tests!C{{r}}/tests!B{{r}})/SQRT({_P}*(1-{_P})*(1/tests!B{{r}}+1/tests!D{{r}})),2)"),
          col("verdict", "text", "B better, B worse or Not proven", "B better, B worse hoặc Not proven", '=IF(D{r}>1.96,"B better",IF(D{r}<-1.96,"B worse","Not proven"))')],
    wrong={"no_root": ("Forgets the square root -> the z-score explodes", "Quên căn bậc hai -> z-score tăng vọt", {"D": f"=ROUND((tests!E{{r}}/tests!D{{r}}-tests!C{{r}}/tests!B{{r}})/({_P}*(1-{_P})*(1/tests!B{{r}}+1/tests!D{{r}})),2)"}),
           "average_rate": ("Uses the simple average of the two rates instead of the common rate -> wrong when the groups differ in size", "Dùng trung bình đơn giản của hai tỷ lệ thay vì tỷ lệ chung -> sai khi hai nhóm khác quy mô",
                            {"D": "=ROUND((tests!E{r}/tests!D{r}-tests!C{r}/tests!B{r})/SQRT(((tests!C{r}/tests!B{r}+tests!E{r}/tests!D{r})/2)*(1-(tests!C{r}/tests!B{r}+tests!E{r}/tests!D{r})/2)*(1/tests!B{r}+1/tests!D{r})),2)"}),
           "sign_only": ("Declares a winner from the higher rate", "Tuyên bố người thắng chỉ vì tỷ lệ cao hơn", {"E": '=IF(C{r}>B{r},"B better","B worse")'})},
    reference=r922, round_inputs=lambda f: [(x, 2) for x in _z(f["tests"])] + [(x / n, 4) for x, n in Z(f["tests"].buyers_a, f["tests"].visitors_a)] + [(x / n, 4) for x, n in Z(f["tests"].buyers_b, f["tests"].visitors_b)], formats={"B": PCT, "C": PCT},
    **ctx(MIRA, "Six experiments ended last week. In five of them B has the higher rate. How many of these wins are real?", "Sáu thử nghiệm kết thúc tuần trước. Ở năm thử nghiệm, B có tỷ lệ cao hơn. Bao nhiêu chiến thắng trong số đó là thật?"),
    rules=[("`z_score` = (rate B − rate A) ÷ √(p × (1 − p) × (1/visitors A + 1/visitors B)), with unrounded rates.", "`z_score` = (tỷ lệ B − tỷ lệ A) ÷ √(p × (1 − p) × (1/khách A + 1/khách B)), dùng tỷ lệ chưa làm tròn.", "no_root"), ("p = **all** buyers ÷ **all** visitors of both groups.", "p = **toàn bộ** người mua ÷ **toàn bộ** khách của hai nhóm.", "average_rate"),
           ("`verdict`: above 1.96 → `B better`, below −1.96 → `B worse`, otherwise `Not proven`.", "`verdict`: trên 1,96 → `B better`, dưới −1,96 → `B worse`, còn lại `Not proven`.", "sign_only")],
    approach_en=["Build the formula in parts: difference, p, root.", "`Not proven` does not mean `no effect`."], approach_vi=["Dựng công thức theo từng phần: chênh lệch, p, căn.", "`Not proven` không có nghĩa là `không có tác động`."],
    insight_en="A result is not proven after two weeks. Which three options does the team have?", insight_vi="Sau hai tuần kết quả vẫn chưa được chứng minh. Team có ba lựa chọn nào?", required_functions=["SQRT", "IF"])


# ---------------------------------------------------------------- 923 RFM
def b923(rng, i):
    rows = []
    for k in range(8):
        n = rng.randint(1, 12)
        rec = [5, 20, 60, 90, 120, 30, 200, 91][k] if i == 0 else rng.randint(1, 240)
        last = dt.date(2026, 6, 30) - dt.timedelta(days=rec)
        rows.append({"customer_id": f"C{101 + k}", "last_order": last, "orders": n, "spent": n * rng.randint(150, 600)})
    rows[1].update(orders=5)
    rows[4].update(orders=7, last_order=dt.date(2026, 6, 30) - dt.timedelta(days=130))
    return {"customers": rows, "settings": [{"report_date": dt.date(2026, 6, 30), "active_days": 90, "loyal_orders": 5}]}


def r923(f):
    d, s = f["customers"], f["settings"]
    rec = [int((s.report_date[0] - x).days) for x in d.last_order]
    lim, loy = s.active_days[0], s.loyal_orders[0]
    return D(("customer_id", d.customer_id), ("recency_days", rec), ("avg_order", [xround(a / b, 1) for a, b in Z(d.spent, d.orders)]),
             ("segment", ["Champion" if r <= lim and o >= loy else "Active" if r <= lim else "At risk" if o >= loy else "Lost" for r, o in Z(rec, d.orders)]))


X923 = rowwise(
    slug="excel-923-rfm-segment", title="RFM Segment per Customer", title_vi="Nhóm RFM của từng khách", difficulty="medium", tags=["marketing", "rfm", "crm"],
    sheets=[Sheet("customers", [C("customer_id", TXT, "Customer", "Khách hàng"), C("last_order", "DATE", "Date of the last order", "Ngày đặt đơn cuối"), C("orders", INT, "Orders in the period", "Số đơn trong kỳ"), C("spent", INT, "Money spent (thousand VND)", "Số tiền đã chi (nghìn VND)")], *note(8, "customers", "khách hàng")),
            Sheet("settings", [C("report_date", "DATE", "Report date", "Ngày báo cáo"), C("active_days", INT, "Active up to this many days", "Còn hoạt động nếu không quá số ngày này"), C("loyal_orders", INT, "Loyal from this many orders", "Thân thiết từ số đơn này")], *SET)],
    build=b923, rows=range(2, 10), **lay("customers", "customer_id"),
    cols=[ref("customers", "customer_id", "Customer", "Khách hàng"), col("recency_days", "number", "days from the last order to the report date", "số ngày từ đơn cuối đến ngày báo cáo", "=settings!$A$2-customers!B{r}"), col("avg_order", "number", "spent ÷ orders, 1 decimal", "số tiền ÷ số đơn, 1 chữ số", "=ROUND(customers!D{r}/customers!C{r},1)"),
          col("segment", "text", "Champion, Active, At risk or Lost", "Champion, Active, At risk hoặc Lost", '=IF(B{r}<=settings!$B$2,IF(customers!C{r}>=settings!$C$2,"Champion","Active"),IF(customers!C{r}>=settings!$C$2,"At risk","Lost"))')],
    wrong={"border_90": ("Uses < instead of <= -> a customer at exactly the limit falls out", "Dùng < thay vì <= -> khách đúng bằng ngưỡng bị loại", {"D": '=IF(B{r}<settings!$B$2,IF(customers!C{r}>=settings!$C$2,"Champion","Active"),IF(customers!C{r}>=settings!$C$2,"At risk","Lost"))'}),
           "more_than_five": ("Uses > for the orders -> five orders are not loyal", "Dùng > cho số đơn -> năm đơn không được coi là thân thiết", {"D": '=IF(B{r}<=settings!$B$2,IF(customers!C{r}>settings!$C$2,"Champion","Active"),IF(customers!C{r}>settings!$C$2,"At risk","Lost"))'}),
           "no_at_risk": ("Calls every silent customer lost -> the most valuable list is missing", "Coi mọi khách im lặng là đã mất -> thiếu mất danh sách giá trị nhất", {"D": '=IF(B{r}<=settings!$B$2,IF(customers!C{r}>=settings!$C$2,"Champion","Active"),"Lost")'})},
    reference=r923, round_inputs=lambda f: [(a / b, 1) for a, b in Z(f["customers"].spent, f["customers"].orders)],
    **ctx(MIRA, "The CRM team will send four different messages on Monday. Sort eight test customers into segments before the rule goes live.", "Thứ Hai team CRM sẽ gửi bốn loại tin nhắn khác nhau. Hãy phân nhóm tám khách mẫu trước khi áp dụng quy tắc."),
    rules=[("A customer is active when `recency_days` is **at most** `active_days`.", "Khách còn hoạt động khi `recency_days` **không quá** `active_days`.", "border_90"), ("A customer is loyal **from** `loyal_orders` orders. Active and loyal → `Champion`, active only → `Active`.", "Khách thân thiết **từ** `loyal_orders` đơn trở lên. Hoạt động và thân thiết → `Champion`, chỉ hoạt động → `Active`.", "more_than_five"),
           ("Silent but loyal → `At risk`. Silent and not loyal → `Lost`.", "Im lặng nhưng thân thiết → `At risk`. Im lặng và không thân thiết → `Lost`.", "no_at_risk")],
    approach_en=["Date − date gives days in Excel.", "Two questions, four answers: nest one `IF` in each branch."], approach_vi=["Trong Excel, ngày − ngày ra số ngày.", "Hai câu hỏi, bốn câu trả lời: lồng một `IF` vào mỗi nhánh."],
    insight_en="Which segment should not receive a discount, and why?", insight_vi="Nhóm nào không nên nhận giảm giá, vì sao?", required_functions=["IF"])


# ---------------------------------------------------------------- 924 turnover
def b924(rng, i):
    rows = []
    for n, a in (("Engineering", 160), ("Sales", 90), ("Support", 60), ("Finance", 20), ("Marketing", 30), ("Operations", 110)):
        s = a + rng.randint(-10, 10)
        v, o = rng.randint(1, max(2, s // 8)), rng.randint(0, max(1, s // 20))
        rows.append({"department": n, "start_headcount": s, "joined": rng.randint(0, s // 4), "voluntary": v, "other_leavers": o})
    if i == 0:
        rows[2].update(joined=0, voluntary=14, other_leavers=6)
    rows[4].update(voluntary=max(rows[4]["voluntary"], 7), joined=1)
    return {"departments": rows, "settings": [{"months": rng.choice([3, 6]), "alarm": 0.15}]}


def _to(f):
    d, m = f["departments"], f["settings"].months[0]
    e = d.start_headcount + d.joined - d.voluntary - d.other_leavers
    avg = (d.start_headcount + e) / 2
    return e, [(v + o) / a * 12 / m for v, o, a in Z(d.voluntary, d.other_leavers, avg)], [v / a * 12 / m for v, a in Z(d.voluntary, avg)]


def r924(f):
    e, t, v = _to(f)
    v = [xround(x, 4) for x in v]
    return D(("department", f["departments"].department), ("end_headcount", e), ("annual_turnover", [xround(x, 4) for x in t]), ("annual_voluntary", v), ("status", ["Alarm" if x > f["settings"].alarm[0] else "OK" for x in v]))


_A = "((departments!B{r}+B{r})/2)"
X924 = rowwise(
    slug="excel-924-annualised-turnover", title="Annualised Turnover by Department", title_vi="Turnover quy năm theo phòng ban", difficulty="easy", tags=["hr", "turnover"],
    sheets=[Sheet("departments", [C("department", TXT, "Department", "Phòng ban"), C("start_headcount", INT, "Headcount at the start", "Headcount đầu kỳ"), C("joined", INT, "Joined in the period", "Vào làm trong kỳ"), C("voluntary", INT, "Resignations", "Số người tự xin nghỉ"), C("other_leavers", INT, "Other departures", "Số người nghỉ khác")], *note(6, "departments", "phòng ban")),
            Sheet("settings", [C("months", INT, "Length of the period in months", "Độ dài kỳ tính bằng tháng"), C("alarm", "NUMERIC(5,3)", "Alarm above this voluntary rate per year", "Báo động khi tỷ lệ tự nguyện mỗi năm vượt mức này")], *SET)],
    build=b924, rows=range(2, 8), **lay("departments", "department"),
    cols=[ref("departments", "department", "Department", "Phòng ban"), col("end_headcount", "number", "headcount at the end", "headcount cuối kỳ", "=departments!B{r}+departments!C{r}-departments!D{r}-departments!E{r}"),
          col("annual_turnover", "number", "all departures ÷ average headcount, per year, 4 decimals", "mọi người nghỉ ÷ headcount bình quân, quy năm, 4 chữ số", f"=ROUND((departments!D{{r}}+departments!E{{r}})/{_A}*12/settings!$A$2,4)"),
          col("annual_voluntary", "number", "the same with resignations only", "tương tự, chỉ tính người tự xin nghỉ", f"=ROUND(departments!D{{r}}/{_A}*12/settings!$A$2,4)"), col("status", "text", "Alarm or OK", "Alarm hoặc OK", '=IF(D{r}>settings!$B$2,"Alarm","OK")')],
    wrong={"start_only": ("Divides by the headcount at the start -> wrong when the department grew or shrank", "Chia cho headcount đầu kỳ -> sai khi phòng ban tăng hoặc giảm người", {"C": "=ROUND((departments!D{r}+departments!E{r})/departments!B{r}*12/settings!$A$2,4)", "D": "=ROUND(departments!D{r}/departments!B{r}*12/settings!$A$2,4)"}),
           "not_annualised": ("Forgets to annualise -> the rate of a quarter looks harmless", "Quên quy năm -> tỷ lệ của một quý trông vô hại", {"C": f"=ROUND((departments!D{{r}}+departments!E{{r}})/{_A},4)", "D": f"=ROUND(departments!D{{r}}/{_A},4)"}),
           "alarm_on_total": ("Judges the total turnover -> company decisions raise the alarm too", "Xét turnover tổng -> quyết định của công ty cũng gây báo động", {"E": '=IF(C{r}>settings!$B$2,"Alarm","OK")'})},
    reference=r924, round_inputs=lambda f: [(x, 4) for x in _to(f)[1] + _to(f)[2]], formats={"C": PCT, "D": PCT},
    **ctx(ORION, "The figures cover only part of the year. The management compares them with last year's rate, so they have to be annualised.", "Số liệu chỉ gồm một phần của năm. Ban lãnh đạo so với tỷ lệ cả năm ngoái, nên phải quy đổi ra năm."),
    rules=[("Rates use the **average** headcount: (start + end) ÷ 2.", "Tỷ lệ dùng headcount **bình quân**: (đầu kỳ + cuối kỳ) ÷ 2.", "start_only"), ("Annualise: × 12 ÷ `months`.", "Quy năm: × 12 ÷ `months`.", "not_annualised"), ("`status` = `Alarm` when the **voluntary** rate is above `alarm`.", "`status` = `Alarm` khi tỷ lệ **tự nguyện** vượt `alarm`.", "alarm_on_total")],
    approach_en=["Calculate the end headcount first and reuse it.", "`$A$2` keeps the setting when you fill down."], approach_vi=["Tính headcount cuối kỳ trước rồi dùng lại.", "`$A$2` giữ nguyên ô cài đặt khi kéo xuống."],
    insight_en="A department of 20 people shows 25%. How many departures is that, and what do you write next to the rate?", insight_vi="Một phòng 20 người có tỷ lệ 25%. Đó là bao nhiêu người, và bạn ghi gì bên cạnh tỷ lệ?", required_functions=["ROUND", "IF"])


# ---------------------------------------------------------------- 925 time to fill
def b925(rng, i):
    rows = []
    for k in range(8):
        o = dt.date(2026, 1, 5) + dt.timedelta(days=rng.randint(0, 100))
        ap = o + dt.timedelta(days=rng.randint(2, 40))
        ac = ap + dt.timedelta(days=rng.randint(8, 45))
        if k in (2, 6):
            ap = ac = None
        rows.append({"position": f"P{201 + k}", "opened": o, "hire_applied": ap, "offer_accepted": ac})
    rows[0].update(opened=dt.date(2026, 3, 1), hire_applied=dt.date(2026, 3, 20), offer_accepted=dt.date(2026, 4, 30))
    return {"positions": rows, "settings": [{"report_date": dt.date(2026, 6, 30), "target_days": 60}]}


def r925(f):
    d, s = f["positions"], f["settings"]
    rep, tg = s.report_date[0], s.target_days[0]
    op = [x is None or x != x for x in d.offer_accepted]
    age = [(rep - o).days if z else (a - o).days for o, a, z in Z(d.opened, d.offer_accepted, op)]
    return D(("position", d.position), ("status", ["Open" if z else "Filled" for z in op]), ("days_open", age), ("time_to_hire", [None if z else (a - p).days for a, p, z in Z(d.offer_accepted, d.hire_applied, op)]), ("over_target", ["yes" if a > tg else "no" for a in age]))


X925 = rowwise(
    slug="excel-925-time-to-fill", title="Time to Fill, Open Positions Included", title_vi="Time to fill, tính cả vị trí còn trống", difficulty="medium", tags=["hr", "recruitment", "dates"],
    sheets=[Sheet("positions", [C("position", TXT, "Position", "Vị trí"), C("opened", "DATE", "Position opened", "Ngày mở vị trí"), C("hire_applied", "DATE", "Application of the person hired (empty = open)", "Ngày nộp hồ sơ của người được tuyển (trống = chưa có)"), C("offer_accepted", "DATE", "Offer accepted (empty = open)", "Ngày nhận offer (trống = chưa có)")], *note(8, "positions", "vị trí")),
            Sheet("settings", [C("report_date", "DATE", "Report date", "Ngày báo cáo"), C("target_days", INT, "Target in days", "Mục tiêu tính bằng ngày")], *SET)],
    build=b925, rows=range(2, 10), **lay("positions", "position"),
    cols=[ref("positions", "position", "Position", "Vị trí"), col("status", "text", "Open or Filled", "Open hoặc Filled", '=IF(positions!D{r}="","Open","Filled")'), col("days_open", "number", "days without a person", "số ngày chưa có người", '=IF(positions!D{r}="",settings!$A$2,positions!D{r})-positions!B{r}'),
          col("time_to_hire", "number", "days from application to acceptance, empty text when open", "số ngày từ nộp hồ sơ đến nhận offer, chuỗi rỗng khi còn trống", '=IF(positions!D{r}="","",positions!D{r}-positions!C{r})'), col("over_target", "text", "yes or no", "yes hoặc no", '=IF(C{r}>settings!$B$2,"yes","no")')],
    wrong={"empty_date_is_zero": ("Subtracts from the empty cell -> an open position gets a huge negative number", "Trừ thẳng với ô trống -> vị trí còn trống ra số âm khổng lồ", {"C": "=positions!D{r}-positions!B{r}"}),
           "hire_from_opening": ("Measures the candidate from the opening -> time to hire and time to fill are the same", "Tính cho ứng viên từ ngày mở vị trí -> time to hire trùng với time to fill", {"D": '=IF(positions!D{r}="","",positions!D{r}-positions!B{r})'}),
           "open_not_late": ("Checks only filled positions -> the oldest open ones never appear as late", "Chỉ xét vị trí đã lấp -> vị trí trống lâu nhất không bao giờ bị ghi là trễ", {"E": '=IF(AND(B{r}="Filled",C{r}>settings!$B$2),"yes","no")'})},
    reference=r925, **ctx(ORION, "Two of eight positions are still open. The old report simply left them out. Yours shows how long the teams have really been waiting.", "Hai trong tám vị trí vẫn còn trống. Báo cáo cũ đơn giản là bỏ chúng ra. Báo cáo của bạn cho thấy các team thật sự đã chờ bao lâu."),
    rules=[("`days_open` = `offer_accepted` − `opened`. For an open position count until `report_date`.", "`days_open` = `offer_accepted` − `opened`. Với vị trí còn trống, đếm đến `report_date`.", "empty_date_is_zero"), ("`time_to_hire` = `offer_accepted` − `hire_applied`. Empty text (`\"\"`) for open positions.", "`time_to_hire` = `offer_accepted` − `hire_applied`. Chuỗi rỗng (`\"\"`) với vị trí còn trống.", "hire_from_opening"),
           ("`over_target` = `yes` when `days_open` is above `target_days`, for filled **and** open positions.", "`over_target` = `yes` khi `days_open` vượt `target_days`, với cả vị trí đã lấp **và** còn trống.", "open_not_late")],
    approach_en=["Test the empty cell with `=\"\"`.", "Time to fill belongs to the team, time to hire to the candidate."], approach_vi=["Kiểm tra ô trống bằng `=\"\"`.", "Time to fill là góc nhìn của team, time to hire là góc nhìn của ứng viên."],
    insight_en="Time to hire is 20 days and time to fill 60. Where are the other 40 days lost?", insight_vi="Time to hire 20 ngày, time to fill 60 ngày. 40 ngày còn lại mất ở đâu?", required_functions=["IF"])


# ---------------------------------------------------------------- 926 raise matrix
def b926(rng, i):
    lv = [("Junior", 14, 24), ("Analyst", 20, 30), ("Senior", 28, 42)]
    rows = []
    for k in range(9):
        n, a, b = lv[k % 3]
        rows.append({"employee_id": f"E{301 + k}", "level": n, "salary": round((a + b) / 2 * [0.78, 0.95, 1.18, 0.86, 1.02, 0.9, 1.15, 0.88, 1.1][k] * rng.uniform(0.98, 1.02), 1), "rating": ["Strong", "Good", "Weak", "Good", "Strong", "Good", "Strong", "Weak", "Good"][k]})
    return {"employees": rows, "ranges": [{"level": n, "minimum": a, "midpoint": (a + b) / 2, "maximum": b} for n, a, b in lv]}


def _r926(f):
    mid = dict(zip(f["ranges"].level, f["ranges"].midpoint, strict=True))
    return [s / mid[x] for s, x in Z(f["employees"].salary, f["employees"].level)]


def r926(f):
    d = f["employees"]
    c = [xround(x, 2) for x in _r926(f)]
    t = {"Strong": (0.1, 0.07, 0.04), "Good": (0.07, 0.04, 0.02), "Weak": (0, 0, 0)}
    p = [t[g][0 if x < 0.9 else 1 if x <= 1.1 else 2] for x, g in Z(c, d.rating)]
    return D(("employee_id", d.employee_id), ("compa_ratio", c), ("raise_pct", p), ("new_salary", [xround(s * (1 + x), 2) for s, x in Z(d.salary, p)]))


_M = "INDEX(ranges!$C$2:$C$4,MATCH(employees!B{r},ranges!$A$2:$A$4,0))"
_RAISE = 'IF(employees!D{r}="Weak",0,IF(employees!D{r}="Strong",IF(B{r}<0.9,0.1,IF(B{r}<=1.1,0.07,0.04)),IF(B{r}<0.9,0.07,IF(B{r}<=1.1,0.04,0.02))))'
X926 = rowwise(
    slug="excel-926-raise-matrix", title="A Fair Raise from Rating and Range", title_vi="Tăng lương công bằng theo đánh giá và khung lương", difficulty="hard", tags=["hr", "compensation", "lookup"],
    sheets=[Sheet("employees", [C("employee_id", TXT, "Employee code", "Mã nhân viên"), C("level", TXT, "Level", "Cấp bậc"), C("salary", "NUMERIC(8,2)", "Salary (million VND)", "Lương (triệu VND)"), C("rating", TXT, "Strong, Good or Weak", "Strong, Good hoặc Weak")], *note(9, "employees", "nhân viên")),
            Sheet("ranges", [C("level", TXT, "Level", "Cấp bậc"), C("minimum", INT, "Minimum (million VND)", "Tối thiểu (triệu VND)"), C("midpoint", "NUMERIC(8,2)", "Midpoint", "Điểm giữa"), C("maximum", INT, "Maximum", "Tối đa")], *note(3, "levels", "cấp bậc"))],
    build=b926, rows=range(2, 11), **lay("employees", "employee_id"),
    cols=[ref("employees", "employee_id", "Employee code", "Mã nhân viên"), col("compa_ratio", "number", "salary ÷ midpoint of the level, 2 decimals", "lương ÷ midpoint của cấp bậc, 2 chữ số", f"=ROUND(employees!C{{r}}/{_M},2)"), col("raise_pct", "number", "raise from the matrix (0.07 = 7%)", "mức tăng theo ma trận (0.07 = 7%)", f"={_RAISE}"),
          col("new_salary", "number", "salary after the raise, 2 decimals", "lương sau khi tăng, 2 chữ số", "=ROUND(employees!C{r}*(1+C{r}),2)")],
    wrong={"against_maximum": ("Divides by the maximum instead of the midpoint -> everybody looks underpaid", "Chia cho mức tối đa thay vì midpoint -> ai cũng trông bị trả thấp", {"B": "=ROUND(employees!C{r}/INDEX(ranges!$D$2:$D$4,MATCH(employees!B{r},ranges!$A$2:$A$4,0)),2)"}),
           "rating_only": ("Looks only at the rating -> people far below the range never catch up", "Chỉ xét điểm đánh giá -> người ở xa dưới khung không bao giờ đuổi kịp", {"C": '=IF(employees!D{r}="Strong",0.07,IF(employees!D{r}="Good",0.04,0))'}),
           "adds_percent": ("Adds the percentage to the salary -> 0.07 million instead of 7%", "Cộng phần trăm vào lương -> thành 0,07 triệu thay vì 7%", {"D": "=ROUND(employees!C{r}+C{r},2)"})},
    reference=r926, round_inputs=lambda f: [(x, 2) for x in _r926(f)], formats={"C": PCT, "D": MONEY},
    **ctx(ORION, "HR has agreed on a matrix, so that managers no longer negotiate raises one by one. Compa below 0.90 / 0.90 to 1.10 / above 1.10: **Strong** 10% / 7% / 4%, **Good** 7% / 4% / 2%, **Weak** 0%.", "HR đã thống nhất một ma trận để quản lý không phải thương lượng từng người. Compa dưới 0,90 / từ 0,90 đến 1,10 / trên 1,10: **Strong** 10% / 7% / 4%, **Good** 7% / 4% / 2%, **Weak** 0%."),
    rules=[("`compa_ratio` = `salary` ÷ `midpoint` of the employee's own level, 2 decimals.", "`compa_ratio` = `salary` ÷ `midpoint` của đúng cấp bậc nhân viên, 2 chữ số.", "against_maximum"), ("`raise_pct` comes from the matrix, with the **rounded** `compa_ratio`. 0.90 and 1.10 belong to the middle column.", "`raise_pct` lấy từ ma trận, dùng `compa_ratio` **đã làm tròn**. 0,90 và 1,10 thuộc cột giữa.", "rating_only"),
           ("`new_salary` = `salary` × (1 + `raise_pct`), 2 decimals.", "`new_salary` = `salary` × (1 + `raise_pct`), 2 chữ số.", "adds_percent")],
    approach_en=["`INDEX` + `MATCH` finds the midpoint.", "First the rating, then the position: nested `IF`."], approach_vi=["`INDEX` + `MATCH` tìm midpoint.", "Xét điểm đánh giá trước, rồi vị trí trong khung: `IF` lồng nhau."],
    insight_en="A strong employee at 1.18 gets less than a good one at 0.86. How do you explain this to the manager?", insight_vi="Một nhân viên Strong ở mức 1,18 được tăng ít hơn người Good ở mức 0,86. Bạn giải thích với quản lý thế nào?", required_functions=["IF", "INDEX", "MATCH"])


# ---------------------------------------------------------------- 927 eNPS
def b927(rng, i):
    rows = []
    for k, (n, e) in enumerate((("Backend", 30), ("Design", 9), ("Finance", 16), ("Legal", 6), ("Sales", 40), ("Support", 32))):
        a = [rng.randint(20, 28), rng.randint(5, 8), rng.randint(5, 7), rng.randint(2, 4), rng.randint(30, 38), rng.randint(10, 15)][k]
        p = rng.randint(1, a - 1)
        q = rng.randint(0, a - p - (1 if a - p > 1 else 0))
        rows.append({"team": n, "employees": e, "promoters": p, "passives": a - p - q, "detractors": q})
    return {"survey": rows, "settings": [{"min_answers": 5, "min_response": 0.5}]}


def r927(f):
    d, s = f["survey"], f["settings"]
    a = d.promoters + d.passives + d.detractors
    rr = [xround(x / e, 4) for x, e in Z(a, d.employees)]
    e = [xround((p - q) / n * 100, 1) if n >= s.min_answers[0] else "hidden" for p, q, n in Z(d.promoters, d.detractors, a)]
    return D(("team", d.team), ("response_rate", rr), ("enps", e), ("comment", ["Too few answers" if x == "hidden" else "Low response" if r < s.min_response[0] else "OK" for x, r in Z(e, rr)]))


_S = "SUM(survey!C{r}:E{r})"
X927 = rowwise(
    slug="excel-927-enps-report", title="An eNPS Report That Keeps Its Promise", title_vi="Báo cáo eNPS giữ đúng lời hứa", difficulty="easy", tags=["hr", "enps", "privacy"],
    sheets=[Sheet("survey", [C("team", TXT, "Team", "Team"), C("employees", INT, "Employees invited", "Số nhân viên được mời"), C("promoters", INT, "Scores 9 and 10", "Điểm 9 và 10"), C("passives", INT, "Scores 7 and 8", "Điểm 7 và 8"), C("detractors", INT, "Scores 0 to 6", "Điểm 0 đến 6")], *note(6, "teams", "team")),
            Sheet("settings", [C("min_answers", INT, "Fewest answers for a published score", "Số câu trả lời tối thiểu để công bố điểm"), C("min_response", "NUMERIC(5,3)", "Lowest acceptable response rate", "Tỷ lệ phản hồi thấp nhất chấp nhận được")], *SET)],
    build=b927, rows=range(2, 8), **lay("survey", "team"),
    cols=[ref("survey", "team", "Team", "Team"), col("response_rate", "number", "answers ÷ employees, 4 decimals", "số câu trả lời ÷ số nhân viên, 4 chữ số", f"=ROUND({_S}/survey!B{{r}},4)"),
          col("enps", "text", "eNPS with 1 decimal, or `hidden`", "eNPS 1 chữ số, hoặc `hidden`", f'=IF({_S}<settings!$A$2,"hidden",ROUND((survey!C{{r}}-survey!E{{r}})/{_S}*100,1))'),
          col("comment", "text", "Too few answers, Low response or OK", "Too few answers, Low response hoặc OK", '=IF(C{r}="hidden","Too few answers",IF(B{r}<settings!$B$2,"Low response","OK"))')],
    wrong={"no_passives": ("Leaves the passives out of the denominator -> the score is exaggerated", "Bỏ passives khỏi mẫu số -> điểm bị phóng đại", {"C": f'=IF({_S}<settings!$A$2,"hidden",ROUND((survey!C{{r}}-survey!E{{r}})/(survey!C{{r}}+survey!E{{r}})*100,1))'}),
           "publishes_all": ("Publishes the score of a tiny team -> colleagues can guess who said what", "Công bố điểm của team rất nhỏ -> đồng nghiệp đoán được ai nói gì", {"C": f"=ROUND((survey!C{{r}}-survey!E{{r}})/{_S}*100,1)"}),
           "response_ignored": ("Never mentions that half of the team was silent", "Không nhắc đến việc một nửa team im lặng", {"D": '=IF(C{r}="hidden","Too few answers","OK")'})},
    reference=r927, round_inputs=lambda f: [((p - q) / (p + s + q) * 100, 1) for p, s, q in Z(f["survey"].promoters, f["survey"].passives, f["survey"].detractors)] + [((p + s + q) / e, 4) for p, s, q, e in Z(f["survey"].promoters, f["survey"].passives, f["survey"].detractors, f["survey"].employees)], formats={"B": PCT},
    **ctx(ORION, "The survey was announced as anonymous. The report goes to every manager.", "Khảo sát được thông báo là ẩn danh. Báo cáo sẽ gửi tới mọi quản lý."),
    rules=[("`enps` = (promoters − detractors) ÷ **all** answers × 100, 1 decimal.", "`enps` = (promoters − detractors) ÷ **toàn bộ** câu trả lời × 100, 1 chữ số.", "no_passives"), ("Write `hidden` when a team has fewer than `min_answers` answers.", "Ghi `hidden` khi team có ít hơn `min_answers` câu trả lời.", "publishes_all"),
           ("`comment`: hidden → `Too few answers`; response rate below `min_response` → `Low response`; otherwise `OK`.", "`comment`: bị ẩn → `Too few answers`; tỷ lệ phản hồi dưới `min_response` → `Low response`; còn lại `OK`.", "response_ignored")],
    approach_en=["`SUM(C:E)` gives the answers.", "Decide about hiding before you calculate."], approach_vi=["`SUM(C:E)` cho số câu trả lời.", "Quyết định có ẩn hay không trước khi tính."],
    insight_en="A team has +40 with a response rate of 35%. What is the title of your slide?", insight_vi="Một team đạt +40 với tỷ lệ phản hồi 35%. Tiêu đề slide của bạn là gì?", required_functions=["IF", "SUM"])


# ---------------------------------------------------------------- 928 OEE
def b928(rng, i):
    rows = []
    for k in range(6):
        sh, br, dn = rng.choice([480, 480, 300]), rng.choice([30, 45]), rng.randint(5, 110)
        run = sh - br - dn
        cy = rng.choice([1, 0.5, 2])
        tot = int(run / cy * rng.uniform(0.66, 0.97))
        rows.append({"shift": f"S{k + 1}", "shift_min": sh, "break_min": br, "downtime_min": dn, "ideal_cycle_min": cy, "total_units": tot, "scrap_units": rng.randint(0, max(1, tot // 9))})
    return {"shifts": rows}


def _o(d):
    return [((s - b - x) / (s - b), c * t / (s - b - x), (t - q) / t) for s, b, x, c, t, q in Z(d.shift_min, d.break_min, d.downtime_min, d.ideal_cycle_min, d.total_units, d.scrap_units)]


def r928(f):
    v = [tuple(xround(x, 4) for x in r) for r in _o(f["shifts"])]
    return D(("shift", f["shifts"]["shift"]), ("availability", [a for a, _, _ in v]), ("performance", [p for _, p, _ in v]), ("quality", [q for *_, q in v]), ("oee", [xround(a * p * q, 3) for a, p, q in v]),
             ("weakest", ["Availability" if a == min(a, p, q) else "Performance" if p == min(a, p, q) else "Quality" for a, p, q in v]))


X928 = rowwise(
    slug="excel-928-oee-calculator", title="OEE Calculator for Six Shifts", title_vi="Bảng tính OEE cho sáu ca", difficulty="easy", tags=["manufacturing", "oee"],
    sheets=[Sheet("shifts", [C("shift", TXT, "Shift", "Ca"), C("shift_min", INT, "Length of the shift (minutes)", "Độ dài ca (phút)"), C("break_min", INT, "Planned breaks", "Nghỉ theo kế hoạch"), C("downtime_min", INT, "Breakdowns and changeovers", "Hỏng máy và đổi mã hàng"), C("ideal_cycle_min", "NUMERIC(8,2)", "Ideal minutes per unit", "Số phút lý tưởng mỗi sản phẩm"), C("total_units", INT, "Units made", "Số sản phẩm làm ra"), C("scrap_units", INT, "Defective units", "Số sản phẩm lỗi")], *note(6, "shifts", "ca"))],
    build=b928, rows=range(2, 8), **lay("shifts", "shift"),
    cols=[ref("shifts", "shift", "Shift", "Ca"), col("availability", "number", "run time ÷ planned time, 4 decimals", "thời gian chạy ÷ kế hoạch, 4 chữ số", "=ROUND((shifts!B{r}-shifts!C{r}-shifts!D{r})/(shifts!B{r}-shifts!C{r}),4)"),
          col("performance", "number", "ideal cycle × units ÷ run time, 4 decimals", "cycle lý tưởng × sản phẩm ÷ thời gian chạy, 4 chữ số", "=ROUND(shifts!E{r}*shifts!F{r}/(shifts!B{r}-shifts!C{r}-shifts!D{r}),4)"), col("quality", "number", "good ÷ total units, 4 decimals", "đạt ÷ tổng, 4 chữ số", "=ROUND((shifts!F{r}-shifts!G{r})/shifts!F{r},4)"),
          col("oee", "number", "product of the three factors, 3 decimals", "tích của ba thành phần, 3 chữ số", "=ROUND(B{r}*C{r}*D{r},3)"), col("weakest", "text", "Availability, Performance or Quality", "Availability, Performance hoặc Quality", '=INDEX({"Availability","Performance","Quality"},MATCH(MIN(B{r}:D{r}),B{r}:D{r},0))')],
    wrong={"breaks_as_loss": ("Divides by the whole shift -> lunch counts as a loss", "Chia cho cả ca -> giờ ăn trưa bị tính là tổn thất", {"B": "=ROUND((shifts!B{r}-shifts!C{r}-shifts!D{r})/shifts!B{r},4)"}),
           "forgets_cycle": ("Divides units by minutes -> only correct when the ideal cycle is 1", "Lấy sản phẩm chia cho phút -> chỉ đúng khi cycle lý tưởng bằng 1", {"C": "=ROUND(shifts!F{r}/(shifts!B{r}-shifts!C{r}-shifts!D{r}),4)"}),
           "average_oee": ("Averages the three factors -> OEE is much too high", "Lấy trung bình ba thành phần -> OEE cao hơn nhiều so với thực tế", {"E": "=ROUND(AVERAGE(B{r}:D{r}),3)"})},
    reference=r928, round_inputs=lambda f: [(x, 4) for r in _o(f["shifts"]) for x in r] + [(xround(a, 4) * xround(p, 4) * xround(q, 4), 3) for a, p, q in _o(f["shifts"])], formats={k: PCT for k in "BCDE"},
    **ctx(KOVA, "The supervisors want a sheet in which they enter one shift and see at once which factor to work on.", "Các trưởng ca muốn một bảng tính chỉ cần nhập một ca là thấy ngay nên cải tiến thành phần nào."),
    rules=[("Planned time = `shift_min` − `break_min`. Run time = planned time − `downtime_min`.", "Thời gian kế hoạch = `shift_min` − `break_min`. Thời gian chạy = kế hoạch − `downtime_min`.", "breaks_as_loss"), ("`performance` = `ideal_cycle_min` × `total_units` ÷ run time.", "`performance` = `ideal_cycle_min` × `total_units` ÷ thời gian chạy.", "forgets_cycle"),
           ("`oee` = availability × performance × quality. `weakest` = the smallest of the three.", "`oee` = availability × performance × quality. `weakest` = thành phần nhỏ nhất.", "average_oee")],
    approach_en=["`MIN` finds the smallest value, `MATCH` its place.", "Check: good units × ideal cycle ÷ planned time."], approach_vi=["`MIN` tìm giá trị nhỏ nhất, `MATCH` tìm vị trí.", "Kiểm tra: sản phẩm đạt × cycle lý tưởng ÷ thời gian kế hoạch."],
    insight_en="Which weekly average of these six shifts is correct, and why not `AVERAGE(E2:E7)`?", insight_vi="Trung bình tuần của sáu ca này tính thế nào cho đúng, vì sao không dùng `AVERAGE(E2:E7)`?", required_functions=["ROUND", "MIN"])


# ---------------------------------------------------------------- 929 Pareto
def b929(rng, i):
    n = sorted((rng.randint(60, 120), rng.randint(40, 58), rng.randint(25, 38), rng.randint(15, 23), rng.randint(8, 13), rng.randint(5, 7), rng.randint(1, 4)), reverse=True)
    c = [20, 50, 60, 10, 300, 40, 900]
    return {"defects": [{"defect": d, "cases": k, "cost_per_case": x} for d, k, x in Z(("Scratched paint", "Loose bolt", "Crooked wheel", "Wrong label", "Bent rim", "Dirty chain", "Cracked frame"), n, c)]}


def r929(f):
    d = f["defects"]
    tot, run, cum, pr = int(d.cases.sum()), 0, [], []
    cost = d.cases * d.cost_per_case
    for k in d.cases:
        pr.append("Focus" if run / tot < 0.8 else "Later")
        run += k
        cum.append(xround(run / tot, 4))
    return D(("defect", d.defect), ("cumulative_share", cum), ("priority", pr), ("cost", cost), ("cost_rank", [1 + sum(y > x for y in cost) for x in cost]))


X929 = rowwise(
    slug="excel-929-pareto-count-and-cost", title="Pareto: by Count and by Cost", title_vi="Pareto: theo số lần và theo chi phí", difficulty="medium", tags=["manufacturing", "pareto"],
    sheets=[Sheet("defects", [C("defect", TXT, "Defect (sorted by cases, largest first)", "Loại lỗi (đã xếp theo số lần, lớn nhất trước)"), C("cases", INT, "Cases", "Số lần"), C("cost_per_case", INT, "Cost per case (thousand VND)", "Chi phí mỗi lần (nghìn VND)")], *note(7, "defects", "loại lỗi"))],
    build=b929, rows=range(2, 9), **lay("defects", "defect"),
    cols=[ref("defects", "defect", "Defect", "Loại lỗi"), col("cumulative_share", "number", "running share of all cases, 4 decimals", "tỷ trọng cộng dồn trên tổng số lần, 4 chữ số", "=ROUND(SUM(defects!$B$2:B{r})/SUM(defects!$B$2:$B$8),4)"),
          col("priority", "text", "Focus or Later", "Focus hoặc Later", '=IF((SUM(defects!$B$2:B{r})-defects!B{r})/SUM(defects!$B$2:$B$8)<0.8,"Focus","Later")'), col("cost", "number", "cases × cost per case", "số lần × chi phí mỗi lần", "=defects!B{r}*defects!C{r}"),
          col("cost_rank", "number", "1 = most expensive", "1 = tốn nhất", "=RANK(D{r},$D$2:$D$8)")],
    wrong={"single_share": ("Shows the share of the row alone -> it never adds up to 100%", "Chỉ ghi tỷ trọng của riêng dòng đó -> không bao giờ cộng tới 100%", {"B": "=ROUND(defects!B{r}/SUM(defects!$B$2:$B$8),4)"}),
           "cut_too_early": ("Compares the share including the row -> the defect crossing 80% is lost", "So tỷ trọng gồm cả dòng đó -> loại lỗi vượt mốc 80% bị bỏ ra", {"C": '=IF(SUM(defects!$B$2:B{r})/SUM(defects!$B$2:$B$8)<0.8,"Focus","Later")'}),
           "rank_by_cases": ("Ranks by the number of cases -> the rare but expensive defect stays at the bottom", "Xếp hạng theo số lần -> lỗi hiếm nhưng đắt vẫn nằm cuối", {"E": "=RANK(defects!B{r},defects!$B$2:$B$8)"})},
    reference=r929, round_inputs=lambda f: [(sum(f["defects"].cases[: k + 1]) / f["defects"].cases.sum(), 4) for k in range(7)], formats={"B": PCT},
    **ctx(KOVA, "The most frequent defect is a scratch that is polished away in a minute. The most expensive one happens a few times a month. Show both views.", "Lỗi thường gặp nhất là vết xước, đánh bóng một phút là xong. Lỗi đắt nhất chỉ xảy ra vài lần mỗi tháng. Hãy cho thấy cả hai góc nhìn."),
    rules=[("`cumulative_share` = cases from the first row down to this one ÷ all cases.", "`cumulative_share` = số lần từ dòng đầu đến dòng này ÷ tổng số lần.", "single_share"), ("`priority` = `Focus` while the share **before** the row is below 0.8, otherwise `Later`.", "`priority` = `Focus` khi tỷ trọng **trước** dòng đó còn dưới 0,8, ngược lại `Later`.", "cut_too_early"),
           ("`cost_rank` ranks by `cost`, 1 = the highest.", "`cost_rank` xếp hạng theo `cost`, 1 = cao nhất.", "rank_by_cases")],
    approach_en=["`SUM($B$2:B2)` grows when you fill down: only the start is fixed.", "Fix the whole range inside `RANK`."], approach_vi=["`SUM($B$2:B2)` dài ra khi kéo xuống: chỉ cố định điểm đầu.", "Cố định cả vùng trong `RANK`."],
    insight_en="The cracked frame is last by count and high by cost. And it is a safety risk. Where do you put it?", insight_vi="Nứt khung đứng cuối theo số lần, cao theo chi phí, lại là rủi ro an toàn. Bạn xếp nó ở đâu?", required_functions=["SUM", "RANK"])


# ---------------------------------------------------------------- 930 material need
def b930(rng, i):
    rows = []
    for n, q, y, pk in (("Frame", 1, 0.95, 10), ("Wheel", 2, 0.97, 20), ("Spoke", 64, 0.98, 500), ("Bolt", 14, 0.99, 200), ("Brake pad", 4, 0.96, 50), ("Saddle", 1, 0.99, 12)):
        rows.append({"part": n, "per_bike": q, "yield_rate": y, "stock": rng.randint(0, 60) * q, "pack_size": pk})
    rows[5].update(stock=2000)
    return {"parts": rows, "settings": [{"bikes": rng.randint(20, 90) * 10 + 7}]}


def r930(f):
    d, b = f["parts"], f["settings"].bikes[0]
    g = [math.ceil(round(b * q / y, 6)) for q, y in Z(d.per_bike, d.yield_rate)]
    n = [max(0, x - s) for x, s in Z(g, d.stock)]
    return D(("part", d.part), ("gross_need", g), ("to_buy", n), ("packs", [math.ceil(x / p) for x, p in Z(n, d.pack_size)]))


X930 = rowwise(
    slug="excel-930-material-need", title="How Much Material Do We Buy?", title_vi="Cần mua bao nhiêu nguyên liệu?", difficulty="medium", tags=["manufacturing", "bom", "yield"],
    sheets=[Sheet("parts", [C("part", TXT, "Part", "Linh kiện"), C("per_bike", INT, "Pieces per bicycle", "Số lượng mỗi xe"), C("yield_rate", "NUMERIC(5,3)", "Share of pieces that survive assembly", "Tỷ lệ linh kiện dùng được sau lắp ráp"), C("stock", INT, "Pieces in stock", "Số lượng trong kho"), C("pack_size", INT, "Pieces per pack", "Số lượng mỗi gói")], *note(6, "parts", "linh kiện")),
            Sheet("settings", [C("bikes", INT, "Bicycles ordered", "Số xe được đặt")], *SET)],
    build=b930, rows=range(2, 8), **lay("parts", "part"),
    cols=[ref("parts", "part", "Part", "Linh kiện"), col("gross_need", "number", "pieces needed including losses", "số lượng cần, gồm cả hao hụt", "=ROUNDUP(ROUND(settings!$A$2*parts!B{r}/parts!C{r},6),0)"), col("to_buy", "number", "pieces missing in stock", "số lượng còn thiếu trong kho", "=MAX(0,B{r}-parts!D{r})"),
          col("packs", "number", "full packs to order", "số gói nguyên cần đặt", "=ROUNDUP(C{r}/parts!E{r},0)")],
    wrong={"adds_loss": ("Adds the loss as a percentage -> a few pieces are missing at the end", "Cộng thêm phần trăm hao hụt -> cuối cùng vẫn thiếu vài cái", {"B": "=ROUNDUP(ROUND(settings!$A$2*parts!B{r}*(1+(1-parts!C{r})),6),0)"}),
           "negative_order": ("Forgets MAX -> a full warehouse leads to a negative order", "Quên MAX -> kho đầy lại ra đơn hàng âm", {"C": "=B{r}-parts!D{r}"}),
           "rounds_packs": ("Rounds the packs to the nearest number -> sometimes one pack too few", "Làm tròn số gói tới số gần nhất -> đôi khi thiếu một gói", {"D": "=ROUND(C{r}/parts!E{r},0)"})},
    reference=r930, **ctx(KOVA, "A dealer has ordered bicycles. Purchasing wants to know what is missing, in full packs.", "Một đại lý vừa đặt xe. Phòng mua hàng muốn biết còn thiếu gì, tính theo gói nguyên."),
    rules=[("`gross_need` = `bikes` × `per_bike` ÷ `yield_rate`, rounded **up**.", "`gross_need` = `bikes` × `per_bike` ÷ `yield_rate`, làm tròn **lên**.", "adds_loss"), ("`to_buy` = `gross_need` − `stock`, never below 0.", "`to_buy` = `gross_need` − `stock`, không bao giờ dưới 0.", "negative_order"), ("`packs` = `to_buy` ÷ `pack_size`, rounded **up**.", "`packs` = `to_buy` ÷ `pack_size`, làm tròn **lên**.", "rounds_packs")],
    approach_en=["Divide by the yield, do not add a percentage.", "`ROUNDUP(…, 0)` gives whole pieces."], approach_vi=["Chia cho yield, đừng cộng thêm phần trăm.", "`ROUNDUP(…, 0)` cho ra số nguyên."],
    insight_en="The yield of the frame rises from 95% to 98%. How many frames does the order save?", insight_vi="Yield của khung tăng từ 95% lên 98%. Đơn hàng này tiết kiệm được bao nhiêu khung?", required_functions=["ROUNDUP", "MAX"])


# ---------------------------------------------------------------- 931 takt and stations
def b931(rng, i):
    c = [rng.randint(45, 80) for _ in range(6)]
    k = rng.randrange(6)
    c[k] = rng.randint(96, 125)
    w = [1] * 6
    j = (k + 2) % 6
    c[j], w[j] = rng.randint(130, 170), 2
    return {"stations": [{"station": n, "cycle_s": x, "workplaces": y} for n, x, y in Z(("Weld", "Paint", "Wheels", "Brakes", "Final assembly", "Inspection"), c, w)], "settings": [{"available_min": 450, "demand": rng.choice([270, 300, 337])}]}


def r931(f):
    d, s = f["stations"], f["settings"]
    e = [a / b for a, b in Z(d.cycle_s, d.workplaces)]
    sec = s.available_min[0] * 60
    takt = sec / s.demand[0]
    return D(("station", d.station), ("effective_cycle_s", [xround(x, 1) for x in e]), ("capacity", [math.floor(round(sec / x, 6)) for x in e]), ("load", [xround(x / takt, 3) for x in e]),
             ("role", ["Bottleneck" if x == max(e) else "Too slow" if x > takt else "OK" for x in e]))


_E = "(stations!B{r}/stations!C{r})"
X931 = rowwise(
    slug="excel-931-takt-and-bottleneck", title="Takt Time and the Bottleneck", title_vi="Takt time và bottleneck", difficulty="medium", tags=["manufacturing", "takt-time", "bottleneck"],
    sheets=[Sheet("stations", [C("station", TXT, "Station", "Trạm"), C("cycle_s", INT, "Seconds per bicycle at one workplace", "Số giây mỗi xe tại một vị trí"), C("workplaces", INT, "Parallel workplaces", "Số vị trí song song")], *note(6, "stations", "trạm")),
            Sheet("settings", [C("available_min", INT, "Working minutes per day", "Số phút làm việc mỗi ngày"), C("demand", INT, "Bicycles ordered per day", "Số xe được đặt mỗi ngày")], *SET)],
    build=b931, rows=range(2, 8), **lay("stations", "station"),
    cols=[ref("stations", "station", "Station", "Trạm"), col("effective_cycle_s", "number", "seconds per bicycle at the station, 1 decimal", "số giây mỗi xe của cả trạm, 1 chữ số", f"=ROUND({_E},1)"), col("capacity", "number", "bicycles per day, rounded down", "số xe mỗi ngày, làm tròn xuống", f"=INT(ROUND(settings!$A$2*60/{_E},6))"),
          col("load", "number", "effective cycle ÷ takt time, 3 decimals", "cycle hiệu dụng ÷ takt time, 3 chữ số", f"=ROUND({_E}/(settings!$A$2*60/settings!$B$2),3)"),
          col("role", "text", "Bottleneck, Too slow or OK", "Bottleneck, Too slow hoặc OK", '=IF(B{r}=MAX($B$2:$B$7),"Bottleneck",IF(D{r}>1,"Too slow","OK"))')],
    wrong={"ignores_parallel": ("Forgets the parallel workplaces -> the wrong station becomes the bottleneck", "Quên vị trí song song -> trạm khác bị coi là bottleneck", {"B": "=ROUND(stations!B{r},1)"}),
           "minutes": ("Mixes minutes and seconds -> the capacity is 60 times too small", "Lẫn phút với giây -> công suất nhỏ đi 60 lần", {"C": f"=INT(ROUND(settings!$A$2/{_E},6))"}),
           "upside_down": ("Divides takt by cycle -> overloaded stations look relaxed", "Lấy takt chia cho cycle -> trạm quá tải trông thảnh thơi", {"D": f"=ROUND((settings!$A$2*60/settings!$B$2)/{_E},3)"})},
    reference=r931, round_inputs=lambda f: [(a / b / (27000 / f["settings"].demand[0]), 3) for a, b in Z(f["stations"].cycle_s, f["stations"].workplaces)],
    **ctx(KOVA, "The manager wants to buy a second paint cabin. First find out which station really limits the line.", "Giám đốc muốn mua thêm một buồng sơn. Trước hết hãy tìm xem trạm nào thật sự giới hạn cả chuyền."),
    rules=[("`effective_cycle_s` = `cycle_s` ÷ `workplaces`.", "`effective_cycle_s` = `cycle_s` ÷ `workplaces`.", "ignores_parallel"), ("`capacity` = `available_min` × 60 ÷ effective cycle, rounded **down**.", "`capacity` = `available_min` × 60 ÷ cycle hiệu dụng, làm tròn **xuống**.", "minutes"),
           ("`load` = effective cycle ÷ takt time (`available_min` × 60 ÷ `demand`). `role`: longest cycle → `Bottleneck`; load above 1 → `Too slow`; otherwise `OK`.", "`load` = cycle hiệu dụng ÷ takt time (`available_min` × 60 ÷ `demand`). `role`: cycle dài nhất → `Bottleneck`; load trên 1 → `Too slow`; còn lại `OK`.", "upside_down")],
    approach_en=["`MAX` over the whole column finds the bottleneck.", "The line is only as fast as its slowest station."], approach_vi=["`MAX` trên cả cột tìm ra bottleneck.", "Cả chuyền chỉ nhanh bằng trạm chậm nhất."],
    insight_en="You halve the time of a station marked `OK`. How many more bicycles leave the line?", insight_vi="Bạn rút ngắn một nửa thời gian của trạm `OK`. Chuyền ra thêm được bao nhiêu xe?", required_functions=["MAX", "IF"])

XL_PROBLEMS_3 = {
    "mkt-channels-funnel": [X920], "mkt-attribution": [X921], "mkt-experiments": [X922], "mkt-retention-crm": [X923],
    "hrm-workforce": [X924], "hrm-recruitment": [X925], "hrm-performance-pay": [X926], "hrm-engagement-attrition": [X927],
    "mfg-production-oee": [X928], "mfg-quality-spc": [X929], "mfg-cost-yield": [X930], "mfg-maintenance-planning": [X931],
}
