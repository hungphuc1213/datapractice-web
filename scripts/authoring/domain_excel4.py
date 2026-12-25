# scripts/authoring/domain_excel4.py
"""SaaS & Product (sas) and Healthcare (hlc) courses: Excel problems excel-932 … excel-939. Companies, hospitals and data are invented."""

from __future__ import annotations

import math

from domain_excel import MONEY, PCT, SET, C, ctx, lay, ref
from domain_excel2 import D, INT, NUM, Z, col
from domain_excel3 import TXT, note
from domain_sql4 import LAMG, NODARA
from excel_authoring import Sheet, rowwise, xround


# ---------------------------------------------------------------- 932 movement of every account
def b932(rng, i):
    rows = []
    for a, k in zip(("Lumi Studio", "Bright Dental", "Hoang Gia Foods", "Pixel Forge", "Song Hong Travel", "Vela Bikes"), ("expansion", "churn", "new", "contraction", "flat", "expansion"), strict=True):
        v = rng.randint(8, 60) * 100
        b, c = {"expansion": (v, v + rng.randint(3, 20) * 100), "churn": (v, 0), "new": (0, v), "contraction": (v, v - rng.randint(1, 6) * 100), "flat": (v, v)}[k]
        rows.append({"account": a, "mrr_may": b, "mrr_june": c})
    if i:
        rng.shuffle(rows)
    return {"accounts": rows}


def r932(f):
    d = f["accounts"]
    P = list(Z(d.mrr_may, d.mrr_june))
    return D(("account", d.account), ("change", [b - a for a, b in P]),
             ("movement", ["New" if a == 0 and b > 0 else "Churn" if b == 0 else "Expansion" if b > a else "Contraction" if b < a else "No change" for a, b in P]),
             ("arr_june", [b * 12 for _, b in P]), ("retained", [min(a, b) for a, b in P]))


X932 = rowwise(
    slug="excel-932-mrr-movement-labels", title="Label Every MRR Change", title_vi="Gắn nhãn cho từng thay đổi MRR", difficulty="easy", tags=["saas", "mrr"],
    sheets=[Sheet("accounts", [C("account", TXT, "Customer account", "Tài khoản khách hàng"), C("mrr_may", INT, "MRR in May (thousand VND), 0 = not a customer", "MRR tháng 5 (nghìn VND), 0 = chưa là khách"), C("mrr_june", INT, "MRR in June (thousand VND), 0 = no longer a customer", "MRR tháng 6 (nghìn VND), 0 = không còn là khách")], *note(6, "accounts", "tài khoản"))],
    build=b932, rows=range(2, 8), **lay("accounts", "account"),
    cols=[ref("accounts", "account", "Customer account", "Tài khoản khách hàng"), col("change", "number", "June − May", "tháng 6 − tháng 5", "=accounts!C{r}-accounts!B{r}"),
          col("movement", "text", "`New`, `Churn`, `Expansion`, `Contraction` or `No change`", "`New`, `Churn`, `Expansion`, `Contraction` hoặc `No change`", '=IF(accounts!B{r}=0,"New",IF(accounts!C{r}=0,"Churn",IF(B{r}>0,"Expansion",IF(B{r}<0,"Contraction","No change"))))'),
          col("arr_june", "number", "MRR of June × 12", "MRR tháng 6 × 12", "=accounts!C{r}*12"),
          col("retained", "number", "part of the May MRR that is still there", "phần MRR của tháng 5 vẫn còn giữ được", "=MIN(accounts!B{r},accounts!C{r})")],
    wrong={"sign_only": ("Looks only at the sign: a new customer becomes Expansion, a lost one Contraction", "Chỉ nhìn dấu: khách mới thành Expansion, khách rời đi thành Contraction", {"C": '=IF(B{r}>0,"Expansion",IF(B{r}<0,"Contraction","No change"))'}),
           "retained_all": ("Counts the expansion as retained revenue", "Tính cả phần mở rộng vào doanh thu giữ được", {"E": "=accounts!C{r}"}),
           "change_times_12": ("Annualises the change instead of the MRR", "Nhân 12 phần thay đổi thay vì MRR", {"D": "=B{r}*12"})},
    reference=r932, formats={"B": MONEY, "D": MONEY, "E": MONEY},
    **ctx(NODARA, "Finance sends the MRR of two months. Before anyone adds up new business and churn, each account needs the right label.", "Phòng tài chính gửi MRR của hai tháng. Trước khi cộng doanh thu mới và churn, mỗi tài khoản cần được gắn đúng nhãn."),
    rules=[("`movement`: 0 in May → `New`; 0 in June → `Churn`; higher → `Expansion`; lower → `Contraction`; equal → `No change`.", "`movement`: tháng 5 bằng 0 → `New`; tháng 6 bằng 0 → `Churn`; tăng → `Expansion`; giảm → `Contraction`; bằng nhau → `No change`.", "sign_only"),
           ("`retained` is the smaller of the two MRR values. A new account retained nothing, and an increase does not count.", "`retained` là giá trị nhỏ hơn trong hai MRR. Tài khoản mới chưa giữ được gì, và phần tăng thêm không được tính.", "retained_all"), ("`arr_june` = MRR of June × 12.", "`arr_june` = MRR tháng 6 × 12.", "change_times_12")],
    approach_en=["Test the two special cases (0 before, 0 now) before you compare.", "`MIN` gives the retained part."], approach_vi=["Kiểm tra hai trường hợp đặc biệt (trước bằng 0, nay bằng 0) rồi mới so sánh.", "`MIN` cho phần giữ được."],
    insight_en="Add up `retained` and divide by the MRR of May. Which metric of the lesson is that?", insight_vi="Cộng cột `retained` rồi chia cho MRR tháng 5. Đó là chỉ số nào trong bài học?", required_functions=["IF"])


# ---------------------------------------------------------------- 933 onboarding funnel by week
def b933(rng, i):
    rows = []
    for k in range(6):
        n = rng.randint(180, 420)
        a, b, c = [(0.8, 0.5, 0.7), (0.78, 0.55, 0.72), (0.82, 0.48, 0.4), (0.5, 0.7, 0.75), (0.8, 0.6, 0.7), (0.85, 0.62, 0.55)][k]
        j = lambda x: x * rng.uniform(0.95, 1.05)  # noqa: E731
        p = round(n * j(a))
        t = round(p * j(b))
        rows.append({"week": f"W{23 + k}", "signups": n, "created_project": p, "invited_team": t, "active_day_7": round(t * j(c))})
    return {"weeks": rows}


