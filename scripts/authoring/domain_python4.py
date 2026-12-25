# scripts/authoring/domain_python4.py
"""SaaS & Product (sas) and Healthcare (hlc) courses: pandas problems python-044 … python-059. Companies, patients and data are invented."""

from __future__ import annotations

import pandas as pd
from domain_python import P, T
from domain_python2 import DF, day
from domain_sql3 import R
from domain_sql4 import LAMG, NODARA
from kpi_problems import pick, ri

INT, TXT, DAY, TS, NUM = "INTEGER", "TEXT", "DATE", "TIMESTAMP", "NUMERIC(10,4)"


def f01(rng):
    return float(rng.random())


def mix(rng, rows):
    return [rows[int(i)] for i in rng.permutation(len(rows))]


# ================================================================= SaaS 1: subscription revenue
def m44(rng, t):
    rows = []
    for i in range(ri(rng, 22, 32)):
        n = pick(rng, [1, 1, 3, 12])
        m = ri(rng, 1, 6) if rng.random() < .75 else ri(rng, 1, 6) - 7
        start = pd.Timestamp("2026-01-01") + pd.DateOffset(months=m - 1)
        rows.append((f"INV{i + 1:03d}", start, n, ri(rng, 4, 40) * 60 * n))
    return {"invoices": DF(mix(rng, rows), "invoice_id", "period_start", "months_covered", "amount")}


_44 = """
    def solve(invoices):
        d = invoices.copy()
        months = pd.date_range("2026-01-01", "2026-06-01", freq="MS")
        d["per_month"] = d["amount"] / d["months_covered"]
        rows = []
        for m in months:
            age = (m.year - d["period_start"].dt.year) * 12 + m.month - d["period_start"].dt.month
            running = (age >= 0) & (age < d["months_covered"])
            left = (d["months_covered"] - age - 1).clip(lower=0).where(age >= 0, 0)
            rows.append((m, d.loc[age == 0, "amount"].sum(), d.loc[running, "per_month"].sum(), (d["per_month"] * left).sum()))
        out = pd.DataFrame(rows, columns=["month", "billed", "revenue", "deferred_end"])
        return out.round({"billed": 0, "revenue": 0, "deferred_end": 0})
"""
P44 = P("python-044-billed-or-earned", "sas-subscription-revenue", "Billed Is Not Earned", "Tiền xuất hóa đơn chưa phải doanh thu", "medium", ["saas", "deferred-revenue"], NODARA,
    "In January several customers paid for a whole year and the sales chart shot up. Accounting only recognises one twelfth per month. Build the table that explains the difference.", "Tháng 1 có vài khách trả trước cả năm và biểu đồ bán hàng tăng vọt. Kế toán mỗi tháng chỉ ghi nhận một phần mười hai. Hãy lập bảng giải thích sự khác nhau.",
    [T("invoices", ("invoice_id", TXT, "Invoice", "Hóa đơn"), ("period_start", DAY, "First day of the period paid for, also the billing date", "Ngày đầu của kỳ được trả tiền, cũng là ngày xuất hóa đơn"), ("months_covered", INT, "1, 3 or 12 months", "1, 3 hoặc 12 tháng"), ("amount", INT, "Invoice amount (thousand VND)", "Giá trị hóa đơn (nghìn VND)"))], m44,
    ["One row for each month from January to June 2026.", "`billed` = amount of the invoices that start in this month.", "`revenue` = Σ `amount` / `months_covered` of every invoice that covers this month, including invoices from 2025.", "`deferred_end` = part of all invoices billed so far that belongs to **later** months. All amounts with 0 decimals."],
    ["Mỗi tháng từ 01 đến 06/2026 một dòng.", "`billed` = tổng giá trị hóa đơn bắt đầu trong tháng này.", "`revenue` = Σ `amount` / `months_covered` của mọi hóa đơn có bao gồm tháng này, kể cả hóa đơn từ năm 2025.", "`deferred_end` = phần của các hóa đơn đã xuất đến lúc đó nhưng thuộc về những tháng **sau**. Mọi số tiền lấy 0 chữ số thập phân."],
    [("month", "First day of the month", "Ngày đầu tháng"), ("billed", "Billed in the month", "Số tiền xuất hóa đơn trong tháng"), ("revenue", "Revenue of the month", "Doanh thu của tháng"), ("deferred_end", "Deferred revenue at the end of the month", "Doanh thu chưa thực hiện cuối tháng")],
    "`month`", "`month`", _44,
    [("billed_as_revenue", "Books the whole invoice in the first month", "Ghi toàn bộ hóa đơn vào tháng đầu tiên", R(_44, ('d.loc[running, "per_month"].sum()', 'd.loc[age == 0, "amount"].sum()'))),
     ("old_invoices_lost", "Ignores yearly invoices of 2025 that still run", "Bỏ quên hóa đơn năm của 2025 vẫn còn hiệu lực", R(_44, ("d = invoices.copy()", 'd = invoices[invoices["period_start"] >= "2026-01-01"].copy()')))],
    ["Count the months between the start of the invoice and the month of the report.", "An invoice is running while this age is from 0 to `months_covered` − 1.", "What is left after this month is deferred."],
    ["Đếm số tháng từ lúc hóa đơn bắt đầu đến tháng báo cáo.", "Hóa đơn còn hiệu lực khi số tháng này nằm từ 0 đến `months_covered` − 1.", "Phần còn lại sau tháng này là doanh thu chưa thực hiện."])


def m45(rng, t):
    rows = []
    for m in range(1, 7):
        for k, lo, hi, p in (("new", 40, 90, 1), ("expansion", 10, 50, .9), ("reactivation", 3, 12, .5), ("contraction", 3, 20, .8), ("churn", 10, 70, 1)):
            if rng.random() < p and not (m == 4 and k in ("contraction", "churn")):
                for _ in range(ri(rng, 1, 3)):
                    rows.append((pd.Timestamp(2026, m, 1), k, ri(rng, lo, hi) * 100))
    return {"movements": DF(mix(rng, rows), "month", "type", "amount"), "opening": DF([(pd.Timestamp("2026-01-01"), ri(rng, 400, 900) * 100)], "month", "mrr")}


_45 = """
    def solve(movements, opening):
        t = movements.pivot_table(index="month", columns="type", values="amount", aggfunc="sum")
        t = t.reindex(columns=["new", "reactivation", "expansion", "contraction", "churn"]).fillna(0).sort_index()
        gain = t["new"] + t["reactivation"] + t["expansion"]
        loss = t["contraction"] + t["churn"]
        closing = opening["mrr"].iloc[0] + (gain - loss).cumsum()
        start = closing - (gain - loss)
        out = pd.DataFrame({"opening_mrr": start, "gained": gain, "lost": loss, "closing_mrr": closing})
        out["growth_pct"] = ((closing / start - 1) * 100).round(1)
        out["quick_ratio"] = (gain / loss.where(loss > 0)).round(2)
        return out.reset_index()
"""
P45 = P("python-045-mrr-bridge-quick-ratio", "sas-subscription-revenue", "MRR Bridge and Quick Ratio", "Cầu MRR và quick ratio", "medium", ["saas", "quick-ratio"], NODARA,
    "The movements of six months are ready. Roll the MRR forward from month to month and show how much was won for every dong that was lost.", "Biến động của sáu tháng đã có sẵn. Hãy cộng dồn MRR từ tháng này sang tháng khác và cho biết mỗi đồng mất đi thì thu về được bao nhiêu.",
    [T("movements", ("month", DAY, "Month", "Tháng"), ("type", TXT, "new, reactivation, expansion, contraction or churn", "new, reactivation, expansion, contraction hoặc churn"), ("amount", INT, "Amount, always positive (thousand VND)", "Số tiền, luôn dương (nghìn VND)")), T("opening", ("month", DAY, "First month", "Tháng đầu tiên"), ("mrr", INT, "MRR at the start of that month (thousand VND)", "MRR đầu tháng đó (nghìn VND)"))], m45,
    ["`gained` = new + reactivation + expansion, `lost` = contraction + churn. A type without rows counts as 0.", "`closing_mrr` = opening + gained − lost, and it is the opening MRR of the next month.", "`growth_pct` = change of the MRR in the month in %, 1 decimal.", "`quick_ratio` = gained / lost, 2 decimals, `NaN` when nothing was lost."],
    ["`gained` = new + reactivation + expansion, `lost` = contraction + churn. Loại không có dòng nào tính là 0.", "`closing_mrr` = đầu kỳ + gained − lost, và trở thành MRR đầu kỳ của tháng sau.", "`growth_pct` = mức thay đổi MRR trong tháng theo %, 1 chữ số.", "`quick_ratio` = gained / lost, 2 chữ số, `NaN` khi không mất gì."],
    [("month", "Month", "Tháng"), ("opening_mrr", "MRR at the start", "MRR đầu tháng"), ("gained", "MRR won", "MRR thu thêm"), ("lost", "MRR lost", "MRR mất đi"), ("closing_mrr", "MRR at the end", "MRR cuối tháng"), ("growth_pct", "Growth in the month", "Tăng trưởng trong tháng"), ("quick_ratio", "Gained / lost", "Thu thêm / mất đi")],
    "`month`", "`month`", _45,
    [("missing_as_nan", "A month without contraction becomes NaN instead of 0", "Tháng không có contraction thành NaN thay vì 0", R(_45, (".fillna(0)", ""))),
     ("only_churn", "Forgets customers who reduced their plan", "Bỏ quên khách hạ gói", R(_45, ('t["contraction"] + t["churn"]', 't["churn"]')))],
    ["`pivot_table` turns the types into columns.", "`cumsum` rolls the balance forward.", "Replace a loss of 0 by NaN before you divide."],
    ["`pivot_table` chuyển các loại biến động thành cột.", "`cumsum` cộng dồn số dư qua các tháng.", "Thay phần mất bằng 0 thành NaN trước khi chia."])


