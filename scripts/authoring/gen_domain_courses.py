# scripts/authoring/gen_domain_courses.py
"""Domain knowledge courses ("ecom", "bank", "scm", "mkt", "hr", "mfg", "saas", "health"): topic.yaml, quizzes, and sql / python / excel problems.
Lessons are written by hand in problems/{ecm,bnk,scm,mkt,hrm,mfg,sas,hlc}-*.

    python scripts/authoring/gen_domain_courses.py                    # everything
    python scripts/authoring/gen_domain_courses.py topics|quizzes|sql|python|excel ... [--only sas,hlc]
    python scripts/authoring/gen_domain_courses.py check-excel        # Univer vs pandas (tools container)
`sql` needs the grader PostgreSQL (GRADER_PG_DSN).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parents[2] / "problems"

COURSES = {"ecm": ("ecom", "E-commerce & Retail Analytics"), "bnk": ("bank", "Banking & Fintech Analytics"), "scm": ("scm", "Supply Chain & Logistics Analytics"),
           "mkt": ("mkt", "Marketing & Growth Analytics"), "hrm": ("hr", "HR & People Analytics"), "mfg": ("mfg", "Manufacturing & Quality Analytics"),
           "sas": ("saas", "SaaS & Product Analytics"), "hlc": ("health", "Healthcare Analytics")}
TOPICS = {
    "ecm-business-model": (1401, "How Online Retail Makes Money", "Bán lẻ online kiếm tiền thế nào", "GMV, net revenue, contribution margin and unit economics.", "GMV, net revenue, contribution margin và unit economics."),
    "ecm-promotion-basket": (1402, "Promotions & Market Basket", "Khuyến mãi và giỏ hàng", "Baseline, incremental profit, cannibalisation, confidence and lift.", "Baseline, lợi nhuận tăng thêm, cannibalisation, confidence và lift."),
    "ecm-assortment-inventory": (1403, "Assortment & Stock", "Danh mục hàng và tồn kho", "ABC analysis, sell-through, weeks of cover, stockouts and dead stock.", "Phân tích ABC, sell-through, số tuần tồn, hết hàng và hàng chết."),
    "ecm-returns-sellers": (1404, "Returns & Seller Quality", "Hoàn trả và chất lượng seller", "Mature return rate, reasons for returns and a fair seller scorecard.", "Tỷ lệ hoàn trả đã chín, lý do trả hàng và scorecard công bằng cho seller."),
    "bnk-business-model": (1501, "How a Bank Makes Money", "Ngân hàng kiếm tiền thế nào", "Net interest income, NIM, CASA and fee income.", "Thu nhập lãi thuần, NIM, CASA và thu nhập phí."),
    "bnk-credit-risk": (1502, "Credit Risk & Loan Quality", "Rủi ro tín dụng và chất lượng khoản vay", "Days past due, NPL, roll rate and vintage analysis.", "Số ngày quá hạn, NPL, roll rate và phân tích vintage."),
    "bnk-payments-fraud": (1503, "Payments & Fraud", "Thanh toán và gian lận", "Payment success rate, decline reasons, velocity rules and the cost of a threshold.", "Tỷ lệ thanh toán thành công, lý do từ chối, luật velocity và chi phí của một ngưỡng."),
    "bnk-lending-scorecard": (1504, "Lending Decisions & Scorecards", "Quyết định cho vay và scorecard", "Application funnel, score bands, bad rate and expected loss.", "Phễu hồ sơ vay, nhóm điểm, bad rate và expected loss."),
    "scm-order-to-delivery": (1601, "From Order to Delivery", "Từ đơn hàng đến giao hàng", "OTIF, SLA, lead time percentiles and where time is lost.", "OTIF, SLA, phân vị lead time và nơi thời gian bị mất."),
    "scm-inventory-planning": (1602, "Inventory Planning", "Hoạch định tồn kho", "Turnover, days on hand, safety stock and reorder point.", "Vòng quay, số ngày tồn, safety stock và reorder point."),
    "scm-demand-forecast": (1603, "Demand Forecasting", "Dự báo nhu cầu", "Naive forecast, moving average, WAPE and bias.", "Naive forecast, trung bình trượt, WAPE và bias."),
    "scm-transport-cod": (1604, "Transport Cost & COD", "Chi phí vận chuyển và COD", "Cost per delivery, first-attempt success, load factor and COD reconciliation.", "Chi phí mỗi đơn, tỷ lệ giao được lần đầu, load factor và đối soát COD."),
    "mkt-channels-funnel": (1701, "Channels & Funnel", "Kênh marketing và phễu chuyển đổi", "Funnel, CTR, CPC, CVR, CPA, ROAS and the break-even point.", "Phễu, CTR, CPC, CVR, CPA, ROAS và điểm hòa vốn."),
    "mkt-attribution": (1702, "Attribution & Incrementality", "Attribution và incrementality", "Last click, first click, linear, lookback window and holdout groups.", "Last click, first click, linear, lookback window và nhóm holdout."),
    "mkt-experiments": (1703, "Marketing Experiments", "Thử nghiệm marketing", "A/B test design, sample size, split check, confidence interval and guardrails.", "Thiết kế A/B test, cỡ mẫu, kiểm tra chia nhóm, khoảng tin cậy và guardrail."),
    "mkt-retention-crm": (1704, "Retention & CRM", "Giữ chân khách hàng và CRM", "RFM, cohort retention, churn without a subscription, LTV and CAC.", "RFM, cohort retention, churn khi không có thuê bao, LTV và CAC."),
    "hrm-workforce": (1801, "Workforce & Turnover", "Nhân sự và tỷ lệ nghỉ việc", "Headcount on a date, FTE, turnover rate and types of departure.", "Headcount tại một ngày, FTE, turnover và các loại nghỉ việc."),
    "hrm-recruitment": (1802, "Recruitment Analytics", "Phân tích tuyển dụng", "Hiring funnel, time to fill, time to hire, cost and quality of hire.", "Phễu tuyển dụng, time to fill, time to hire, chi phí và chất lượng tuyển dụng."),
    "hrm-performance-pay": (1803, "Performance & Pay", "Hiệu suất và lương thưởng", "Compa-ratio, adjusted pay gap, comparable ratings and raises.", "Compa-ratio, chênh lệch lương điều chỉnh, điểm đánh giá so sánh được và tăng lương."),
    "hrm-engagement-attrition": (1804, "Engagement & Attrition", "Gắn kết và nghỉ việc", "eNPS, absence, signs of attrition and protection of small groups.", "eNPS, vắng mặt, dấu hiệu nghỉ việc và bảo vệ nhóm nhỏ."),
    "mfg-production-oee": (1901, "Production & OEE", "Sản xuất và OEE", "Availability, performance, quality and the losses behind OEE.", "Availability, performance, quality và các tổn thất phía sau OEE."),
    "mfg-quality-spc": (1902, "Quality & SPC", "Chất lượng và SPC", "Pareto, first-pass yield, DPMO, control charts and Cpk.", "Pareto, first-pass yield, DPMO, control chart và Cpk."),
    "mfg-cost-yield": (1903, "Cost, BOM & Yield", "Chi phí, BOM và yield", "Bill of materials, yield, price and usage variance, cost of scrap.", "Bill of materials, yield, price và usage variance, chi phí phế phẩm."),
    "mfg-maintenance-planning": (1904, "Maintenance & Planning", "Bảo trì và kế hoạch sản xuất", "MTBF, MTTR, takt time, bottleneck and schedule attainment.", "MTBF, MTTR, takt time, bottleneck và schedule attainment."),
    "sas-subscription-revenue": (2001, "Subscription Revenue & MRR", "Doanh thu thuê bao và MRR", "MRR, ARR, the five MRR movements, billing against revenue and the quick ratio.", "MRR, ARR, năm loại biến động MRR, tiền thu so với doanh thu và quick ratio."),
    "sas-activation-usage": (2002, "Activation & Product Usage", "Activation và mức độ sử dụng", "Activation, time to value, DAU / MAU and feature adoption.", "Activation, time to value, DAU / MAU và feature adoption."),
    "sas-retention-churn": (2003, "Retention & Churn", "Retention và churn", "Logo churn, NRR, GRR, survival by month and early warning signs.", "Logo churn, NRR, GRR, survival theo tháng và dấu hiệu cảnh báo sớm."),
    "sas-growth-economics": (2004, "Growth Economics & Pricing", "Hiệu quả tăng trưởng và định giá", "Trial conversion, CAC payback, LTV, seat utilisation and price tests.", "Trial conversion, CAC payback, LTV, mức sử dụng seat và thử nghiệm giá."),
    "hlc-patient-access": (2101, "Appointments & Waiting Time", "Lịch hẹn và thời gian chờ", "No-show rate, waiting time percentiles, queues and overbooking.", "Tỷ lệ vắng hẹn, phân vị thời gian chờ, hàng đợi và nhận hẹn dư."),
    "hlc-beds-capacity": (2102, "Beds & Length of Stay", "Giường bệnh và số ngày nằm viện", "Midnight census, bed occupancy, ALOS, discharge delays and bed planning.", "Midnight census, công suất giường, ALOS, chậm xuất viện và hoạch định giường."),
    "hlc-quality-safety": (2103, "Quality & Patient Safety", "Chất lượng và an toàn người bệnh", "30-day readmission, rates per 1,000 patient days, risk adjustment and privacy.", "Tái nhập viện 30 ngày, tỷ lệ trên 1.000 ngày, hiệu chỉnh rủi ro và bảo mật."),
    "hlc-claims-revenue": (2104, "Insurance Claims & Revenue", "Thanh toán bảo hiểm và doanh thu", "Denial rate, receivables ageing, days in A/R and margin per theatre hour.", "Tỷ lệ từ chối, tuổi nợ, số ngày thu tiền và lợi nhuận mỗi giờ phòng mổ."),
}


def topics() -> int:
    from gen_python_courses import topic_yaml

    for slug, meta in TOPICS.items():
        if not _wanted(slug):
            continue
        (ROOT / slug).mkdir(parents=True, exist_ok=True)
        (ROOT / slug / "topic.yaml").write_text(topic_yaml(slug, COURSES[slug[:3]][0], meta), encoding="utf-8", newline="\n")
    return 0


def quizzes() -> int:
    """The first option of the source is right; it is rotated so that the four letters are used evenly."""
    import yaml
    from domain_quizzes import QUIZZES
    from domain_quizzes2 import QUIZZES_2
    from domain_quizzes3 import QUIZZES_3

    n_q = 0
    for t, slug in enumerate(TOPICS):
        if not _wanted(slug):
            continue
        for n, (title, title_vi, questions) in enumerate((QUIZZES | QUIZZES_2 | QUIZZES_3)[slug], 1):
            out = []
            for i, q in enumerate(questions):
                en, vi, opts, opts_vi, why, why_vi, *exhibit = q
                o = opts.split("|")
                v = (opts_vi or re.sub(r"(?<=\d)\.(?=\d)", ",", opts)).split("|")
                if not (len(questions) == 5 and len(set(o)) == len(set(v)) == 4):
                    raise SystemExit(f"{slug} quiz {n}: {en}")
                k = (i * 3 + n + t) % 4
                row = {"prompt": en, "prompt_vi": vi, "options": o[4 - k:] + o[:4 - k], "options_vi": v[4 - k:] + v[:4 - k], "answer": k, "explanation": why, "explanation_vi": why_vi}
                if exhibit:
                    name, alt, alt_vi = exhibit[0]
                    row |= {"image": f"/lessons/{slug}/{name}.svg", "image_vi": f"/lessons/{slug}/{name}.vi.svg", "image_alt": alt, "image_alt_vi": alt_vi}
                out.append(row)
                n_q += 1
            qs = f"{slug}-quiz-{n}"
            path = ROOT / slug / "quizzes" / f"{qs}.yaml"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"# problems/{slug}/quizzes/{qs}.yaml\n" + yaml.safe_dump({"slug": qs, "title": title, "title_vi": title_vi, "questions": out}, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8", newline="\n")
    print(n_q, "quiz questions")
    return 0


def _report(slug: str, errors: list[str]) -> bool:
    print("OK  " if not errors else "FAIL", slug, "; ".join(errors), flush=True)
    return bool(errors)


def sql() -> int:
    from domain_sql import SQL_PROBLEMS
    from domain_sql2 import SQL_PROBLEMS_2
    from domain_sql3 import SQL_PROBLEMS_3
    from domain_sql4 import SQL_PROBLEMS_4
    from sql_authoring import check_problem, write_problem

    bad = 0
    for slug, ps in [*SQL_PROBLEMS.items(), *SQL_PROBLEMS_2.items(), *SQL_PROBLEMS_3.items(), *SQL_PROBLEMS_4.items()]:
        if not _wanted(slug):
            continue
        name = COURSES[slug[:3]][1]
        for p in ps:
            bad += _report(p.slug, check_problem(write_problem(p, ROOT, slug, TOPICS[slug][1:3], (name, name))))
    return bad


def python() -> int:
    from domain_python import PY_PROBLEMS
    from domain_python2 import PY_PROBLEMS_2
    from domain_python3 import PY_PROBLEMS_3
    from domain_python4 import PY_PROBLEMS_4
    from stats_authoring import check_problem, write_problem

    titles = {k: (v[1], v[2]) for k, v in TOPICS.items()}
    return sum(_report(p.slug, check_problem(write_problem(p, ROOT, titles))) for p in [*PY_PROBLEMS, *PY_PROBLEMS_2, *PY_PROBLEMS_3, *PY_PROBLEMS_4] if _wanted(p.topic))


def excel() -> int:
    from domain_excel import XL_PROBLEMS
    from domain_excel2 import XL_PROBLEMS_2
    from domain_excel3 import XL_PROBLEMS_3
    from domain_excel4 import XL_PROBLEMS_4
    from excel_authoring import TOPIC_TITLE, write_problem

    for slug, ps in [*XL_PROBLEMS.items(), *XL_PROBLEMS_2.items(), *XL_PROBLEMS_3.items(), *XL_PROBLEMS_4.items()]:
        if not _wanted(slug):
            continue
        TOPIC_TITLE.update(en=TOPICS[slug][1], vi=TOPICS[slug][2])
        for p in ps:
            write_problem(ROOT / slug, p)
            print("wrote", p.slug)
    return 0


def check_excel() -> int:
    from domain_excel import XL_PROBLEMS
    from domain_excel2 import XL_PROBLEMS_2
    from domain_excel3 import XL_PROBLEMS_3
    from domain_excel4 import XL_PROBLEMS_4
    from excel_authoring import check_topic

    return sum(check_topic(ROOT / slug, ps) for slug, ps in [*XL_PROBLEMS.items(), *XL_PROBLEMS_2.items(), *XL_PROBLEMS_3.items(), *XL_PROBLEMS_4.items()] if _wanted(slug))


ONLY: tuple[str, ...] = ()  # topic prefixes given with --only


def _wanted(slug: str) -> bool:
    return not ONLY or slug.startswith(ONLY)


STEPS = {"topics": topics, "quizzes": quizzes, "sql": sql, "python": python, "excel": excel}

if __name__ == "__main__":
    args = sys.argv[1:]
    if "--only" in args:
        k = args.index("--only")
        ONLY = tuple(args[k + 1].split(","))
        del args[k : k + 2]
    args = args or list(STEPS)
    raise SystemExit(1 if sum((check_excel if a == "check-excel" else STEPS[a])() for a in args) else 0)