def r933(f):
    d = f["weeks"]
    s = [(p / n, t / p, x / t) for n, p, t, x in Z(d.signups, d.created_project, d.invited_team, d.active_day_7)]
    names = ("Create project", "Invite team", "Come back")
    return D(("week", d.week), ("create_rate", [a for a, _, _ in s]), ("invite_rate", [b for _, b, _ in s]), ("return_rate", [c for *_, c in s]),
             ("activation_rate", [x / n for x, n in Z(d.active_day_7, d.signups)]), ("weakest_step", [names[r.index(min(r))] for r in s]))


X933 = rowwise(
    slug="excel-933-onboarding-weakest-step", title="The Weakest Step of the Onboarding", title_vi="Bước yếu nhất của quy trình onboarding", difficulty="medium", tags=["saas", "activation", "funnel"],
    sheets=[Sheet("weeks", [C("week", TXT, "Week of the sign-up", "Tuần đăng ký"), C("signups", INT, "Sign-ups", "Số đăng ký"), C("created_project", INT, "Created a project", "Đã tạo dự án"), C("invited_team", INT, "Also invited a teammate", "Đã mời thêm đồng đội"), C("active_day_7", INT, "Also active on day 7", "Vẫn hoạt động vào ngày 7")], *note(6, "weeks", "tuần"))],
    build=b933, rows=range(2, 8), **lay("weeks", "week"),
    cols=[ref("weeks", "week", "Week", "Tuần"), col("create_rate", "number", "created project ÷ sign-ups", "đã tạo dự án ÷ số đăng ký", "=weeks!C{r}/weeks!B{r}"), col("invite_rate", "number", "invited ÷ created project", "đã mời ÷ đã tạo dự án", "=weeks!D{r}/weeks!C{r}"),
          col("return_rate", "number", "active on day 7 ÷ invited", "hoạt động ngày 7 ÷ đã mời", "=weeks!E{r}/weeks!D{r}"), col("activation_rate", "number", "active on day 7 ÷ sign-ups", "hoạt động ngày 7 ÷ số đăng ký", "=weeks!E{r}/weeks!B{r}"),
          col("weakest_step", "text", "`Create project`, `Invite team` or `Come back`", "`Create project`, `Invite team` hoặc `Come back`", '=INDEX({"Create project","Invite team","Come back"},MATCH(MIN(B{r}:D{r}),B{r}:D{r},0))')],
    wrong={"share_of_signups": ("Divides every step by the sign-ups: the last step always looks weakest", "Chia mọi bước cho số đăng ký: bước cuối luôn trông yếu nhất", {"C": "=weeks!D{r}/weeks!B{r}", "D": "=weeks!E{r}/weeks!B{r}"}),
           "always_last": ("Names the last step without looking for the smallest rate", "Luôn ghi bước cuối mà không tìm tỷ lệ nhỏ nhất", {"F": '="Come back"'}),
           "average_of_rates": ("Averages the three step rates", "Lấy trung bình ba tỷ lệ từng bước", {"E": "=AVERAGE(B{r}:D{r})"})},
    reference=r933, formats={"B": PCT, "C": PCT, "D": PCT, "E": PCT},
    **ctx(NODARA, "Three teams each own one step of the onboarding. Every week the product meeting asks which of them should act first.", "Ba đội phụ trách ba bước của onboarding. Mỗi tuần, cuộc họp sản phẩm hỏi đội nào cần hành động trước."),
    rules=[("`create_rate`, `invite_rate` and `return_rate` compare each step with the step **before** it.", "`create_rate`, `invite_rate` và `return_rate` so mỗi bước với bước **liền trước**.", "share_of_signups"), ("`activation_rate` compares the last step with the sign-ups.", "`activation_rate` so bước cuối với số đăng ký.", "average_of_rates"),
           ("`weakest_step` names the step with the lowest of the three step rates.", "`weakest_step` ghi tên bước có tỷ lệ thấp nhất trong ba bước.", "always_last")],
    approach_en=["Calculate the three step rates.", "`MATCH(MIN(…), …, 0)` finds the position, `INDEX` turns it into a name."], approach_vi=["Tính ba tỷ lệ theo từng bước.", "`MATCH(MIN(…), …, 0)` tìm vị trí, `INDEX` đổi vị trí thành tên."],
    insight_en="One week lost its users at a different step from the others. What might have changed in the app that week?", insight_vi="Có một tuần mất người dùng ở bước khác hẳn các tuần còn lại. Tuần đó ứng dụng có thể đã thay đổi gì?", required_functions=[])


# ---------------------------------------------------------------- 934 health score
def b934(rng, i):
    rows = []
    for k, a in enumerate(("Lumi Studio", "Bright Dental", "Hoang Gia Foods", "Pixel Forge", "Song Hong Travel", "Vela Bikes")):
        lo, hi = [(75, 98), (15, 40), (50, 70), (60, 95), (10, 35), (45, 75)][k]
        rows.append({"account": a, "usage": rng.randint(lo, hi), "support": rng.randint(lo, hi), "payment": rng.randint(max(lo, 40), 100), "mrr": rng.randint(10, 90) * 100})
    return {"accounts": rows, "weights": [{"usage_w": 0.5, "support_w": 0.3, "payment_w": 0.2}]}


def r934(f):
    d, w = f["accounts"], f["weights"].iloc[0]
    s = [xround(a * w.usage_w + b * w.support_w + c * w.payment_w, 1) for a, b, c in Z(d.usage, d.support, d.payment)]
    lv = ["Healthy" if x >= 70 else "Watch" if x >= 45 else "At risk" for x in s]
    return D(("account", d.account), ("score", s), ("level", lv), ("lowest_area", [("Usage", "Support", "Payment")[r.index(min(r))] for r in (list(x) for x in Z(d.usage, d.support, d.payment))]), ("mrr_at_risk", [m if x == "At risk" else 0 for m, x in Z(d.mrr, lv)]))