# ================================================================= SaaS 2: activation & usage
def m46(rng, t):
    u, e = [], []
    for i in range(1, ri(rng, 46, 64)):
        size = pick(rng, ["1-10", "1-10", "11-50", "51+"])
        s = pd.Timestamp("2026-06-01 08:00") + pd.Timedelta(minutes=ri(rng, 0, 20 * 1440))
        u.append((i, size, s))
        slow = {"1-10": 3, "11-50": 14, "51+": 40}[size]
        if rng.random() < .75:
            h = slow * (.3 + 1.4 * f01(rng)) * (8 if rng.random() < .15 else 1)
            at = s + pd.Timedelta(minutes=int(h * 60))
            e.append((i, "first_report", at))
            if rng.random() < .5:
                e.append((i, "first_report", at + pd.Timedelta(hours=ri(rng, 1, 60))))
        if rng.random() < .7:
            e.append((i, "login", s + pd.Timedelta(minutes=ri(rng, 1, 30))))
    return {"signups": DF(mix(rng, u), "user_id", "company_size", "signed_up_at"), "events": DF(mix(rng, e), "user_id", "event", "event_at")}


_46 = """
    def solve(signups, events):
        first = events[events["event"] == "first_report"].groupby("user_id")["event_at"].min()
        d = signups.copy()
        d["hours"] = (d["user_id"].map(first) - d["signed_up_at"]).dt.total_seconds() / 3600
        d["day1"] = d["hours"] <= 24
        out = d.groupby("company_size").agg(users=("user_id", "size"), reached=("hours", "count"), median_hours=("hours", "median"), within_24h_pct=("day1", "mean"))
        out["reached_pct"] = (out["reached"] / out["users"] * 100).round(1)
        out["median_hours"] = out["median_hours"].round(1)
        out["within_24h_pct"] = (out["within_24h_pct"] * 100).round(1)
        return out.reset_index()[["company_size", "users", "reached_pct", "median_hours", "within_24h_pct"]].sort_values("company_size")
"""
P46 = P("python-046-time-to-value", "sas-activation-usage", "Time to Value", "Time to value: bao lâu thì thấy giá trị?", "easy", ["saas", "time-to-value"], NODARA,
    "New users understand Nodara when they open their first report. How long does that take, and how many never get there?", "Người dùng mới hiểu được Nodara khi mở báo cáo đầu tiên. Việc đó mất bao lâu, và bao nhiêu người không bao giờ đi tới bước này?",
    [T("signups", ("user_id", INT, "User", "Người dùng"), ("company_size", TXT, "`1-10`, `11-50` or `51+`", "`1-10`, `11-50` hoặc `51+`"), ("signed_up_at", TS, "Sign-up", "Thời điểm đăng ký")), T("events", ("user_id", INT, "User", "Người dùng"), ("event", TXT, "`login` or `first_report`; an event can be logged several times", "`login` hoặc `first_report`; một sự kiện có thể bị ghi nhiều lần"), ("event_at", TS, "Time", "Thời điểm"))], m46,
    ["Time to value = hours from the sign-up to the **earliest** `first_report`.", "`reached_pct` = users with a report / all users × 100, 1 decimal.", "`median_hours` = median over the users who got there, 1 decimal.", "`within_24h_pct` = users with a report within 24 hours / **all** users × 100, 1 decimal."],
    ["Time to value = số giờ từ lúc đăng ký đến `first_report` **sớm nhất**.", "`reached_pct` = số người đã xem báo cáo / tổng số người dùng × 100, 1 chữ số.", "`median_hours` = trung vị của những người đã tới bước này, 1 chữ số.", "`within_24h_pct` = số người xem báo cáo trong 24 giờ / **tất cả** người dùng × 100, 1 chữ số."],
    [("company_size", "Company size", "Quy mô công ty"), ("users", "Sign-ups", "Số đăng ký"), ("reached_pct", "Users who got there", "Tỷ lệ người tới được bước này"), ("median_hours", "Median time to value (hours)", "Trung vị time to value (giờ)"), ("within_24h_pct", "Within one day", "Tỷ lệ trong vòng một ngày")],
    "`company_size`", "`company_size`", _46,
    [("last_event", "Uses the last logged event instead of the first", "Dùng sự kiện ghi sau cùng thay vì đầu tiên", R(_46, ('["event_at"].min()', '["event_at"].max()'))),
     ("only_successful", "Divides by the users who got there: the silent ones disappear", "Chia cho số người đã tới bước này: người im lặng biến mất", R(_46, ("d = signups.copy()", 'd = signups[signups["user_id"].isin(first.index)].copy()')))],
    ["Take the minimum per user before you merge.", "Users without the event get NaN, and `median` skips NaN.", "NaN <= 24 is False, which is what you want here."],
    ["Lấy giá trị nhỏ nhất theo từng người dùng trước khi nối.", "Người không có sự kiện nhận NaN, và `median` bỏ qua NaN.", "NaN <= 24 cho kết quả False, đúng điều bạn cần ở đây."])


def m47(rng, t):
    plans = [(p, f) for p, fs in (("Starter", ["Board"]), ("Team", ["Board", "Calendar", "Reports"]), ("Business", ["Board", "Calendar", "Reports", "Automation"])) for f in fs]
    acc, use = [], []
    prob = {"Board": .95, "Calendar": .55, "Reports": .3, "Automation": .7}
    for i in range(1, ri(rng, 36, 50)):
        p = pick(rng, ["Starter", "Starter", "Team", "Team", "Business"])
        a = f"A{i:03d}"
        acc.append((a, p))
        for q, f in plans:
            if q == p and rng.random() < prob[f]:
                for _ in range(ri(rng, 1, 5)):
                    use.append((a, f, day("2026-06-01", ri(rng, 0, 29)), ri(rng, 1, 12)))
        if p == "Starter" and rng.random() < .35:
            use.append((a, "Reports", day("2026-06-01", ri(rng, 0, 29)), 1))
    return {"accounts": DF(mix(rng, acc), "account", "plan"), "plan_features": DF(mix(rng, plans), "plan", "feature"), "usage": DF(mix(rng, use), "account", "feature", "used_on", "times")}


_47 = """
    def solve(accounts, plan_features, usage):
        eligible = accounts.merge(plan_features, on="plan")
        used = usage.groupby(["account", "feature"], as_index=False).agg(days=("used_on", "nunique"))
        d = eligible.merge(used, on=["account", "feature"], how="left")
        g = d.groupby("feature")
        out = pd.DataFrame({"eligible": g.size(), "adopters": g["days"].count(), "avg_days_used": g["days"].mean().round(2)})
        out["adoption_pct"] = (out["adopters"] / out["eligible"] * 100).round(1)
        out["regular_pct"] = (d["days"].ge(3).groupby(d["feature"]).sum() / out["eligible"] * 100).round(1)
        return out.reset_index()[["feature", "eligible", "adopters", "adoption_pct", "avg_days_used", "regular_pct"]].sort_values(["adoption_pct", "feature"], ascending=[False, True])
"""
P47 = P("python-047-feature-adoption", "sas-activation-usage", "Feature Adoption, Measured Fairly", "Đo feature adoption cho công bằng", "medium", ["saas", "feature-adoption"], NODARA,
    "Automation is used by few customers, so someone wants to remove it. But only the Business plan includes it. Measure each feature among the accounts that are allowed to use it.", "Automation có ít khách dùng nên có người muốn bỏ. Nhưng chỉ gói Business mới có tính năng này. Hãy đo từng tính năng trên những tài khoản được phép dùng nó.",
    [T("accounts", ("account", TXT, "Account", "Tài khoản"), ("plan", TXT, "Plan", "Gói")), T("plan_features", ("plan", TXT, "Plan", "Gói"), ("feature", TXT, "Feature included in the plan", "Tính năng có trong gói")),
     T("usage", ("account", TXT, "Account", "Tài khoản"), ("feature", TXT, "Feature", "Tính năng"), ("used_on", DAY, "Day in June 2026 (a day can appear twice)", "Ngày trong tháng 6/2026 (một ngày có thể xuất hiện hai lần)"), ("times", INT, "Number of uses", "Số lần dùng"))], m47,
    ["`eligible` = accounts whose plan includes the feature. `adopters` = eligible accounts that used it at least once. Trials of a feature outside the plan do not count.", "`adoption_pct` = adopters / eligible × 100, 1 decimal.", "`avg_days_used` = average number of **different days** per adopter, 2 decimals.", "`regular_pct` = accounts with at least 3 different days / eligible × 100, 1 decimal."],
    ["`eligible` = số tài khoản có gói bao gồm tính năng. `adopters` = số tài khoản eligible đã dùng ít nhất một lần. Lượt dùng thử tính năng ngoài gói không được tính.", "`adoption_pct` = adopters / eligible × 100, 1 chữ số.", "`avg_days_used` = số **ngày khác nhau** trung bình của mỗi adopter, 2 chữ số.", "`regular_pct` = số tài khoản dùng từ 3 ngày khác nhau trở lên / eligible × 100, 1 chữ số."],
    [("feature", "Feature", "Tính năng"), ("eligible", "Accounts that can use it", "Số tài khoản được dùng"), ("adopters", "Accounts that did", "Số tài khoản đã dùng"), ("adoption_pct", "Adoption rate", "Tỷ lệ adoption"), ("avg_days_used", "Days per adopter", "Số ngày mỗi adopter"), ("regular_pct", "Regular users", "Tỷ lệ dùng thường xuyên")],
    "`adoption_pct` descending, then `feature`", "`adoption_pct` giảm dần, rồi `feature`", _47,
    [("all_accounts", "Divides by all accounts, also those without the feature", "Chia cho mọi tài khoản, kể cả tài khoản không có tính năng", R(_47, ('out["adoption_pct"] = (out["adopters"] / out["eligible"]', 'out["adoption_pct"] = (out["adopters"] / len(accounts)'))),
     ("trials_counted", "Counts the trials of Starter customers as adoption", "Tính cả lượt dùng thử của khách Starter là adoption", R(_47, ('eligible.merge(used, on=["account", "feature"], how="left")', 'eligible.merge(used, on=["account", "feature"], how="outer")')))],
    ["Merge accounts and plans first. This gives every allowed pair.", "A left join keeps the pairs without usage.", "`count` skips NaN, `size` does not."],
    ["Nối tài khoản với gói trước để có mọi cặp được phép dùng.", "Left join giữ lại những cặp chưa dùng.", "`count` bỏ qua NaN, `size` thì không."])


# ================================================================= SaaS 3: retention & churn
def m48(rng, t):
    rows = []
    for i in range(1, ri(rng, 62, 80)):
        c = ri(rng, 1, 5)
        end = 6
        for m in range(c + 1, 7):
            if rng.random() < ((.3, .15, .08, .05, .05)[m - c - 1]) * (1.4 if c < 3 else .6):
                end = m - 1
                break
        for m in range(c, end + 1):
            if m > c and m < end and rng.random() < .05:
                continue
            rows.append((f"A{i:03d}", pd.Timestamp(2026, m, 1), ri(rng, 3, 30) * 100))
    return {"payments": DF(mix(rng, rows), "account", "month", "amount")}


_48 = """
    def solve(payments):
        d = payments.copy()
        first = d.groupby("account")["month"].transform("min")
        d["month_no"] = (d["month"].dt.year - first.dt.year) * 12 + d["month"].dt.month - first.dt.month
        d["cohort"] = first
        table = d.pivot_table(index="cohort", columns="month_no", values="account", aggfunc="nunique").reindex(columns=range(0, 6)).fillna(0)
        size = table[0]
        last = pd.Timestamp("2026-06-01")
        rows = []
        for c in table.index:
            for k in range(0, (last.year - c.year) * 12 + last.month - c.month + 1):
                rows.append((c, k, int(size[c]), int(table.loc[c, k]), round(table.loc[c, k] / size[c] * 100, 1)))
        return pd.DataFrame(rows, columns=["cohort", "month_no", "cohort_size", "paying", "retention_pct"])
"""
P48 = P("python-048-cohort-retention", "sas-retention-churn", "Cohort Retention Table", "Bảng retention theo cohort", "hard", ["saas", "cohort"], NODARA,
    "Onboarding was rebuilt in March. If it helped, customers who joined from March on should stay longer. Compare the cohorts at the same age.", "Quy trình onboarding được làm lại từ tháng 3. Nếu có tác dụng, khách vào từ tháng 3 trở đi phải ở lại lâu hơn. Hãy so các cohort ở cùng độ tuổi.",
    [T("payments", ("account", TXT, "Account", "Tài khoản"), ("month", DAY, "Month paid, January to June 2026", "Tháng trả tiền, từ 01 đến 06/2026"), ("amount", INT, "Amount (thousand VND)", "Số tiền (nghìn VND)"))], m48,
    ["The cohort of an account is the month of its **first** payment. `month_no` 0 is this month, 1 the next one, and so on.", "`paying` = accounts of the cohort that paid in this month. Someone who skipped a month and came back counts again when paying.", "`retention_pct` = paying / cohort size × 100, 1 decimal.", "Only show months that have already happened (up to June 2026). If a cohort has no payers in such a month, show 0."],
    ["Cohort của một tài khoản là tháng trả tiền **đầu tiên**. `month_no` 0 là tháng đó, 1 là tháng kế tiếp, cứ thế tiếp tục.", "`paying` = số tài khoản của cohort có trả tiền trong tháng này. Ai bỏ một tháng rồi quay lại thì được tính lại khi trả tiền.", "`retention_pct` = paying / cohort_size × 100, 1 chữ số.", "Chỉ hiện những tháng đã diễn ra (đến 06/2026). Tháng đã diễn ra mà cohort không có ai trả tiền thì ghi 0."],
    [("cohort", "Month of the first payment", "Tháng trả tiền đầu tiên"), ("month_no", "Age in months", "Tuổi theo tháng"), ("cohort_size", "Accounts at the start", "Số tài khoản ban đầu"), ("paying", "Accounts that paid", "Số tài khoản trả tiền"), ("retention_pct", "Retention", "Retention")],
    "`cohort`, then `month_no`", "`cohort`, rồi `month_no`", _48,
    [("future_as_zero", "Shows months that have not happened yet as 0%: young cohorts look terrible", "Ghi 0% cho tháng chưa diễn ra: cohort mới trông rất tệ", R(_48, ("(last.year - c.year) * 12 + last.month - c.month + 1", "6"))),
     ("previous_month_base", "Divides by the month before instead of the starting size", "Chia cho tháng liền trước thay vì quy mô ban đầu", R(_48, ("round(table.loc[c, k] / size[c] * 100, 1)", "round(table.loc[c, k] / (table.loc[c, k - 1] if k else size[c]) * 100, 1)")))],
    ["`transform(\"min\")` writes the first month next to each payment.", "The difference in months is the age.", "Decide for each cohort which ages can be observed."],
    ["`transform(\"min\")` ghi tháng đầu tiên cạnh từng lần trả tiền.", "Hiệu số tháng chính là tuổi.", "Xác định mỗi cohort đã quan sát được đến tuổi nào."])


def m49(rng, t):
    acc, w = [], []
    for i in range(1, ri(rng, 14, 19)):
        a = f"A{i:02d}"
        acc.append((a, ri(rng, 10, 120) * 100, day("2026-07-01", ri(rng, 3, 150))))
        base = ri(rng, 10, 60)
        k = pick(rng, [.2, .45, .75, 1, 1.1]) if i > 2 else (.3 if i == 1 else 0)
        for n in range(8):
            v = int(base * (k if n >= 4 else 1) * (.85 + .3 * f01(rng)))
            if v and not (n < 4 and i == 5):
                w.append((a, day("2026-05-04", 7 * n), v))
    return {"accounts": DF(mix(rng, acc), "account", "mrr", "renewal_date"), "weekly_usage": DF(mix(rng, w), "account", "week_start", "actions")}


_49 = """
    def solve(accounts, weekly_usage):
        cut = pd.Timestamp("2026-06-01")
        recent = weekly_usage[weekly_usage["week_start"] >= cut].groupby("account")["actions"].sum()
        before = weekly_usage[weekly_usage["week_start"] < cut].groupby("account")["actions"].sum()
        d = accounts.copy()
        d["before"] = d["account"].map(before).fillna(0)
        d["recent"] = d["account"].map(recent).fillna(0)
        change = d["recent"] / d["before"].where(d["before"] > 0) - 1
        d["change_pct"] = (change * 100).round(1)
        d["days_to_renewal"] = (d["renewal_date"] - pd.Timestamp("2026-06-30")).dt.days
        falling = change <= -0.4
        d["risk"] = np.select([falling & (d["days_to_renewal"] <= 60), falling], ["Call this week", "Watch"], "OK")
        d["mrr_at_risk"] = d["mrr"].where(falling, 0)
        return d.sort_values(["mrr_at_risk", "account"], ascending=[False, True])[["account", "before", "recent", "change_pct", "days_to_renewal", "risk", "mrr_at_risk"]]
"""
P49 = P("python-049-early-churn-signal", "sas-retention-churn", "Who Is Quietly Leaving?", "Ai đang lặng lẽ rời đi?", "medium", ["saas", "churn", "early-warning"], NODARA,
    "Customers rarely complain before they cancel. They simply use the product less. Build the call list for the customer-success team.", "Khách ít khi phàn nàn trước khi hủy. Họ chỉ dùng sản phẩm ít dần. Hãy lập danh sách cần gọi cho đội customer success.",
    [T("accounts", ("account", TXT, "Account", "Tài khoản"), ("mrr", INT, "MRR (thousand VND)", "MRR (nghìn VND)"), ("renewal_date", DAY, "Next renewal", "Ngày gia hạn kế tiếp")), T("weekly_usage", ("account", TXT, "Account", "Tài khoản"), ("week_start", DAY, "Monday, from 2026-05-04 to 2026-06-22; no row when there was no activity", "Thứ Hai đầu tuần, từ 2026-05-04 đến 2026-06-22; không có dòng khi không hoạt động"), ("actions", INT, "Actions in the week", "Số thao tác trong tuần"))], m49,
    ["`before` = actions in the four weeks before 2026-06-01, `recent` = actions in the four weeks from 2026-06-01. No rows means 0.", "`change_pct` = recent / before − 1 in %, 1 decimal, `NaN` when `before` is 0.", "`days_to_renewal` = days from 2026-06-30 to the renewal.", "Usage is falling when the unrounded change is −40% or worse. `risk`: falling and renewal within 60 days → `Call this week`; falling → `Watch`; otherwise `OK`.", "`mrr_at_risk` = MRR of falling accounts, otherwise 0."],
    ["`before` = số thao tác trong bốn tuần trước 2026-06-01, `recent` = số thao tác trong bốn tuần từ 2026-06-01. Không có dòng nào thì tính là 0.", "`change_pct` = recent / before − 1 theo %, 1 chữ số, `NaN` khi `before` bằng 0.", "`days_to_renewal` = số ngày từ 2026-06-30 đến ngày gia hạn.", "Mức dùng bị coi là giảm mạnh khi thay đổi chưa làm tròn từ −40% trở xuống. `risk`: giảm mạnh và còn tối đa 60 ngày đến gia hạn → `Call this week`; giảm mạnh → `Watch`; còn lại `OK`.", "`mrr_at_risk` = MRR của tài khoản giảm mạnh, còn lại bằng 0."],
    [("account", "Account", "Tài khoản"), ("before", "Actions in May", "Số thao tác tháng 5"), ("recent", "Actions in June", "Số thao tác tháng 6"), ("change_pct", "Change", "Mức thay đổi"), ("days_to_renewal", "Days to the renewal", "Số ngày đến gia hạn"), ("risk", "Recommended action", "Hành động đề xuất"), ("mrr_at_risk", "MRR at risk", "MRR có rủi ro")],
    "`mrr_at_risk` descending, then `account`", "`mrr_at_risk` giảm dần, rồi `account`", _49,
    [("silent_forgotten", "An account without any recent activity has no change at all, so it is reported as OK", "Tài khoản không còn hoạt động thì không tính được thay đổi nên bị báo là OK", R(_49, ('d["account"].map(recent).fillna(0)', 'd["account"].map(recent)'))),
     ("renewal_ignored", "Every falling account is urgent: the team cannot call them all", "Tài khoản giảm nào cũng khẩn cấp: đội không gọi xuể", R(_49, ('falling & (d["days_to_renewal"] <= 60)', "falling")))],
    ["Sum both periods per account and map them to the account list.", "Fill missing usage with 0. Silence is the strongest signal.", "`np.select` checks the conditions from top to bottom."],
    ["Cộng hai giai đoạn theo tài khoản rồi map vào danh sách tài khoản.", "Điền 0 cho chỗ không có lượt dùng. Im lặng là tín hiệu mạnh nhất.", "`np.select` kiểm tra điều kiện từ trên xuống."])