X934 = rowwise(
    slug="excel-934-customer-health-score", title="Customer Health Score", title_vi="Điểm sức khỏe khách hàng", difficulty="medium", tags=["saas", "churn", "score"],
    sheets=[Sheet("accounts", [C("account", TXT, "Customer account", "Tài khoản khách hàng"), C("usage", INT, "Usage, 0-100", "Mức sử dụng, 0-100"), C("support", INT, "Support experience, 0-100", "Trải nghiệm hỗ trợ, 0-100"), C("payment", INT, "Payment discipline, 0-100", "Thanh toán đúng hạn, 0-100"), C("mrr", INT, "MRR (thousand VND)", "MRR (nghìn VND)")], *note(6, "accounts", "tài khoản")),
            Sheet("weights", [C("usage_w", NUM, "Weight of usage", "Trọng số mức sử dụng"), C("support_w", NUM, "Weight of support", "Trọng số hỗ trợ"), C("payment_w", NUM, "Weight of payment", "Trọng số thanh toán")], *SET)],
    build=b934, rows=range(2, 8), **lay("accounts", "account"),
    cols=[ref("accounts", "account", "Customer account", "Tài khoản khách hàng"), col("score", "number", "weighted score, 1 decimal", "điểm có trọng số, 1 chữ số", "=ROUND(SUMPRODUCT(accounts!B{r}:D{r},weights!$A$2:$C$2),1)"),
          col("level", "text", "`Healthy`, `Watch` or `At risk`", "`Healthy`, `Watch` hoặc `At risk`", '=IF(B{r}>=70,"Healthy",IF(B{r}>=45,"Watch","At risk"))'),
          col("lowest_area", "text", "`Usage`, `Support` or `Payment`", "`Usage`, `Support` hoặc `Payment`", '=INDEX({"Usage","Support","Payment"},MATCH(MIN(accounts!B{r}:D{r}),accounts!B{r}:D{r},0))'),
          col("mrr_at_risk", "number", "MRR when the level is At risk, otherwise 0", "MRR khi mức là At risk, ngược lại 0", '=IF(C{r}="At risk",accounts!E{r},0)')],
    wrong={"plain_average": ("Gives every area the same weight", "Cho mọi khía cạnh cùng trọng số", {"B": "=ROUND(AVERAGE(accounts!B{r}:D{r}),1)"}),
           "relative_weights": ("The weights move down with the row and become empty", "Trọng số trượt theo dòng và thành ô trống", {"B": "=ROUND(SUMPRODUCT(accounts!B{r}:D{r},weights!A{r}:C{r}),1)"}),
           "level_from_usage": ("Reads the level from the usage alone and ignores the score", "Xếp mức chỉ theo mức sử dụng, bỏ qua điểm tổng", {"C": '=IF(accounts!B{r}>=70,"Healthy",IF(accounts!B{r}>=45,"Watch","At risk"))'})},
    reference=r934, round_inputs=lambda f: [(a * f["weights"].usage_w[0] + b * f["weights"].support_w[0] + c * f["weights"].payment_w[0], 1) for a, b, c in Z(f["accounts"].usage, f["accounts"].support, f["accounts"].payment)], formats={"E": MONEY},
    **ctx(NODARA, "The customer-success team can call two customers a day. One score per account tells them where to start, and the weakest area tells them what to talk about.", "Đội customer success mỗi ngày gọi được hai khách. Một điểm số cho mỗi tài khoản cho biết nên bắt đầu từ đâu, còn khía cạnh yếu nhất cho biết nên nói về chuyện gì."),
    rules=[("`score` = Σ area × its weight, 1 decimal.", "`score` = Σ điểm từng khía cạnh × trọng số, 1 chữ số.", "plain_average"), ("Fix the weights, so that every row uses row 2 of `weights`.", "Cố định trọng số để dòng nào cũng dùng dòng 2 của `weights`.", "relative_weights"),
           ("`level` follows the score: 70 or more → `Healthy`, 45 or more → `Watch`, below → `At risk`. On a tie, `lowest_area` is the first area from left to right.", "`level` xếp theo `score`: từ 70 → `Healthy`, từ 45 → `Watch`, thấp hơn → `At risk`. Khi bằng điểm, `lowest_area` là khía cạnh đứng trước tính từ trái sang.", "level_from_usage")],
    approach_en=["`SUMPRODUCT` multiplies two ranges of the same shape.", "Write the weights with `$`."], approach_vi=["`SUMPRODUCT` nhân hai vùng cùng kích thước.", "Viết vùng trọng số với dấu `$`."],
    insight_en="A score is only useful if low scores really leave more often. How would you check that with the data of last year?", insight_vi="Điểm số chỉ có ích nếu khách điểm thấp thật sự rời đi nhiều hơn. Bạn kiểm tra điều đó bằng dữ liệu năm ngoái thế nào?", required_functions=["SUMPRODUCT", "IF"])


# ---------------------------------------------------------------- 935 rule of 40
def b935(rng, i):
    rows = []
    for k, n in enumerate(("Nodara", "Taskly", "Bluedesk", "Formia", "Kanbo", "Orvi")):
        a = rng.randint(200, 900) * 100
        g = [0.55, 0.12, 0.8, 0.25, 0.05, 0.4][k] + rng.uniform(-0.03, 0.03)
        m = [-0.1, 0.32, -0.6, 0.18, 0.05, -0.35][k]
        r = round(a * (1 + g))
        rows.append({"company": n, "revenue_2024": a, "revenue_2025": r, "operating_result": round(r * m), "cash": rng.randint(150, 900) * 100})
    return {"companies": rows}


def r935(f):
    d = f["companies"]
    P = list(Z(d.revenue_2024, d.revenue_2025, d.operating_result, d.cash))
    s = [xround((b / a - 1 + o / b) * 100, 1) for a, b, o, _ in P]
    run = ["profitable" if o >= 0 else math.floor(c / (-o / 12) + 1e-9) for _, _, o, c in P]
    return D(("company", d.company), ("growth_pct", [xround((b / a - 1) * 100, 1) for a, b, *_ in P]), ("margin_pct", [xround(o / b * 100, 1) for _, b, o, _ in P]), ("rule_of_40", s), ("runway_months", run),
             ("comment", ["Strong" if x >= 40 else "Raise money or cut cost" if r != "profitable" and r < 12 else "Improve" for x, r in Z(s, run)]))


X935 = rowwise(
    slug="excel-935-rule-of-40-runway", title="Rule of 40 and Runway", title_vi="Rule of 40 và runway", difficulty="hard", tags=["saas", "rule-of-40", "runway"],
    sheets=[Sheet("companies", [C("company", TXT, "Company", "Công ty"), C("revenue_2024", INT, "Revenue 2024 (million VND)", "Doanh thu 2024 (triệu VND)"), C("revenue_2025", INT, "Revenue 2025 (million VND)", "Doanh thu 2025 (triệu VND)"), C("operating_result", INT, "Operating result 2025, negative = loss (million VND)", "Kết quả hoạt động 2025, âm = lỗ (triệu VND)"), C("cash", INT, "Cash at the end of 2025 (million VND)", "Tiền mặt cuối 2025 (triệu VND)")], *note(6, "companies", "công ty"))],
    build=b935, rows=range(2, 8), **lay("companies", "company"),
    cols=[ref("companies", "company", "Company", "Công ty"), col("growth_pct", "number", "revenue growth in %, 1 decimal", "tăng trưởng doanh thu theo %, 1 chữ số", "=ROUND((companies!C{r}/companies!B{r}-1)*100,1)"), col("margin_pct", "number", "operating result ÷ revenue 2025 in %, 1 decimal", "kết quả hoạt động ÷ doanh thu 2025 theo %, 1 chữ số", "=ROUND(companies!D{r}/companies!C{r}*100,1)"),
          col("rule_of_40", "number", "growth + margin in %, 1 decimal", "tăng trưởng + biên lợi nhuận theo %, 1 chữ số", "=ROUND((companies!C{r}/companies!B{r}-1+companies!D{r}/companies!C{r})*100,1)"),
          col("runway_months", "text", "full months the cash lasts, or `profitable`", "số tháng trọn vẹn tiền còn đủ dùng, hoặc `profitable`", '=IF(companies!D{r}>=0,"profitable",ROUNDDOWN(companies!E{r}/(-companies!D{r}/12),0))'),
          col("comment", "text", "`Strong`, `Raise money or cut cost` or `Improve`", "`Strong`, `Raise money or cut cost` hoặc `Improve`", '=IF(D{r}>=40,"Strong",IF(ISNUMBER(E{r}),IF(E{r}<12,"Raise money or cut cost","Improve"),"Improve"))')],
    wrong={"yearly_burn": ("Divides the cash by the yearly loss: months become years", "Chia tiền mặt cho mức lỗ cả năm: tháng thành năm", {"E": '=IF(companies!D{r}>=0,"profitable",ROUNDDOWN(companies!E{r}/-companies!D{r},0))'}),
           "text_compared": ("Compares the word `profitable` with 12 without checking for a number first and swaps the two answers", "So chữ `profitable` với 12 mà không kiểm tra kiểu số nên đảo ngược hai câu trả lời", {"F": '=IF(D{r}>=40,"Strong",IF(E{r}<12,"Improve","Raise money or cut cost"))'}),
           "margin_on_old_revenue": ("Divides the result of 2025 by the revenue of 2024", "Chia kết quả 2025 cho doanh thu 2024", {"C": "=ROUND(companies!D{r}/companies!B{r}*100,1)"})},
    reference=r935, round_inputs=lambda f: [((b / a - 1) * 100, 1) for a, b in Z(f["companies"].revenue_2024, f["companies"].revenue_2025)] + [(o / b * 100, 1) for o, b in Z(f["companies"].operating_result, f["companies"].revenue_2025)] + [((b / a - 1 + o / b) * 100, 1) for a, b, o in Z(f["companies"].revenue_2024, f["companies"].revenue_2025, f["companies"].operating_result)],
    **ctx(NODARA, "The board compares Nodara with five competitors (also fictional). Fast growth can excuse a loss, but only while there is money in the bank.", "Ban điều hành so Nodara với năm đối thủ (cũng hư cấu). Tăng trưởng nhanh có thể bù cho việc lỗ, nhưng chỉ khi trong ngân hàng còn tiền."),
    rules=[("`growth_pct` and `margin_pct` with 1 decimal. The margin uses the revenue of 2025. `rule_of_40` adds the **unrounded** rates and is rounded at the end.", "`growth_pct` và `margin_pct` lấy 1 chữ số. Biên lợi nhuận dùng doanh thu 2025. `rule_of_40` cộng hai tỷ lệ **chưa làm tròn** rồi mới làm tròn.", "margin_on_old_revenue"),
           ("`runway_months` = cash / monthly loss, rounded **down** to full months. Write `profitable` when the result is not negative.", "`runway_months` = tiền mặt / mức lỗ mỗi tháng, làm tròn **xuống** thành số tháng trọn vẹn. Ghi `profitable` khi kết quả không âm.", "yearly_burn"),
           ("`comment`: rule of 40 at least 40 → `Strong`; otherwise a runway below 12 months → `Raise money or cut cost`; otherwise `Improve`.", "`comment`: rule of 40 từ 40 trở lên → `Strong`; nếu không, runway dưới 12 tháng → `Raise money or cut cost`; còn lại `Improve`.", "text_compared")],
    approach_en=["The monthly loss is −result / 12.", "In Excel, text is larger than any number. Use `ISNUMBER` before you compare."], approach_vi=["Mức lỗ mỗi tháng là −kết quả / 12.", "Trong Excel, chữ luôn lớn hơn mọi con số. Dùng `ISNUMBER` trước khi so sánh."],
    insight_en="Two companies have a similar score, one through growth and one through profit. Which one would you rather work for in a year with little investment money?", insight_vi="Hai công ty có điểm gần nhau, một nhờ tăng trưởng, một nhờ lợi nhuận. Trong một năm khó gọi vốn, bạn muốn làm ở công ty nào hơn?", required_functions=["IF", "ROUND", "ROUNDDOWN"])


# ---------------------------------------------------------------- 936 overbooking
def b936(rng, i):
    rows = []
    for k, n in enumerate(("Cardiology", "Dermatology", "Eye clinic", "Orthopedics", "Pediatrics", "ENT")):
        rows.append({"clinic": n, "slots": rng.randint(18, 60), "booked_90d": rng.randint(900, 3000), "missed_90d": 0, "fee": rng.randint(15, 50) * 10})
        rows[-1]["missed_90d"] = round(rows[-1]["booked_90d"] * [0.06, 0.24, 0.16, 0.12, 0.03, 0.19][k] * rng.uniform(0.9, 1.1))
    return {"clinics": rows}


def r936(f):
    d = f["clinics"]
    q = [m / b for m, b in Z(d.missed_90d, d.booked_90d)]
    e = [math.floor(s / (1 - x) + 1e-9) - s for s, x in Z(d.slots, q)]
    return D(("clinic", d.clinic), ("no_show_rate", [xround(x, 4) for x in q]), ("empty_slots", [xround(s * x, 1) for s, x in Z(d.slots, q)]), ("extra_bookings", e), ("expected_patients", [xround((s + k) * (1 - x), 1) for s, k, x in Z(d.slots, e, q)]), ("fees_recovered", [xround(k * (1 - x) * p, 0) for k, x, p in Z(e, q, d.fee)]))