# ================================================================= SaaS 4: growth economics
def m50(rng, t):
    rows = []
    for n, c, a, g, ch in (("Ads", 5200, 420, 80, 7), ("Partner", 3100, 700, 65, 2), ("Search", 1800, 380, 80, 3), ("Webinar", 2600, 520, 80, 2.5), ("Events", 10000, 900, 78, 1.8)):
        k = ri(rng, 8, 60)
        rows.append((n, int(k * c * (.8 + .4 * f01(rng))), k, int(a * (.85 + .3 * f01(rng))), g, round(ch * (.7 + .6 * f01(rng)), 1)))
    rows.append(("Podcast", ri(rng, 20, 60) * 1000, 0, None, 80, None))
    return {"channels": DF(mix(rng, rows), "channel", "spend", "new_customers", "arpa", "gross_margin_pct", "monthly_churn_pct")}


_50 = """
    def solve(channels):
        d = channels.copy()
        d["cac"] = d["spend"] / d["new_customers"].where(d["new_customers"] > 0)
        profit = d["arpa"] * d["gross_margin_pct"] / 100
        d["payback_months"] = d["cac"] / profit
        d["ltv"] = profit / (d["monthly_churn_pct"] / 100)
        d["ltv_cac"] = d["ltv"] / d["cac"]
        d["advice"] = np.select([d["cac"].isna(), (d["ltv_cac"] >= 3) & (d["payback_months"] <= 12), d["ltv_cac"] < 1], ["No customers yet", "Invest more", "Stop"], "Improve first")
        d["cac"] = d["cac"].round(0)
        d["ltv"] = d["ltv"].round(0)
        d["payback_months"] = d["payback_months"].round(1)
        d["ltv_cac"] = d["ltv_cac"].round(2)
        return d[["channel", "cac", "payback_months", "ltv", "ltv_cac", "advice"]].sort_values("channel")
"""
P50 = P("python-050-cac-payback-by-channel", "sas-growth-economics", "Which Channel Pays Itself Back?", "Kênh nào tự hoàn vốn?", "easy", ["saas", "cac", "ltv"], NODARA,
    "The growth team has money for one more channel. Compare what a customer costs, how soon the cost comes back and what the customer is worth.", "Đội tăng trưởng có tiền cho thêm một kênh. Hãy so chi phí để có một khách, thời gian thu hồi và giá trị của khách đó.",
    [T("channels", ("channel", TXT, "Channel", "Kênh"), ("spend", INT, "Sales and marketing cost (thousand VND)", "Chi phí sales và marketing (nghìn VND)"), ("new_customers", INT, "New paying customers", "Số khách trả tiền mới"), ("arpa", NUM, "Average MRR per account (thousand VND), empty without customers", "MRR trung bình mỗi tài khoản (nghìn VND), trống khi chưa có khách"), ("gross_margin_pct", INT, "Gross margin in %", "Biên lợi nhuận gộp theo %"), ("monthly_churn_pct", NUM, "Customers lost per month in %, empty without customers", "Tỷ lệ khách rời đi mỗi tháng theo %, trống khi chưa có khách"))], m50,
    ["`cac` = spend / new customers, `NaN` when there are none.", "`payback_months` = CAC / (ARPA × gross margin). `ltv` = ARPA × gross margin / monthly churn. `ltv_cac` = LTV / CAC.", "`advice`: no customers → `No customers yet`; LTV/CAC ≥ 3 **and** payback ≤ 12 months → `Invest more`; LTV/CAC < 1 → `Stop`; otherwise `Improve first`. Use unrounded values.", "Round `cac` and `ltv` to 0 decimals, `payback_months` to 1, `ltv_cac` to 2."],
    ["`cac` = chi phí / số khách mới, `NaN` khi chưa có khách.", "`payback_months` = CAC / (ARPA × biên lợi nhuận gộp). `ltv` = ARPA × biên lợi nhuận gộp / churn tháng. `ltv_cac` = LTV / CAC.", "`advice`: chưa có khách → `No customers yet`; LTV/CAC ≥ 3 **và** payback ≤ 12 tháng → `Invest more`; LTV/CAC < 1 → `Stop`; còn lại `Improve first`. Dùng giá trị chưa làm tròn.", "Làm tròn `cac` và `ltv` 0 chữ số, `payback_months` 1 chữ số, `ltv_cac` 2 chữ số."],
    [("channel", "Channel", "Kênh"), ("cac", "Cost per new customer", "Chi phí cho mỗi khách mới"), ("payback_months", "Months until the cost is back", "Số tháng thu hồi chi phí"), ("ltv", "Lifetime value", "Giá trị vòng đời"), ("ltv_cac", "LTV / CAC", "LTV / CAC"), ("advice", "Advice", "Khuyến nghị")],
    "`channel`", "`channel`", _50,
    [("no_margin", "Uses the whole revenue and forgets hosting and support", "Dùng toàn bộ doanh thu, quên chi phí hosting và hỗ trợ", R(_50, (' * d["gross_margin_pct"] / 100', ""))),
     ("ratio_only", "Looks only at LTV/CAC and ignores how long the cash is tied up", "Chỉ nhìn LTV/CAC, bỏ qua thời gian tiền bị chôn", R(_50, (' & (d["payback_months"] <= 12)', "")), )],
    ["Calculate the monthly gross profit per account once and use it twice.", "The average lifetime is 1 / churn."], ["Tính lợi nhuận gộp mỗi tháng của một tài khoản một lần rồi dùng cho cả hai công thức.", "Thời gian gắn bó trung bình là 1 / churn."])


def m51(rng, t):
    rows = []
    tests = [("Team plan", 129, 159, .05, -.004), ("Business plan", 249, 299, .03, -.011), ("Starter plan", 49, 59, .08, -.012), ("Add-on", 19, 35, .06, -.012)]
    for n, a, b, p, d in tests:
        for v, price, q in (("A", a, p), ("B", b, p + d)):
            m = ri(rng, 6000, 16000)
            rows.append((n, v, price, m, int(m * q * (.96 + .08 * f01(rng)))))
    return {"price_tests": DF(mix(rng, rows), "product", "variant", "price", "visitors", "buyers")}


_51 = """
    def solve(price_tests):
        d = price_tests.copy()
        p = d["buyers"] / d["visitors"]
        d["rpv"] = p * d["price"]
        d["se2"] = d["price"] ** 2 * p * (1 - p) / d["visitors"]
        w = d.pivot(index="product", columns="variant", values=["price", "rpv", "se2"])
        diff = w["rpv"]["B"] - w["rpv"]["A"]
        se = (w["se2"]["A"] + w["se2"]["B"]) ** 0.5
        out = pd.DataFrame({"rpv_a": w["rpv"]["A"], "rpv_b": w["rpv"]["B"], "difference": diff, "low": diff - 1.96 * se, "high": diff + 1.96 * se})
        out["decision"] = np.select([out["low"] > 0, out["high"] < 0], ["Use the new price", "Keep the old price"], "Not clear yet")
        return out.round(3).reset_index().sort_values("product")
"""
P51 = P("python-051-price-test", "sas-growth-economics", "Testing a Higher Price", "Thử nghiệm giá cao hơn", "hard", ["saas", "pricing", "ab-test"], NODARA,
    "Version B shows a higher price. Fewer visitors buy, which is no surprise. The question is whether a visitor brings more money, and whether the difference could be luck.", "Phiên bản B hiển thị giá cao hơn. Ít người mua hơn, chẳng có gì lạ. Câu hỏi là mỗi khách ghé thăm có mang về nhiều tiền hơn không, và chênh lệch đó có thể chỉ do may rủi không.",
    [T("price_tests", ("product", TXT, "Product", "Sản phẩm"), ("variant", TXT, "`A` = old price, `B` = new price", "`A` = giá cũ, `B` = giá mới"), ("price", INT, "Monthly price (thousand VND)", "Giá mỗi tháng (nghìn VND)"), ("visitors", INT, "Visitors", "Số khách ghé thăm"), ("buyers", INT, "Buyers", "Số người mua"))], m51,
    ["Revenue per visitor (`rpv`) = buyers / visitors × price.", "`difference` = rpv of B − rpv of A.", "95% interval: difference ± 1.96 × √(SE²_A + SE²_B) with SE² = price² × p × (1 − p) / visitors and p = buyers / visitors.", "`decision`: `low` above 0 → `Use the new price`; `high` below 0 → `Keep the old price`; otherwise `Not clear yet`. All numbers with 3 decimals."],
    ["Doanh thu trên mỗi khách ghé thăm (`rpv`) = số người mua / số khách ghé thăm × giá.", "`difference` = rpv của B − rpv của A.", "Khoảng tin cậy 95%: difference ± 1,96 × √(SE²_A + SE²_B), với SE² = giá² × p × (1 − p) / visitors và p = buyers / visitors.", "`decision`: `low` trên 0 → `Use the new price`; `high` dưới 0 → `Keep the old price`; còn lại `Not clear yet`. Mọi số lấy 3 chữ số thập phân."],
    [("product", "Product", "Sản phẩm"), ("rpv_a", "Revenue per visitor, old price", "Doanh thu mỗi khách ghé thăm, giá cũ"), ("rpv_b", "Revenue per visitor, new price", "Doanh thu mỗi khách ghé thăm, giá mới"), ("difference", "B − A", "B − A"), ("low", "Lower end of the interval", "Đầu dưới khoảng tin cậy"), ("high", "Upper end of the interval", "Đầu trên khoảng tin cậy"), ("decision", "Decision", "Quyết định")],
    "`product`", "`product`", _51,
    [("winner_by_eye", "Picks the higher number and ignores the uncertainty", "Chọn con số cao hơn, bỏ qua độ bất định", R(_51, ('out["low"] > 0, out["high"] < 0', 'out["difference"] > 0, out["difference"] < 0'))),
     ("conversion_only", "Compares conversion rates, so a higher price can never win", "So conversion rate nên giá cao không bao giờ thắng", R(_51, ('d["rpv"] = p * d["price"]', 'd["rpv"] = p'), ('d["price"] ** 2 * p', "p")))],
    ["Calculate the rate, the revenue per visitor and the squared error per row.", "`pivot` puts A and B next to each other."],
    ["Tính tỷ lệ mua, doanh thu mỗi khách và bình phương sai số cho từng dòng.", "`pivot` đặt A và B cạnh nhau."])