X936 = rowwise(
    slug="excel-936-overbooking-plan", title="How Many Extra Appointments?", title_vi="Nên nhận thêm bao nhiêu lịch hẹn?", difficulty="medium", tags=["healthcare", "no-show", "capacity"],
    sheets=[Sheet("clinics", [C("clinic", TXT, "Clinic", "Phòng khám"), C("slots", INT, "Slots per day", "Số khung giờ mỗi ngày"), C("booked_90d", INT, "Appointments in the last 90 days (without cancelled)", "Số lịch hẹn 90 ngày qua (không tính lịch đã hủy)"), C("missed_90d", INT, "Patients who did not come", "Số bệnh nhân không đến"), C("fee", INT, "Fee per visit (thousand VND)", "Phí mỗi lượt khám (nghìn VND)")], *note(6, "clinics", "phòng khám"))],
    build=b936, rows=range(2, 8), **lay("clinics", "clinic"),
    cols=[ref("clinics", "clinic", "Clinic", "Phòng khám"), col("no_show_rate", "number", "missed ÷ appointments, 4 decimals", "số lượt vắng ÷ số lịch hẹn, 4 chữ số", "=ROUND(clinics!D{r}/clinics!C{r},4)"), col("empty_slots", "number", "empty slots per day without overbooking, 1 decimal", "số khung giờ trống mỗi ngày nếu không nhận dư, 1 chữ số", "=ROUND(clinics!B{r}*clinics!D{r}/clinics!C{r},1)"),
          col("extra_bookings", "number", "extra bookings per day, whole number", "số lịch nhận thêm mỗi ngày, số nguyên", "=ROUNDDOWN(clinics!B{r}/(1-clinics!D{r}/clinics!C{r}),0)-clinics!B{r}"),
          col("expected_patients", "number", "patients expected per day, 1 decimal", "số bệnh nhân dự kiến mỗi ngày, 1 chữ số", "=ROUND((clinics!B{r}+D{r})*(1-clinics!D{r}/clinics!C{r}),1)"),
          col("fees_recovered", "number", "extra fees per day, 0 decimals", "phí thu thêm mỗi ngày, 0 chữ số", "=ROUND(D{r}*(1-clinics!D{r}/clinics!C{r})*clinics!E{r},0)")],
    wrong={"rounded_up": ("Rounds up, so more patients than slots are expected", "Làm tròn lên nên số bệnh nhân dự kiến vượt số khung giờ", {"D": "=ROUNDUP(clinics!B{r}/(1-clinics!D{r}/clinics!C{r}),0)-clinics!B{r}"}),
           "everyone_comes": ("Expects every extra patient to come", "Cho rằng bệnh nhân nhận thêm nào cũng đến", {"F": "=ROUND(D{r}*clinics!E{r},0)"}),
           "just_the_empty": ("Books only the number of empty slots: the extra patients also stay away sometimes", "Chỉ nhận thêm đúng số khung trống: nhóm nhận thêm cũng có người vắng", {"D": "=ROUNDDOWN(clinics!B{r}*clinics!D{r}/clinics!C{r},0)"})},
    reference=r936, round_inputs=lambda f: [(m / b, 4) for m, b in Z(f["clinics"].missed_90d, f["clinics"].booked_90d)] + [(s * m / b, 1) for s, m, b in Z(f["clinics"].slots, f["clinics"].missed_90d, f["clinics"].booked_90d)], formats={"B": PCT, "F": MONEY},
    **ctx(LAMG, "Reminders are already sent, and some patients still do not come. The clinics want to accept a few more bookings without filling the corridor.", "Đã gửi tin nhắn nhắc hẹn mà vẫn có bệnh nhân không đến. Các phòng khám muốn nhận thêm một ít lịch mà không làm hành lang chật kín."),
    rules=[("`extra_bookings`: bookings = slots / (1 − no-show rate), rounded **down**, minus the slots. The expected number of patients must not be above the slots.", "`extra_bookings`: số lịch nhận = số khung giờ / (1 − no-show rate), làm tròn **xuống**, trừ đi số khung giờ. Số bệnh nhân dự kiến không được vượt số khung giờ.", "rounded_up"),
           ("Extra patients miss appointments as often as the others, so do not simply add the empty slots.", "Bệnh nhân nhận thêm cũng vắng hẹn như những người khác, nên đừng chỉ cộng đúng số khung trống.", "just_the_empty"), ("`fees_recovered` = extra bookings × (1 − no-show rate) × fee.", "`fees_recovered` = số lịch nhận thêm × (1 − no-show rate) × phí.", "everyone_comes")],
    approach_en=["Use the unrounded rate `D/C` in every formula.", "Divide by the show-up rate, like the yield in production."], approach_vi=["Dùng tỷ lệ chưa làm tròn `D/C` trong mọi công thức.", "Chia cho tỷ lệ có đến khám, giống cách tính yield trong sản xuất."],
    insight_en="On average the plan fits exactly. What happens on the days when everybody comes?", insight_vi="Tính trung bình thì kế hoạch vừa khít. Vào những ngày ai cũng đến thì sao?", required_functions=["ROUND", "ROUNDDOWN"])


# ---------------------------------------------------------------- 937 beds
def b937(rng, i):
    rows = []
    for k, n in enumerate(("ICU", "Internal", "Maternity", "Orthopedics", "Pediatrics", "Surgery")):
        alos = [4.5, 6.2, 2.4, 7.1, 3.3, 5.4][k] + rng.randint(-4, 4) / 10
        adm = rng.randint(*[(40, 70), (150, 240), (120, 200), (60, 110), (90, 150), (110, 180)][k])
        need = adm * alos / 30 / 0.85
        rows.append({"ward": n, "admissions": adm, "alos_days": round(alos, 1), "beds": max(3, round(need * [0.85, 0.95, 1.5, 1.05, 1.3, 0.9][k])), "alos_target": round(alos - [0, 0.8, 0.2, 1.0, 0.3, 0.7][k], 1)})
    return {"wards": rows, "settings": [{"days": 30, "target_occupancy": rng.choice([0.85, 0.88, 0.8])}]}


def r937(f):
    d, s = f["wards"], f["settings"].iloc[0]
    up = lambda x: math.ceil(x - 1e-9)  # noqa: E731
    need = [up(a * l / s.days / s.target_occupancy) for a, l in Z(d.admissions, d.alos_days)]
    t = [up(a * l / s.days / s.target_occupancy) for a, l in Z(d.admissions, d.alos_target)]
    return D(("ward", d.ward), ("occupancy", [xround(a * l / (b * s.days), 4) for a, l, b in Z(d.admissions, d.alos_days, d.beds)]), ("beds_needed", need), ("gap", [b - n for b, n in Z(d.beds, need)]), ("beds_with_target", t),
             ("plan", ["Enough beds" if b >= n else "Shorten the stay" if b >= x else "Add beds" for b, n, x in Z(d.beds, need, t)]))


X937 = rowwise(
    slug="excel-937-bed-planning", title="Add Beds or Shorten the Stay?", title_vi="Thêm giường hay rút ngắn ngày nằm viện?", difficulty="hard", tags=["healthcare", "beds", "capacity"],
    sheets=[Sheet("wards", [C("ward", TXT, "Ward", "Khoa"), C("admissions", INT, "Admissions per month", "Số ca nhập viện mỗi tháng"), C("alos_days", NUM, "Average length of stay in days", "Số ngày nằm viện trung bình"), C("beds", INT, "Beds today", "Số giường hiện có"), C("alos_target", NUM, "Length of stay that the doctors consider possible and safe", "Số ngày nằm viện mà bác sĩ đánh giá là khả thi và an toàn")], *note(6, "wards", "khoa")),
            Sheet("settings", [C("days", INT, "Days in the month", "Số ngày trong tháng"), C("target_occupancy", NUM, "Highest occupancy we plan with", "Công suất giường tối đa khi lập kế hoạch")], *SET)],
    build=b937, rows=range(2, 8), **lay("wards", "ward"),
    cols=[ref("wards", "ward", "Ward", "Khoa"), col("occupancy", "number", "patient days ÷ available bed days, 4 decimals", "số ngày nằm viện ÷ số ngày giường có sẵn, 4 chữ số", "=ROUND(wards!B{r}*wards!C{r}/(wards!D{r}*settings!$A$2),4)"), col("beds_needed", "number", "beds at the target occupancy, whole number", "số giường cần ở mức công suất mục tiêu, số nguyên", "=ROUNDUP(ROUND(wards!B{r}*wards!C{r}/settings!$A$2/settings!$B$2,6),0)"),
          col("gap", "number", "beds today − beds needed", "số giường hiện có − số giường cần", "=wards!D{r}-C{r}"), col("beds_with_target", "number", "beds needed with the shorter stay", "số giường cần khi rút ngắn ngày nằm viện", "=ROUNDUP(ROUND(wards!B{r}*wards!E{r}/settings!$A$2/settings!$B$2,6),0)"),
          col("plan", "text", "`Enough beds`, `Shorten the stay` or `Add beds`", "`Enough beds`, `Shorten the stay` hoặc `Add beds`", '=IF(D{r}>=0,"Enough beds",IF(wards!D{r}>=E{r},"Shorten the stay","Add beds"))')],
    wrong={"full_beds": ("Plans with every bed occupied every night", "Lập kế hoạch với mọi giường đều kín mỗi đêm", {"C": "=ROUNDUP(ROUND(wards!B{r}*wards!C{r}/settings!$A$2,6),0)"}),
           "rounded_normally": ("Rounds to the nearest bed: some wards are one bed short", "Làm tròn thông thường: có khoa thiếu một giường", {"C": "=ROUND(wards!B{r}*wards!C{r}/settings!$A$2/settings!$B$2,0)"}),
           "always_build": ("Adds beds everywhere without checking the shorter stay", "Thêm giường ở mọi nơi mà không xét phương án rút ngắn ngày nằm viện", {"F": '=IF(D{r}>=0,"Enough beds","Add beds")'})},
    reference=r937, round_inputs=lambda f: [(a * l / (b * f["settings"].days[0]), 4) for a, l, b in Z(f["wards"].admissions, f["wards"].alos_days, f["wards"].beds)], formats={"B": PCT},
    **ctx(LAMG, "Management has money for a few more beds. In some wards the beds would also be enough if patients did not wait for papers and could leave earlier.", "Ban quản lý có kinh phí cho vài giường nữa. Ở một số khoa, số giường cũng sẽ đủ nếu bệnh nhân không phải chờ giấy tờ và được về sớm hơn."),
    rules=[("`beds_needed` = admissions × length of stay / days / target occupancy, rounded **up**.", "`beds_needed` = số ca nhập viện × số ngày nằm viện / số ngày trong tháng / công suất mục tiêu, làm tròn **lên**.", "full_beds"), ("Half a patient still needs a whole bed.", "Nửa bệnh nhân vẫn cần trọn một giường.", "rounded_normally"),
           ("`plan`: gap of 0 or more → `Enough beds`; enough with `alos_target` → `Shorten the stay`; otherwise `Add beds`.", "`plan`: gap từ 0 trở lên → `Enough beds`; đủ khi dùng `alos_target` → `Shorten the stay`; còn lại `Add beds`.", "always_build")],
    approach_en=["Admissions × length of stay gives the patient days.", "Divide by the days to get patients per night, then by the target occupancy.", "Fix both settings with `$`."], approach_vi=["Số ca nhập viện × số ngày nằm viện cho tổng số ngày giường.", "Chia cho số ngày để ra số bệnh nhân mỗi đêm, rồi chia cho công suất mục tiêu.", "Cố định cả hai ô cài đặt bằng `$`."],
    insight_en="A ward could manage with a stay that is one day shorter. Whom do you have to ask before you put that into a plan?", insight_vi="Một khoa sẽ đủ giường nếu rút ngắn được một ngày nằm viện. Bạn phải hỏi ai trước khi đưa điều đó vào kế hoạch?", required_functions=["ROUNDUP", "IF"])


# ---------------------------------------------------------------- 938 infections: observed against expected
def b938(rng, i):
    rows = []
    for k, n in enumerate(("ICU", "Internal", "Maternity", "Surgery", "Urology", "Neurology")):
        days = rng.randint(*[(2200, 3200), (3500, 5200), (150, 400), (2600, 3800), (300, 600), (1800, 2600)][k])
        rate = [4.0, 1.5, 1.0, 2.0, 2.0, 1.8][k]
        rows.append({"ward": n, "patient_days": days, "infections": round(days * rate / 1000 * [0.9, 1.6, 0, 1.0, 2.2, 0.5][k]), "benchmark": rate})
    return {"wards": rows}