# ================================================================= Healthcare 1: access
def m52(rng, t):
    rows = []
    for i in range(ri(rng, 130, 180)):
        lead = pick(rng, [0, 1, 1, 2, 3, 5, 7, 8, 12, 14, 15, 21, 30, 45])
        rem = "yes" if rng.random() < .5 else "no"
        v = day("2026-06-01", ri(rng, 0, 29))
        p = (.05 + min(lead, 30) * .011) * (.55 if rem == "yes" else 1)
        s = "cancelled" if rng.random() < .1 else "no_show" if rng.random() < p else "done"
        rows.append((i + 1, day(v, -lead), v, rem, s))
    return {"appointments": DF(mix(rng, rows), "appointment_id", "booked_on", "visit_on", "reminder", "status")}


_52 = """
    def solve(appointments):
        d = appointments[appointments["status"] != "cancelled"].copy()
        d["lead"] = (d["visit_on"] - d["booked_on"]).dt.days
        d["lead_group"] = pd.cut(d["lead"], [-1, 1, 7, 14, 1000], labels=["1) 0-1 days", "2) 2-7 days", "3) 8-14 days", "4) over 14 days"]).astype(str)
        d["missed"] = d["status"] == "no_show"
        rate = lambda x: x["missed"].mean() * 100
        out = d.groupby("lead_group").agg(visits=("missed", "size"), no_show_pct=("missed", "mean")).reset_index()
        out["no_show_pct"] = (out["no_show_pct"] * 100).round(1)
        for name, flag in (("with_reminder_pct", "yes"), ("without_reminder_pct", "no")):
            part = d[d["reminder"] == flag].groupby("lead_group")["missed"].mean() * 100
            out[name] = out["lead_group"].map(part).round(1)
        return out.sort_values("lead_group")
"""
_52 = _52.replace('        rate = lambda x: x["missed"].mean() * 100\n', "")
P52 = P("python-052-no-show-lead-time", "hlc-patient-access", "Booked Long Ago, Forgotten Today", "Hẹn từ lâu, hôm nay quên mất", "easy", ["healthcare", "no-show", "cut"], LAMG,
    "The reception believes that patients forget appointments that were booked weeks ago. Check it, and see whether a reminder helps in every group.", "Lễ tân cho rằng bệnh nhân hay quên những lịch hẹn đặt từ nhiều tuần trước. Hãy kiểm tra, và xem tin nhắn nhắc hẹn có hiệu quả ở mọi nhóm không.",
    [T("appointments", ("appointment_id", INT, "Appointment", "Lịch hẹn"), ("booked_on", DAY, "Day of the booking", "Ngày đặt"), ("visit_on", DAY, "Day of the visit", "Ngày khám"), ("reminder", TXT, "`yes` when a reminder was sent", "`yes` khi đã gửi tin nhắc"), ("status", TXT, "`done`, `no_show` or `cancelled`", "`done`, `no_show` hoặc `cancelled`"))], m52,
    ["Leave out cancelled appointments.", "Lead time = days from the booking to the visit. Groups: `1) 0-1 days`, `2) 2-7 days`, `3) 8-14 days`, `4) over 14 days`.", "`no_show_pct` = no-shows / visits × 100, for all visits and separately with and without a reminder. 1 decimal."],
    ["Bỏ các lịch đã hủy.", "Lead time = số ngày từ lúc đặt đến ngày khám. Các nhóm: `1) 0-1 days`, `2) 2-7 days`, `3) 8-14 days`, `4) over 14 days`.", "`no_show_pct` = số lượt vắng / số lượt khám × 100, tính chung và tính riêng cho nhóm có và không có tin nhắc. 1 chữ số."],
    [("lead_group", "Lead time", "Khoảng thời gian đặt trước"), ("visits", "Expected visits", "Số lượt khám dự kiến"), ("no_show_pct", "No-show rate", "No-show rate"), ("with_reminder_pct", "No-show rate with a reminder", "No-show rate khi có tin nhắc"), ("without_reminder_pct", "No-show rate without a reminder", "No-show rate khi không có tin nhắc")],
    "`lead_group`", "`lead_group`", _52,
    [("wrong_edges", "Puts day 7 and day 14 into the next group", "Xếp ngày thứ 7 và 14 sang nhóm sau", R(_52, ("[-1, 1, 7, 14, 1000],", "[0, 2, 7, 14, 1000], right=False,"))),
     ("cancelled_kept", "Counts cancelled appointments as expected visits", "Tính lịch đã hủy là lượt khám dự kiến", R(_52, ('appointments[appointments["status"] != "cancelled"].copy()', "appointments.copy()")))],
    ["`pd.cut` with the edges −1, 1, 7, 14 includes the right edge.", "The mean of True/False is a rate."],
    ["`pd.cut` với các mốc −1, 1, 7, 14 bao gồm mốc bên phải.", "Trung bình của True/False chính là tỷ lệ."])


def m53(rng, t):
    rows = []
    for d in range(ri(rng, 3, 5)):
        for h in range(7, 20):
            a = int({7: 9, 8: 16, 9: 19, 10: 17, 11: 12, 12: 7, 13: 9, 14: 14, 15: 13, 16: 9, 17: 5, 18: 3, 19: 2}[h] * (.75 + .5 * f01(rng)))
            rows.append((day("2026-06-01", d), h, a, 2 if h in (12, 18, 19) else 3))
    return {"hours": DF(mix(rng, rows), "visit_date", "hour", "arrivals", "doctors")}


_53 = """
    def solve(hours):
        d = hours.sort_values(["visit_date", "hour"]).reset_index(drop=True)
        d["capacity"] = d["doctors"] * 4
        waiting, treated = [], []
        queue, today = 0, None
        for row in d.itertuples():
            if row.visit_date != today:
                queue, today = 0, row.visit_date
            seen = min(queue + row.arrivals, row.capacity)
            queue = queue + row.arrivals - seen
            treated.append(seen)
            waiting.append(queue)
        d["treated"] = treated
        d["waiting_end"] = waiting
        d["wait_estimate_min"] = (d["waiting_end"] / d["capacity"] * 60).round(0)
        return d[["visit_date", "hour", "arrivals", "capacity", "treated", "waiting_end", "wait_estimate_min"]]
"""
P53 = P("python-053-queue-by-hour", "hlc-patient-access", "How a Queue Grows during the Morning", "Hàng đợi dài ra thế nào trong buổi sáng", "hard", ["healthcare", "queue", "simulation"], LAMG,
    "Over the whole day the outpatient clinic has enough doctors. Even so, the corridor is full at eleven o'clock. Follow the queue from hour to hour.", "Tính cả ngày thì phòng khám ngoại trú đủ bác sĩ. Vậy mà mười một giờ hành lang vẫn chật kín. Hãy theo dõi hàng đợi qua từng giờ.",
    [T("hours", ("visit_date", DAY, "Date", "Ngày"), ("hour", INT, "Hour, 9 = from 9:00 to 10:00", "Giờ, 9 = từ 9:00 đến 10:00"), ("arrivals", INT, "Patients who arrive", "Số bệnh nhân đến"), ("doctors", INT, "Doctors on duty", "Số bác sĩ trực"))], m53,
    ["A doctor treats 4 patients per hour. `capacity` = doctors × 4.", "`treated` = the smaller of (waiting from the hour before + arrivals) and capacity.", "`waiting_end` = patients still waiting at the end of the hour. Every day starts with an empty queue.", "`wait_estimate_min` = `waiting_end` / `capacity` × 60, 0 decimals: how long the last patient in the queue still waits."],
    ["Mỗi bác sĩ khám 4 bệnh nhân một giờ. `capacity` = số bác sĩ × 4.", "`treated` = số nhỏ hơn giữa (người còn chờ từ giờ trước + người mới đến) và capacity.", "`waiting_end` = số bệnh nhân còn chờ khi hết giờ. Mỗi ngày bắt đầu với hàng đợi trống.", "`wait_estimate_min` = `waiting_end` / `capacity` × 60, 0 chữ số: người cuối hàng còn phải chờ bao lâu."],
    [("visit_date", "Date", "Ngày"), ("hour", "Hour", "Giờ"), ("arrivals", "Arrivals", "Số người đến"), ("capacity", "Patients that can be treated", "Số bệnh nhân có thể khám"), ("treated", "Patients treated", "Số bệnh nhân đã khám"), ("waiting_end", "Still waiting", "Số người còn chờ"), ("wait_estimate_min", "Estimated wait of the last patient", "Thời gian chờ ước tính của người cuối hàng")],
    "`visit_date`, then `hour`", "`visit_date`, rồi `hour`", _53,
    [("no_carry_over", "Looks at each hour alone: the queue of the hour before vanishes", "Xét riêng từng giờ: hàng đợi của giờ trước biến mất", R(_53, ("if row.visit_date != today:", "if True:"))),
     ("free_time_saved", "Lets free capacity of the early morning reduce the later queue", "Để phần rảnh buổi sáng sớm trừ vào hàng đợi về sau", R(_53, ("seen = min(queue + row.arrivals, row.capacity)", "seen = row.capacity"))),
     ("next_day", "Carries the queue into the next morning", "Mang hàng đợi sang sáng hôm sau", R(_53, ("queue, today = 0, row.visit_date", "today = row.visit_date")))],
    ["Sort first, then use a loop: each hour depends on the one before.", "`min` makes sure that nobody is treated twice and that free time cannot be saved.", "Reset the queue when the date changes."],
    ["Sắp xếp trước rồi dùng vòng lặp: giờ sau phụ thuộc giờ trước.", "`min` bảo đảm không khám quá số người đang có, và thời gian rảnh không thể để dành.", "Đưa hàng đợi về 0 khi sang ngày mới."])