def r938(f):
    d = f["wards"]
    P = list(Z(d.patient_days, d.infections, d.benchmark))
    e = [xround(p * b / 1000, 1) for p, _, b in P]
    ra = [xround(n / (p * b / 1000), 2) for p, n, b in P]
    return D(("ward", d.ward), ("rate_per_1000", [xround(n / p * 1000, 2) for p, n, _ in P]), ("expected", e), ("ratio", ra), ("avoidable", [xround(max(0, n - p * b / 1000), 1) for p, n, b in P]),
             ("reading", ["Too few cases" if x < 3 else "Investigate" if y > 1.25 else "Learn from this ward" if y < 0.75 else "As expected" for x, y in Z(e, ra)]))


X938 = rowwise(
    slug="excel-938-infection-benchmark", title="Infections against the Benchmark", title_vi="Nhiễm khuẩn so với mức tham chiếu", difficulty="medium", tags=["healthcare", "infection-rate", "benchmark"],
    sheets=[Sheet("wards", [C("ward", TXT, "Ward", "Khoa"), C("patient_days", INT, "Patient days in the year", "Số ngày điều trị trong năm"), C("infections", INT, "Hospital-acquired infections", "Số ca nhiễm khuẩn bệnh viện"), C("benchmark", NUM, "Usual infections per 1,000 patient days in wards of this type", "Số ca thông thường trên 1.000 ngày điều trị ở loại khoa này")], *note(6, "wards", "khoa"))],
    build=b938, rows=range(2, 8), **lay("wards", "ward"),
    cols=[ref("wards", "ward", "Ward", "Khoa"), col("rate_per_1000", "number", "infections per 1,000 patient days, 2 decimals", "số ca trên 1.000 ngày điều trị, 2 chữ số", "=ROUND(wards!C{r}/wards!B{r}*1000,2)"), col("expected", "number", "expected infections, 1 decimal", "số ca dự kiến, 1 chữ số", "=ROUND(wards!B{r}*wards!D{r}/1000,1)"),
          col("ratio", "number", "observed ÷ expected (unrounded), 2 decimals", "thực tế ÷ dự kiến (chưa làm tròn), 2 chữ số", "=ROUND(wards!C{r}/(wards!B{r}*wards!D{r}/1000),2)"), col("avoidable", "number", "infections above the expected number, not below 0, 1 decimal", "số ca vượt mức dự kiến, không âm, 1 chữ số", "=ROUND(MAX(0,wards!C{r}-wards!B{r}*wards!D{r}/1000),1)"),
          col("reading", "text", "`Too few cases`, `Investigate`, `Learn from this ward` or `As expected`", "`Too few cases`, `Investigate`, `Learn from this ward` hoặc `As expected`", '=IF(C{r}<3,"Too few cases",IF(D{r}>1.25,"Investigate",IF(D{r}<0.75,"Learn from this ward","As expected")))')],
    wrong={"no_minimum": ("Judges wards with one expected case: chance decides", "Đánh giá cả khoa chỉ có một ca dự kiến: may rủi quyết định", {"F": '=IF(D{r}>1.25,"Investigate",IF(D{r}<0.75,"Learn from this ward","As expected"))'}),
           "negative_avoidable": ("Shows negative avoidable infections for good wards", "Khoa làm tốt lại có số ca tránh được âm", {"E": "=ROUND(wards!C{r}-wards!B{r}*wards!D{r}/1000,1)"}),
           "per_hundred": ("Calculates a rate per 100 days", "Tính tỷ lệ trên 100 ngày", {"B": "=ROUND(wards!C{r}/wards!B{r}*100,2)"})},
    reference=r938, round_inputs=lambda f: [(n / p * 1000, 2) for p, n in Z(f["wards"].patient_days, f["wards"].infections)] + [(p * b / 1000, 1) for p, b in Z(f["wards"].patient_days, f["wards"].benchmark)] + [(n / (p * b / 1000), 2) for p, n, b in Z(f["wards"].patient_days, f["wards"].infections, f["wards"].benchmark)] + [(max(0, n - p * b / 1000), 1) for p, n, b in Z(f["wards"].patient_days, f["wards"].infections, f["wards"].benchmark)],
    **ctx(LAMG, "The hygiene team can visit two wards this month. Raw numbers always point to the intensive care unit, so compare each ward with others of the same type.", "Tổ kiểm soát nhiễm khuẩn tháng này đi được hai khoa. Con số thô lúc nào cũng chỉ vào khoa hồi sức, nên hãy so mỗi khoa với các khoa cùng loại."),
    rules=[("`rate_per_1000` = infections / patient days × 1,000.", "`rate_per_1000` = số ca / số ngày điều trị × 1.000.", "per_hundred"), ("`avoidable` = observed − expected, but never below 0.", "`avoidable` = thực tế − dự kiến, nhưng không nhỏ hơn 0.", "negative_avoidable"),
           ("`reading`: fewer than 3 expected cases (rounded value) → `Too few cases`; ratio above 1.25 → `Investigate`; below 0.75 → `Learn from this ward`; otherwise `As expected`.", "`reading`: dưới 3 ca dự kiến (giá trị đã làm tròn) → `Too few cases`; tỷ số trên 1.25 → `Investigate`; dưới 0.75 → `Learn from this ward`; còn lại `As expected`.", "no_minimum")],
    approach_en=["Expected = patient days × benchmark / 1,000.", "Check the small wards before the ratio."], approach_vi=["Số ca dự kiến = số ngày điều trị × mức tham chiếu / 1.000.", "Kiểm tra khoa có ít ca trước khi xét tỷ số."],
    insight_en="The ward with the highest rate is not the one to visit first. How do you explain this to the management in one sentence?", insight_vi="Khoa có tỷ lệ cao nhất lại không phải khoa cần đến trước. Bạn giải thích điều này với ban quản lý bằng một câu thế nào?", required_functions=["ROUND", "IF"])


# ---------------------------------------------------------------- 939 who pays the bill
def b939(rng, i):
    cover = {"Public fund": 0.8, "Alpha Care": 0.7, "Beta Life": 0.9}
    rows = []
    for k, n in enumerate(("BL-101", "BL-102", "BL-103", "BL-104", "BL-105", "BL-106")):
        ch = rng.randint(20, 260) * 100
        rows.append({"bill": n, "insurer": ("Public fund", "Alpha Care", "Beta Life", "Public fund", "None", "Alpha Care")[k], "charge": ch, "tariff": round(ch * [0.8, 1.15, 0.9, 1.0, 1.1, 0.7][k] / 100) * 100, "cost": round(ch * [0.9, 0.7, 0.75, 0.8, 0.7, 0.6][k])})
    if i:
        rng.shuffle(rows)
    return {"bills": rows, "insurers": [{"insurer": n, "coverage": c} for n, c in cover.items()]}