# ================================================================= Healthcare 2: beds
def m54(rng, t):
    rows = []
    for w, n in (("Internal", ri(rng, 40, 55)), ("Surgery", ri(rng, 28, 40))):
        for _ in range(n):
            a = day("2026-05-25", ri(rng, 0, 20))
            k = pick(rng, [0, 1, 2, 3, 4, 5, 7, 9, 14])
            rows.append((w, a, day(a, k) if rng.random() < .88 else pd.NaT))
    return {"stays": DF([(i + 1, *r) for i, r in enumerate(mix(rng, rows))], "stay_id", "ward", "admitted_on", "discharged_on"), "wards": DF([("Internal", 30), ("Surgery", 20)], "ward", "beds")}


_54 = """
    def solve(stays, wards):
        rows = []
        for w in wards.itertuples():
            s = stays[stays["ward"] == w.ward]
            for d in pd.date_range("2026-06-01", "2026-06-14"):
                census = ((s["admitted_on"] <= d) & (s["discharged_on"].isna() | (s["discharged_on"] > d))).sum()
                rows.append((w.ward, d, int((s["admitted_on"] == d).sum()), int((s["discharged_on"] == d).sum()), int(census), int(w.beds - census)))
        return pd.DataFrame(rows, columns=["ward", "day", "admissions", "discharges", "census", "free_beds"]).sort_values(["ward", "day"])
"""
P54 = P("python-054-midnight-census", "hlc-beds-capacity", "The Midnight Census", "Midnight census: đếm bệnh nhân lúc nửa đêm", "medium", ["healthcare", "census"], LAMG,
    "Every hospital counts its patients at midnight. The nurses did it by hand. Rebuild the count from the admission data for the first two weeks of June.", "Bệnh viện nào cũng đếm bệnh nhân lúc nửa đêm. Trước đây điều dưỡng đếm bằng tay. Hãy dựng lại con số này từ dữ liệu nhập viện cho hai tuần đầu tháng 6.",
    [T("stays", ("stay_id", INT, "Stay", "Đợt nằm viện"), ("ward", TXT, "Ward", "Khoa"), ("admitted_on", DAY, "Admission", "Ngày nhập viện"), ("discharged_on", DAY, "Discharge, empty = still here", "Ngày xuất viện, trống = còn nằm viện")), T("wards", ("ward", TXT, "Ward", "Khoa"), ("beds", INT, "Beds", "Số giường"))], m54,
    ["One row per ward and day from 2026-06-01 to 2026-06-14, also for days without admissions.", "`census` = patients in the ward at the **end** of the day: admitted on or before this day and not discharged by then. Someone discharged on this day is gone.", "`free_beds` = beds − census. It can be negative when patients lie in extra beds."],
    ["Mỗi khoa và mỗi ngày từ 2026-06-01 đến 2026-06-14 một dòng, kể cả ngày không có ai nhập viện.", "`census` = số bệnh nhân trong khoa vào **cuối** ngày: nhập viện vào hoặc trước ngày này và chưa xuất viện. Người xuất viện trong ngày thì đã rời khoa.", "`free_beds` = số giường − census. Số này có thể âm khi phải kê thêm giường."],
    [("ward", "Ward", "Khoa"), ("day", "Date", "Ngày"), ("admissions", "Admissions", "Số ca nhập viện"), ("discharges", "Discharges", "Số ca xuất viện"), ("census", "Patients at midnight", "Số bệnh nhân lúc nửa đêm"), ("free_beds", "Free beds", "Số giường trống")],
    "`ward`, then `day`", "`ward`, rồi `day`", _54,
    [("discharge_day_counted", "Counts patients who left during the day", "Đếm cả bệnh nhân đã ra viện trong ngày", R(_54, ('s["discharged_on"] > d', 's["discharged_on"] >= d'))),
     ("current_patients_lost", "Loses the patients without a discharge date", "Bỏ mất bệnh nhân chưa có ngày xuất viện", R(_54, ('s["discharged_on"].isna() | (s["discharged_on"] > d)', 's["discharged_on"] > d')))],
    ["Create all days with `pd.date_range`.", "Check your result: census today = census yesterday + admissions − discharges."],
    ["Tạo đủ các ngày bằng `pd.date_range`.", "Kiểm tra kết quả: census hôm nay = census hôm qua + nhập viện − xuất viện."])


def m55(rng, t):
    rows = []
    rs = ["Waiting for papers", "Transport", "Nursing home place", "Family not ready"]
    for i in range(ri(rng, 60, 85)):
        r = day("2026-06-01", ri(rng, 0, 25))
        x = rng.random()
        k = 0 if x < .6 else ri(rng, 1, 3) if x < .85 else ri(rng, 4, 12)
        why = None if k == 0 else rs[2] if k > 5 else pick(rng, rs)
        rows.append((i + 1, pick(rng, ["Internal", "Surgery", "Orthopedics"]), r, day(r, k), why))
    return {"discharges": DF(mix(rng, rows), "stay_id", "ward", "ready_on", "left_on", "reason")}


_55 = """
    def solve(discharges):
        d = discharges.copy()
        d["days"] = (d["left_on"] - d["ready_on"]).dt.days
        late = d[d["days"] > 0]
        out = late.groupby("reason").agg(patients=("stay_id", "size"), blocked_days=("days", "sum"), avg_delay=("days", "mean")).reset_index()
        out["avg_delay"] = out["avg_delay"].round(1)
        out = out.sort_values(["blocked_days", "reason"], ascending=[False, True])
        out["share_pct"] = (out["blocked_days"] / out["blocked_days"].sum() * 100).round(1)
        out["beds_blocked"] = (out["blocked_days"] / 30).round(2)
        return out
"""
P55 = P("python-055-delayed-discharge", "hlc-beds-capacity", "Ready to Go Home, Still in Bed", "Đủ điều kiện về nhà mà vẫn nằm viện", "easy", ["healthcare", "delayed-discharge"], LAMG,
    "New patients wait for a bed while others are healthy enough to go home. Find the reason that blocks the most bed days. It may not be the most frequent one.", "Bệnh nhân mới phải chờ giường, trong khi có người đã đủ khỏe để về nhà. Hãy tìm lý do chiếm nhiều ngày giường nhất. Đó chưa chắc là lý do hay gặp nhất.",
    [T("discharges", ("stay_id", INT, "Stay", "Đợt nằm viện"), ("ward", TXT, "Ward", "Khoa"), ("ready_on", DAY, "Day the doctor allowed the discharge", "Ngày bác sĩ cho phép xuất viện"), ("left_on", DAY, "Day the patient left", "Ngày bệnh nhân rời viện"), ("reason", TXT, "Reason for the delay, empty when there was none", "Lý do chậm trễ, trống khi không chậm"))], m55,
    ["Delay = days from `ready_on` to `left_on`. Use delayed patients only (at least 1 day).", "`avg_delay` = average delay per patient, 1 decimal.", "`share_pct` = share of all blocked days, 1 decimal.", "`beds_blocked` = blocked days / 30, 2 decimals: how many beds were blocked on an average day of June."],
    ["Độ trễ = số ngày từ `ready_on` đến `left_on`. Chỉ xét bệnh nhân bị chậm (ít nhất 1 ngày).", "`avg_delay` = độ trễ trung bình mỗi bệnh nhân, 1 chữ số.", "`share_pct` = tỷ trọng trong tổng số ngày bị chiếm, 1 chữ số.", "`beds_blocked` = số ngày bị chiếm / 30, 2 chữ số: trung bình mỗi ngày trong tháng 6 có bao nhiêu giường bị chiếm."],
    [("reason", "Reason", "Lý do"), ("patients", "Delayed patients", "Số bệnh nhân bị chậm"), ("blocked_days", "Bed days blocked", "Số ngày giường bị chiếm"), ("avg_delay", "Average delay in days", "Độ trễ trung bình (ngày)"), ("share_pct", "Share of the blocked days", "Tỷ trọng số ngày bị chiếm"), ("beds_blocked", "Beds blocked on an average day", "Số giường bị chiếm mỗi ngày")],
    "`blocked_days` descending, then `reason`", "`blocked_days` giảm dần, rồi `reason`", _55,
    [("by_patients", "Ranks by the number of patients, not by the days", "Xếp hạng theo số bệnh nhân thay vì số ngày", R(_55, ('out["blocked_days"] / out["blocked_days"].sum()', 'out["patients"] / out["patients"].sum()'))),
     ("all_patients", "Divides the delay by all patients of the ward", "Chia độ trễ cho mọi bệnh nhân", R(_55, ('out["avg_delay"] = out["avg_delay"].round(1)', 'out["avg_delay"] = (out["blocked_days"] / len(d)).round(1)')))],
    ["Subtract the two dates and keep the rows above 0.", "Sum of the days and number of patients answer different questions."],
    ["Trừ hai ngày rồi giữ các dòng lớn hơn 0.", "Tổng số ngày và số bệnh nhân trả lời hai câu hỏi khác nhau."])