def r939(f):
    d = f["bills"]
    cv = dict(Z(f["insurers"].insurer, f["insurers"].coverage))
    ap = [min(c, t) if n in cv else c for n, c, t in Z(d.insurer, d.charge, d.tariff)]
    ins = [xround(a * cv.get(n, 0), 0) for a, n in Z(ap, d.insurer)]
    return D(("bill", d.bill), ("approved", ap), ("insurer_pays", ins), ("patient_pays", [a - x for a, x in Z(ap, ins)]), ("written_off", [c - a for c, a in Z(d.charge, ap)]), ("margin", [a - k for a, k in Z(ap, d.cost)]))


X939 = rowwise(
    slug="excel-939-who-pays-the-bill", title="Who Pays the Hospital Bill?", title_vi="Ai trả hóa đơn viện phí?", difficulty="medium", tags=["healthcare", "claims", "lookup"],
    sheets=[Sheet("bills", [C("bill", TXT, "Bill", "Hóa đơn"), C("insurer", TXT, "Insurer, `None` = the patient has no insurance", "Bên bảo hiểm, `None` = bệnh nhân không có bảo hiểm"), C("charge", INT, "Amount charged by the hospital (thousand VND)", "Số tiền bệnh viện tính (nghìn VND)"), C("tariff", INT, "Highest amount an insurer accepts (thousand VND)", "Mức tối đa bên bảo hiểm chấp nhận (nghìn VND)"), C("cost", INT, "Cost of the treatment (thousand VND)", "Chi phí điều trị (nghìn VND)")], *note(6, "bills", "hóa đơn")),
            Sheet("insurers", [C("insurer", TXT, "Insurer", "Bên bảo hiểm"), C("coverage", NUM, "Share the insurer pays (0.8 = 80%)", "Tỷ lệ bên bảo hiểm chi trả (0.8 = 80%)")], *note(3, "insurers", "bên bảo hiểm"))],
    build=b939, rows=range(2, 8), **lay("bills", "bill"),
    cols=[ref("bills", "bill", "Bill", "Hóa đơn"), col("approved", "number", "amount that is accepted", "số tiền được chấp nhận", '=IF(bills!B{r}="None",bills!C{r},MIN(bills!C{r},bills!D{r}))'),
          col("insurer_pays", "number", "approved × coverage, 0 decimals", "số tiền được chấp nhận × tỷ lệ chi trả, 0 chữ số", "=ROUND(B{r}*IFERROR(INDEX(insurers!$B$2:$B$4,MATCH(bills!B{r},insurers!$A$2:$A$4,0)),0),0)"),
          col("patient_pays", "number", "rest of the approved amount", "phần còn lại của số tiền được chấp nhận", "=B{r}-C{r}"), col("written_off", "number", "charge that nobody pays", "phần đã tính nhưng không ai trả", "=bills!C{r}-B{r}"), col("margin", "number", "approved − cost", "số tiền được chấp nhận − chi phí", "=B{r}-bills!E{r}")],
    wrong={"charge_paid": ("Applies the coverage to the full charge and ignores the tariff", "Tính tỷ lệ chi trả trên toàn bộ số tiền, bỏ qua mức tối đa", {"B": "=bills!C{r}"}),
           "margin_on_charge": ("Calculates the margin on money that never arrives", "Tính lợi nhuận trên số tiền không bao giờ thu được", {"F": "=bills!C{r}-bills!E{r}"}),
           "tariff_for_all": ("Uses the tariff even when it is higher than the charge", "Dùng mức tối đa kể cả khi nó cao hơn số tiền đã tính", {"B": '=IF(bills!B{r}="None",bills!C{r},bills!D{r})'})},
    reference=r939, round_inputs=lambda f: [(a * c, 0) for a, c in ((min(x, y), dict(Z(f["insurers"].insurer, f["insurers"].coverage)).get(n, 0)) for n, x, y in Z(f["bills"].insurer, f["bills"].charge, f["bills"].tariff))], formats={c: MONEY for c in "BCDEF"},
    **ctx(LAMG, "A bill of 10 million does not mean 10 million in the bank. Split each bill between the insurer, the patient and the part the hospital has to write off.", "Hóa đơn 10 triệu không có nghĩa là thu được 10 triệu. Hãy chia mỗi hóa đơn cho bên bảo hiểm, bệnh nhân và phần bệnh viện phải tự chịu."),
    rules=[("`approved` = the smaller of `charge` and `tariff`. A patient without insurance (`None`) owes the full charge.", "`approved` = giá trị nhỏ hơn giữa `charge` và `tariff`. Bệnh nhân không có bảo hiểm (`None`) phải trả toàn bộ số tiền.", "tariff_for_all"), ("`insurer_pays` = approved × coverage of the insurer, 0 without insurance.", "`insurer_pays` = approved × tỷ lệ chi trả của bên bảo hiểm, bằng 0 khi không có bảo hiểm.", "charge_paid"),
           ("`margin` uses the approved amount, because the rest is never paid.", "`margin` dùng số tiền được chấp nhận, vì phần còn lại không bao giờ thu được.", "margin_on_charge")],
    approach_en=["`MIN` applies the tariff.", "`INDEX`/`MATCH` or `XLOOKUP` finds the coverage. `IFERROR` handles patients without insurance."], approach_vi=["`MIN` áp mức tối đa.", "`INDEX`/`MATCH` hoặc `XLOOKUP` tìm tỷ lệ chi trả. `IFERROR` xử lý bệnh nhân không có bảo hiểm."],
    insight_en="One bill has a good margin on paper and loses money after the tariff. What would you discuss with the department?", insight_vi="Có hóa đơn nhìn trên giấy thì lãi nhưng áp mức tối đa vào lại lỗ. Bạn sẽ trao đổi gì với khoa điều trị?", required_functions=[])

XL_PROBLEMS_4 = {
    "sas-subscription-revenue": [X932], "sas-activation-usage": [X933], "sas-retention-churn": [X934], "sas-growth-economics": [X935],
    "hlc-patient-access": [X936], "hlc-beds-capacity": [X937], "hlc-quality-safety": [X938], "hlc-claims-revenue": [X939],
}