# ================================================================= Healthcare 3: quality
def m56(rng, t):
    ref = [("Low", .01), ("Medium", .04), ("High", .15)]
    rows = []
    for u, w, k in (("Central", (.2, .3, .5), .85), ("North", (.7, .25, .05), 1.7), ("South", (.4, .4, .2), 1), ("Island", (.5, .4, .1), 1)):
        n = ri(rng, 25, 40) if u == "Island" else ri(rng, 300, 420)
        for (g, p), share in zip(ref, w, strict=True):
            m = max(3, int(n * share))
            rows.append((u, g, m, int(round(m * p * k * (.9 + .2 * f01(rng))))))
    return {"results": DF(mix(rng, rows), "hospital", "risk_group", "patients", "deaths"), "reference": DF([(g, p) for g, p in ref], "risk_group", "expected_rate")}


_56 = """
    def solve(results, reference):
        d = results.merge(reference, on="risk_group")
        d["expected"] = d["patients"] * d["expected_rate"]
        out = d.groupby("hospital")[["patients", "deaths", "expected"]].sum()
        ratio = out["deaths"] / out["expected"]
        out["crude_rate_pct"] = (out["deaths"] / out["patients"] * 100).round(2)
        out["oe_ratio"] = ratio.round(2)
        out["reading"] = np.select([out["expected"] < 5, ratio > 1.2, ratio < 0.8], ["Too few cases", "Higher than expected", "Lower than expected"], "As expected")
        out["expected"] = out["expected"].round(2)
        return out.reset_index()[["hospital", "patients", "deaths", "crude_rate_pct", "expected", "oe_ratio", "reading"]].sort_values("hospital")
"""
P56 = P("python-056-risk-adjusted-mortality", "hlc-quality-safety", "The Hospital with the Highest Mortality", "Bệnh viện có tỷ lệ tử vong cao nhất", "hard", ["healthcare", "risk-adjustment"], LAMG,
    "A newspaper prints a ranking by mortality, and the central hospital comes last. It also takes the most severe cases of the region. Compare each hospital with what its own patients would lead you to expect.", "Một tờ báo xếp hạng theo tỷ lệ tử vong và bệnh viện trung tâm đứng cuối. Đây cũng là nơi nhận những ca nặng nhất của vùng. Hãy so mỗi bệnh viện với mức dự kiến theo chính nhóm bệnh nhân của họ.",
    [T("results", ("hospital", TXT, "Hospital", "Bệnh viện"), ("risk_group", TXT, "Risk of the patients at admission: Low, Medium or High", "Mức nguy cơ khi nhập viện: Low, Medium hoặc High"), ("patients", INT, "Patients", "Số bệnh nhân"), ("deaths", INT, "Deaths", "Số ca tử vong")), T("reference", ("risk_group", TXT, "Risk group", "Nhóm nguy cơ"), ("expected_rate", NUM, "Mortality of this group in all hospitals (0.04 = 4%)", "Tỷ lệ tử vong của nhóm này trên mọi bệnh viện (0.04 = 4%)"))], m56,
    ["`crude_rate_pct` = deaths / patients × 100, 2 decimals.", "`expected` = Σ patients × expected rate over the risk groups, 2 decimals.", "`oe_ratio` = observed deaths / expected deaths (unrounded), 2 decimals.", "`reading`: fewer than 5 expected deaths → `Too few cases`; ratio above 1.2 → `Higher than expected`; below 0.8 → `Lower than expected`; otherwise `As expected`."],
    ["`crude_rate_pct` = số ca tử vong / số bệnh nhân × 100, 2 chữ số.", "`expected` = Σ số bệnh nhân × tỷ lệ dự kiến qua các nhóm nguy cơ, 2 chữ số.", "`oe_ratio` = số ca thực tế / số ca dự kiến (chưa làm tròn), 2 chữ số.", "`reading`: dưới 5 ca dự kiến → `Too few cases`; tỷ số trên 1.2 → `Higher than expected`; dưới 0.8 → `Lower than expected`; còn lại `As expected`."],
    [("hospital", "Hospital", "Bệnh viện"), ("patients", "Patients", "Số bệnh nhân"), ("deaths", "Observed deaths", "Số ca tử vong thực tế"), ("crude_rate_pct", "Crude mortality", "Tỷ lệ tử vong thô"), ("expected", "Expected deaths", "Số ca tử vong dự kiến"), ("oe_ratio", "Observed / expected", "Thực tế / dự kiến"), ("reading", "Reading", "Cách đọc")],
    "`hospital`", "`hospital`", _56,
    [("one_rate_for_all", "Expects the same rate for every patient, light or severe", "Dự kiến cùng một tỷ lệ cho mọi bệnh nhân, nhẹ hay nặng", R(_56, ('d["patients"] * d["expected_rate"]', 'd["patients"] * (d["deaths"].sum() / d["patients"].sum())'))),
     ("small_hospital_judged", "Judges a hospital with one or two expected cases", "Đánh giá cả bệnh viện chỉ có một hai ca dự kiến", R(_56, ('[out["expected"] < 5, ratio', '[out["expected"] < 0, ratio')))],
    ["Multiply the patients of each risk group by the reference rate, then add up per hospital.", "Compare the crude rate and the ratio of Central and North."],
    ["Nhân số bệnh nhân của từng nhóm nguy cơ với tỷ lệ tham chiếu rồi cộng theo bệnh viện.", "So tỷ lệ thô và tỷ số của Central với North."])


def m57(rng, t):
    rows = []
    n = 0
    dg = ["Asthma", "Diabetes", "Epilepsy", "Hypertension"]
    ds = [("An Phu", (14, 22, 3, 30)), ("Binh Minh", (9, 12, 7, 18)), ("Cam Ha", (3, 8, 2, 15)), ("Dong Xuan", (6, 4, 6, 11)), ("Ea Lam", (12, 9, 0, 8))]
    for d, cs in ds:
        for g, c in zip(dg, cs, strict=True):
            k = c if c in (0, 2, 3, 4) else max(5, c + ri(rng, -2, 3))
            for _ in range(k):
                n += 1
                p = f"P{n:04d}"
                for _ in range(ri(rng, 1, 3)):
                    rows.append((p, d, g))
    return {"visits": DF(mix(rng, rows), "patient_id", "district", "diagnosis")}


_57 = """
    def solve(visits):
        n = visits.groupby(["district", "diagnosis"])["patient_id"].nunique().reset_index(name="n")
        n["shown"] = np.where(n["n"] < 5, "<5", n["n"].astype(str))
        small = (n["n"] < 5).groupby(n["district"]).sum()
        for district in small[small == 1].index:
            rest = n[(n["district"] == district) & (n["n"] >= 5)].sort_values(["n", "diagnosis"])
            if len(rest):
                n.loc[rest.index[0], "shown"] = "hidden"
        n["district_total"] = n.groupby("district")["n"].transform("sum")
        return n[["district", "diagnosis", "shown", "district_total"]].sort_values(["district", "diagnosis"])
"""
P57 = P("python-057-small-numbers-privacy", "hlc-quality-safety", "A Table That Protects Patients", "Bảng số liệu bảo vệ người bệnh", "medium", ["healthcare", "privacy"], LAMG,
    "The city wants a table of patients by district and diagnosis. In a small district everyone knows who the two epilepsy patients are. And if only one cell is hidden, anyone can calculate it from the total.", "Thành phố cần bảng số bệnh nhân theo phường và chẩn đoán. Ở một phường nhỏ, ai cũng biết hai người bị động kinh là ai. Và nếu chỉ che một ô, bất kỳ ai cũng tính ngược được từ tổng.",
    [T("visits", ("patient_id", TXT, "Patient (pseudonym); a patient can have several visits", "Bệnh nhân (mã giả danh); một người có thể khám nhiều lần"), ("district", TXT, "District", "Phường"), ("diagnosis", TXT, "Diagnosis", "Chẩn đoán"))], m57,
    ["Count **different** patients per district and diagnosis. Pairs without patients have no row.", "`shown` is text: a count below 5 is written as `<5`, other counts as they are.", "If a district has **exactly one** `<5`, also write `hidden` for its smallest other count (tie: `diagnosis` A→Z). Then the first cell cannot be calculated from the total.", "`district_total` = sum of all real counts of the district."],
    ["Đếm số bệnh nhân **khác nhau** theo phường và chẩn đoán. Cặp không có bệnh nhân thì không có dòng.", "`shown` là chữ: số đếm dưới 5 ghi là `<5`, các số khác giữ nguyên.", "Nếu một phường có **đúng một** ô `<5`, ghi thêm `hidden` cho số nhỏ nhất trong các ô còn lại (bằng nhau thì theo `diagnosis` A→Z). Nhờ vậy không thể tính ngược ô đầu từ tổng.", "`district_total` = tổng mọi số đếm thật của phường."],
    [("district", "District", "Phường"), ("diagnosis", "Diagnosis", "Chẩn đoán"), ("shown", "Number to publish, as text", "Con số được công bố, dạng chữ"), ("district_total", "Total of the district", "Tổng của phường")],
    "`district`, then `diagnosis`", "`district`, rồi `diagnosis`", _57,
    [("single_cell_hidden", "Hides only the small cell: total minus the others reveals it", "Chỉ che ô nhỏ: lấy tổng trừ các ô khác là ra", R(_57, ("small[small == 1].index", "[]"))),
     ("visits_counted", "Counts visits, so two patients with three visits each look like six", "Đếm lượt khám nên hai bệnh nhân khám ba lần trông như sáu người", R(_57, ('["patient_id"].nunique()', '["patient_id"].count()')))],
    ["`nunique` counts patients instead of visits.", "Count the small cells per district.", "Sort the remaining cells and hide the first one."],
    ["`nunique` đếm bệnh nhân thay vì lượt khám.", "Đếm số ô nhỏ của từng phường.", "Sắp xếp các ô còn lại rồi che ô đầu tiên."])


# ================================================================= Healthcare 4: claims
def m58(rng, t):
    rows = []
    for m in range(1, 9):
        r = ri(rng, 80, 130) * 100
        rows.append((pd.Timestamp(2026, m, 1), r, r * (11 + m) // 10 + ri(rng, 0, 30) * 100, int(r * (.7 + .25 * f01(rng)))))
    return {"months": DF(mix(rng, rows), "month", "net_revenue", "receivables_end", "cash_collected")}


_58 = """
    def solve(months):
        d = months.sort_values("month").reset_index(drop=True)
        days = d["month"].dt.days_in_month
        per_day = d["net_revenue"].rolling(3).sum() / days.rolling(3).sum()
        d["days_in_ar"] = (d["receivables_end"] / per_day).round(1)
        d["collection_pct"] = (d["cash_collected"].cumsum() / d["net_revenue"].cumsum() * 100).round(1)
        raw = d["receivables_end"] / per_day
        d["trend"] = np.select([raw.diff().isna(), raw.diff() > 0], ["", "slower"], "faster")
        return d[["month", "days_in_ar", "collection_pct", "trend"]]
"""
P58 = P("python-058-days-in-ar", "hlc-claims-revenue", "How Many Days until the Money Arrives?", "Bao nhiêu ngày thì tiền về?", "medium", ["healthcare", "receivables", "rolling"], LAMG,
    "The hospital earns more every month, yet the bank account stays flat. Calculate how many days of revenue are still waiting to be paid.", "Doanh thu bệnh viện tăng mỗi tháng mà tài khoản ngân hàng vẫn giậm chân tại chỗ. Hãy tính xem còn bao nhiêu ngày doanh thu đang chờ được thanh toán.",
    [T("months", ("month", DAY, "Month (rows are not sorted)", "Tháng (dòng chưa sắp xếp)"), ("net_revenue", INT, "Revenue of the month (million VND)", "Doanh thu của tháng (triệu VND)"), ("receivables_end", INT, "Unpaid invoices at the end of the month (million VND)", "Khoản phải thu cuối tháng (triệu VND)"), ("cash_collected", INT, "Cash received in the month (million VND)", "Tiền thu được trong tháng (triệu VND)"))], m58,
    ["`days_in_ar` = receivables at the end of the month / average revenue per **calendar day** of the last three months (this month and the two before). 1 decimal, `NaN` for the first two months.", "`collection_pct` = cash collected / revenue, both added up since January, × 100, 1 decimal.", "`trend` compares the unrounded `days_in_ar` with the month before: `slower` when it rose, `faster` otherwise, empty text when one of the two is missing."],
    ["`days_in_ar` = khoản phải thu cuối tháng / doanh thu trung bình mỗi **ngày lịch** của ba tháng gần nhất (tháng này và hai tháng trước). 1 chữ số, `NaN` cho hai tháng đầu.", "`collection_pct` = tiền đã thu / doanh thu, cả hai cộng dồn từ tháng 1, × 100, 1 chữ số.", "`trend` so `days_in_ar` chưa làm tròn với tháng trước: `slower` khi tăng, `faster` khi không tăng, chuỗi rỗng khi thiếu một trong hai."],
    [("month", "Month", "Tháng"), ("days_in_ar", "Days in A/R", "Số ngày thu tiền"), ("collection_pct", "Collected since January", "Tỷ lệ đã thu từ tháng 1"), ("trend", "Trend", "Xu hướng")],
    "`month`", "`month`", _58,
    [("unsorted", "Rolls over unsorted months", "Tính cửa sổ trượt trên các tháng chưa sắp xếp", R(_58, ('months.sort_values("month").reset_index(drop=True)', "months.reset_index(drop=True)"))),
     ("one_month", "Uses the revenue of this month only: one strong month hides slow payers", "Chỉ dùng doanh thu tháng này: một tháng cao che mất việc trả chậm", R(_58, ('d["net_revenue"].rolling(3).sum() / days.rolling(3).sum()', 'd["net_revenue"] / days')))],
    ["Sort by month before `rolling(3)`.", "`dt.days_in_month` gives 28, 30 or 31.", "Divide the balance by the revenue per day."],
    ["Sắp xếp theo tháng trước khi dùng `rolling(3)`.", "`dt.days_in_month` cho 28, 30 hoặc 31.", "Chia số dư cho doanh thu mỗi ngày."])


def m59(rng, t):
    rows = []
    for n, p, c, m in (("Cataract", 9, 3, 30), ("Hernia", 16, 8, 75), ("Hip replacement", 78, 52, 150), ("Knee arthroscopy", 24, 12, 60), ("Spine surgery", 95, 58, 240)):
        rows.append((n, int(p * (.95 + .1 * f01(rng)) * 1000), int(c * (.95 + .1 * f01(rng)) * 1000), m, ri(rng, 20, 60)))
    return {"procedures": DF(mix(rng, rows), "procedure", "payment", "variable_cost", "theatre_min", "waiting_patients"), "theatre": DF([(ri(rng, 90, 170),)], "hours_available")}


_59 = """
    def solve(procedures, theatre):
        d = procedures.copy()
        d["margin"] = d["payment"] - d["variable_cost"]
        d["per_hour"] = d["margin"] / (d["theatre_min"] / 60)
        d = d.sort_values(["per_hour", "procedure"], ascending=[False, True]).reset_index(drop=True)
        left = int(theatre["hours_available"].iloc[0]) * 60
        cases = []
        for row in d.itertuples():
            k = min(row.waiting_patients, left // row.theatre_min)
            left -= k * row.theatre_min
            cases.append(k)
        d["cases"] = cases
        d["total_margin"] = d["cases"] * d["margin"]
        d["margin_per_hour"] = d["per_hour"].round(0)
        return d[["procedure", "margin", "margin_per_hour", "cases", "total_margin"]]
"""
P59 = P("python-059-theatre-margin-per-hour", "hlc-claims-revenue", "Margin per Theatre Hour", "Lợi nhuận trên mỗi giờ phòng mổ", "hard", ["healthcare", "margin", "bottleneck"], LAMG,
    "The operating theatre is the bottleneck of planned surgery. Management wants more spine operations because each one earns the most. Check that against the time it needs. (Emergencies and medical priority are planned separately and are not part of this data.)", "Phòng mổ là điểm nghẽn của các ca phẫu thuật theo kế hoạch. Ban quản lý muốn tăng mổ cột sống vì mỗi ca lãi nhiều nhất. Hãy đối chiếu với thời gian mà nó chiếm. (Ca cấp cứu và ưu tiên y khoa được xếp riêng, không nằm trong dữ liệu này.)",
    [T("procedures", ("procedure", TXT, "Planned operation", "Loại phẫu thuật theo kế hoạch"), ("payment", INT, "Payment per case (thousand VND)", "Tiền thu mỗi ca (nghìn VND)"), ("variable_cost", INT, "Implants, drugs and material per case (thousand VND)", "Vật tư cấy ghép, thuốc và vật liệu mỗi ca (nghìn VND)"), ("theatre_min", INT, "Minutes in the theatre", "Số phút trong phòng mổ"), ("waiting_patients", INT, "Patients on the waiting list", "Số bệnh nhân trong danh sách chờ")), T("theatre", ("hours_available", INT, "Theatre hours for planned surgery", "Số giờ phòng mổ cho phẫu thuật theo kế hoạch"))], m59,
    ["`margin` = payment − variable cost per case. `margin_per_hour` = margin / (minutes / 60), 0 decimals.", "Fill the available hours in the order of the unrounded margin per hour, from high to low. Each procedure gets as many **whole** cases as the waiting list and the remaining minutes allow. A procedure that does not fit gets 0, and the next one is still checked.", "`total_margin` = cases × margin."],
    ["`margin` = tiền thu − chi phí biến đổi mỗi ca. `margin_per_hour` = margin / (số phút / 60), 0 chữ số.", "Lấp đầy số giờ có sẵn theo thứ tự lợi nhuận mỗi giờ chưa làm tròn, từ cao xuống thấp. Mỗi loại nhận số ca **nguyên** nhiều nhất mà danh sách chờ và số phút còn lại cho phép. Loại không xếp vừa thì nhận 0 ca, và vẫn xét tiếp loại sau.", "`total_margin` = số ca × margin."],
    [("procedure", "Operation", "Loại phẫu thuật"), ("margin", "Margin per case", "Lợi nhuận mỗi ca"), ("margin_per_hour", "Margin per theatre hour", "Lợi nhuận mỗi giờ phòng mổ"), ("cases", "Planned cases", "Số ca xếp được"), ("total_margin", "Total margin", "Tổng lợi nhuận")],
    "`margin_per_hour` descending, then `procedure`", "`margin_per_hour` giảm dần, rồi `procedure`", _59,
    [("largest_case_first", "Starts with the largest margin per case and uses up the theatre", "Bắt đầu từ loại lãi nhiều nhất mỗi ca và dùng hết phòng mổ", R(_59, ('d.sort_values(["per_hour", "procedure"]', 'd.sort_values(["margin", "procedure"]'))),
     ("demand_ignored", "Plans more operations than there are patients", "Xếp nhiều ca hơn số bệnh nhân đang chờ", R(_59, ("min(row.waiting_patients, left // row.theatre_min)", "left // row.theatre_min")))],
    ["Work in minutes to avoid fractions.", "`left // minutes` gives the whole cases that fit.", "Reduce the remaining time in each step of the loop."],
    ["Tính bằng phút để tránh số lẻ.", "`left // minutes` cho số ca nguyên xếp vừa.", "Trừ bớt thời gian còn lại ở mỗi vòng lặp."])

PY_PROBLEMS_4 = [P44, P45, P46, P47, P48, P49, P50, P51, P52, P53, P55, P54, P57, P56, P58, P59]
