# packages/grader/tests/test_pbi_intermediate.py
"""Intermediate Power BI: the functions added to the DAX engine (checked by hand on a tiny model), the reference answers
recomputed with pandas, and other correct / wrong ways to write each exercise."""

from __future__ import annotations

import datetime as dt
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from grader.dax import DaxError, Model, Visual, evaluate_visual
from grader.loader import load_problem_dir
from grader.local import compute_expected, grade_local
from grader.runners.pbi import run_pbi
from grader.verdict import Verdict

ROOT = Path(__file__).resolve().parents[3] / "problems"
D = dt.date


# ------------------------------------------------------------------------------------------ tiny model
def model() -> Model:
    days = [D(2025, 1, 1) + dt.timedelta(days=i) for i in range(365 + 59)]  # 2025-01-01 .. 2026-02-28
    t = {
        "sales": pd.DataFrame({"day": [D(2025, 1, 5), D(2025, 1, 20), D(2025, 2, 3), D(2025, 2, 9), D(2026, 1, 7)],
                               "ship": [D(2025, 1, 6), D(2025, 2, 1), D(2025, 2, 4), None, D(2026, 1, 9)],
                               "cust": ["a", "b", "a", "c", "b"], "item": ["x", "y", "y", "x", "z"], "amt": [10, 20, 30, 5, 40]}, dtype="object"),
        "cust": pd.DataFrame({"cust": ["a", "b", "c"], "area": ["N", "S", "N"]}, dtype="object"),
        "item": pd.DataFrame({"item": ["x", "y", "z"]}, dtype="object"),
        "cal": pd.DataFrame({"date": days, "year": [d.year for d in days], "month": [d.month for d in days]}, dtype="object"),
        "goal": pd.DataFrame({"area": ["N", "S"], "year": [2025, 2025], "goal": [50, 15]}, dtype="object"),
        "tag": pd.DataFrame({"tag": ["t1", "t2"]}, dtype="object"),
        "ct": pd.DataFrame({"cust": ["a", "a", "b"], "tag": ["t1", "t2", "t2"]}, dtype="object"),
    }
    rels = [("sales", "cust", "cust", "cust"), ("sales", "item", "item", "item"), ("sales", "day", "cal", "date"),
            ("ct", "cust", "cust", "cust"), ("ct", "tag", "tag", "tag")]
    return Model(t, rels, ("cal", "date"), [("sales", "ship", "cal", "date")])


def ev(formula: str, rows: list[str] | None = None, filters: dict[str, Any] | None = None, total: bool = False) -> Any:
    out = evaluate_visual(model(), "Amt = SUM ( sales[amt] )\nM = " + formula, Visual(rows or [], ["M"], filters or {}, total))
    if not rows:
        return out.iloc[0]["M"]
    return {r[0] if len(rows) == 1 else tuple(r[:-1]): r[-1] for r in out.itertuples(index=False, name=None)}


CASES: list[tuple[str, list[str] | None, dict[str, Any] | None, Any]] = [
    ("RANKX ( ALL ( item[item] ), [Amt] )", ["item[item]"], None, {"x": 3, "y": 1, "z": 2}),
    ("RANKX ( ALL ( item[item] ), [Amt], , ASC )", ["item[item]"], None, {"x": 1, "y": 3, "z": 2}),
    ("CALCULATE ( [Amt], TOPN ( 1, ALL ( item[item] ), [Amt], DESC ) )", None, None, 50),
    ("SUMX ( TOPN ( 2, VALUES ( item[item] ), [Amt] ), [Amt] )", None, None, 90),
    ("COUNTROWS ( SUMMARIZE ( sales, cust[area], item[item] ) )", None, None, 4),
    ('MAXX ( ADDCOLUMNS ( VALUES ( cust[cust] ), "@a", [Amt] ), [@a] )', None, None, 60),
    ('COUNTROWS ( FILTER ( ADDCOLUMNS ( SUMMARIZE ( sales, cust[cust] ), "@a", [Amt] ), [@a] > 10 ) )', None, None, 2),
    ('CALCULATE ( [Amt], FILTER ( ADDCOLUMNS ( VALUES ( cust[cust] ), "@a", [Amt] ), [@a] < 50 ) )', None, None, 45),
    ("CALCULATE ( [Amt], USERELATIONSHIP ( sales[ship], cal[date] ) )", ["cal[month]"], {"cal[year]": [2025]}, {1: 10, 2: 50}),
    ("CALCULATE ( [Amt], ct )", ["tag[tag]"], None, {"t1": 40, "t2": 100}),
    ("CALCULATE ( [Amt], CROSSFILTER ( ct[cust], cust[cust], BOTH ) )", ["tag[tag]"], None, {"t1": 40, "t2": 100}),
    ("SUMX ( ct, [Amt] )", ["tag[tag]"], None, {"t1": 40, "t2": 100}),
    ("CALCULATE ( SUM ( goal[goal] ), TREATAS ( VALUES ( cust[area] ), goal[area] ) )", ["cust[area]"], None, {"N": 50, "S": 15}),
    ("COUNTROWS ( EXCEPT ( ALL ( cust[cust] ), VALUES ( sales[cust] ) ) )", ["item[item]"], None, {"x": 1, "y": 1, "z": 2}),
    ("COUNTROWS ( INTERSECT ( VALUES ( sales[cust] ), CALCULATETABLE ( VALUES ( sales[cust] ), PREVIOUSYEAR ( cal[date] ) ) ) )", None, {"cal[year]": [2026]}, 1),
    ('CONCATENATEX ( VALUES ( item[item] ), item[item], ", ", [Amt], DESC )', None, None, "y, z, x"),
    ("CALCULATE ( [Amt], cust[cust] IN VALUES ( ct[cust] ) )", None, None, 100),
    ("CALCULATE ( [Amt], cal[date] <= MAX ( cal[date] ), ALL ( cal ) )", ["cal[month]"], {"cal[year]": [2025], "cal[month]": [1, 2]}, {1: 30, 2: 65}),
    ("CALCULATE ( [Amt], DATESINPERIOD ( cal[date], MAX ( cal[date] ), -2, MONTH ) )", ["cal[month]"], {"cal[year]": [2025], "cal[month]": [1, 2, 3, 4]}, {1: 30, 2: 65, 3: 35}),
    ("CALCULATE ( [Amt], LASTNONBLANK ( cal[date], [Amt] ) )", ["cal[month]"], {"cal[year]": [2025]}, {1: 20, 2: 5}),
    ("DATEDIFF ( CALCULATE ( MIN ( sales[day] ) ), CALCULATE ( MAX ( sales[day] ) ), MONTH )", None, None, 12),
    ("MEDIANX ( sales, sales[amt] )", None, None, 20),
    ("AVERAGEX ( VALUES ( cal[month] ), [Amt] )", None, {"cal[year]": [2025]}, 32.5),
    ('LOOKUPVALUE ( goal[goal], goal[area], "S", goal[year], 2025 )', None, None, 15),
    # ALLEXCEPT inside a row context keeps the column of the current row
    ("COUNTROWS ( FILTER ( sales, sales[amt] > CALCULATE ( AVERAGE ( sales[amt] ), ALLEXCEPT ( sales, sales[cust] ) ) ) )", None, None, 2),
    # a slicer on the table of the row decides which rows are shown, also when the measure clears it
    ("CALCULATE ( [Amt], ALL ( item ) )", ["cal[date]"], {"cal[year]": [2025], "cal[month]": [1]}, {D(2025, 1, 5): 10, D(2025, 1, 20): 20}),
    # whole rows replace every filter of the table; two filters on one column must both hold
    ("CALCULATE ( [Amt], FILTER ( ALL ( cal ), cal[date] <= MAX ( cal[date] ) ) )", ["cal[month]"], {"cal[year]": [2025], "cal[month]": [1, 2]}, {1: 30, 2: 65}),
    ("RANKX ( ALL ( cust ), [Amt] )", ["cust[cust]"], None, {"a": 2, "b": 1, "c": 3}),
    ("CALCULATE ( [Amt], cal[date] >= DATE ( 2025, 1, 10 ), cal[date] <= DATE ( 2025, 2, 5 ) )", None, None, 50),
    ("CALCULATE ( [Amt], KEEPFILTERS ( item[item] <> \"x\" ), item[item] IN { \"x\", \"y\" } )", None, None, 50),
    ("SUMX ( item, CALCULATE ( [Amt], ALLSELECTED ( item ) ) )", None, {"item[item]": ["x", "y"]}, 130),
    # DATESINPERIOD counts back from the last day: 28 February - 1 month starts on 29 January (dax.guide)
    ("COUNTROWS ( DATESINPERIOD ( cal[date], MAX ( cal[date] ), -1, MONTH ) )", None, {"cal[year]": [2025], "cal[month]": [2]}, 31),
    # variables holding a table
    ('VAR T = ADDCOLUMNS ( VALUES ( cust[cust] ), "@a", [Amt] ) RETURN SUMX ( FILTER ( T, [@a] > 10 ), [@a] )', None, None, 100),
    ("VAR P = DATESINPERIOD ( cal[date], MAX ( cal[date] ), -2, MONTH ) RETURN CALCULATE ( [Amt], P )", None, {"cal[year]": [2025], "cal[month]": [2]}, 65),
    ("VAR D = LASTDATE ( cal[date] ) RETURN CALCULATE ( [Amt], ALL ( cal ), cal[date] <= D )", None, {"cal[year]": [2025]}, 65),
    ("VAR S = sales RETURN COUNTROWS ( S )", ["item[item]"], None, {"x": 2, "y": 2, "z": 1}),
    ("CALCULATE ( [Amt], SAMEPERIODLASTYEAR ( DATESYTD ( cal[date] ) ) )", None, {"cal[year]": [2026], "cal[month]": [2]}, 65),
    ("SUMX ( VALUES ( cal[month] ), VAR M = CALCULATE ( MIN ( cal[date] ) ) RETURN CALCULATE ( [Amt], ALL ( cal ), cal[date] < M ) )", None, {"cal[year]": [2025], "cal[month]": [1, 2]}, 30),
    # correlated filter: only the pairs (2025, 2) and (2026, 1), not their cross product
    ("CALCULATE ( [Amt], FILTER ( ALL ( cal[year], cal[month] ), cal[year] * 100 + cal[month] >= 202502 && cal[year] * 100 + cal[month] <= 202601 ) )", None, None, 75),
]


@pytest.mark.parametrize(("formula", "rows", "filters", "want"), CASES, ids=[c[0][:60] for c in CASES])
def test_function(formula: str, rows: list[str] | None, filters: dict[str, Any] | None, want: Any) -> None:
    assert ev(formula, rows, filters) == want


def test_total_row_and_isinscope() -> None:
    assert ev('IF ( ISINSCOPE ( item[item] ), "row", "all" )', ["item[item]"], None, True) == {"x": "row", "y": "row", "z": "row", "Total": "all"}
    assert ev("SUMX ( VALUES ( item[item] ), MAX ( [Amt] - 20, 0 ) )", ["item[item]"], None, True) == {"x": 0, "y": 30, "z": 20, "Total": 50}


def test_useful_errors() -> None:
    for formula, part in [("USERELATIONSHIP ( sales[ship], cal[date] )", "filter argument"), ("CALCULATE ( [Amt], USERELATIONSHIP ( sales[amt], cal[date] ) )", "no relationship"),
                          ('SUMMARIZE ( sales, item[item], "x", [Amt] )', "ADDCOLUMNS"), ("CALCULATE ( [Amt], SUMMARIZE ( sales, item[item], cust[cust] ) )", "one table at a time")]:
        with pytest.raises(DaxError, match=part):
            ev(f"COUNTROWS ( {formula} )" if formula.startswith("SUMM") else formula)


# --------------------------------------------------------------------------- answers recomputed with pandas
def folder(num: int) -> Path:
    return next(ROOT.glob(f"pbii-*/pbi-{num}-*"))


def answer(num: int, test: str) -> pd.DataFrame:
    p = load_problem_dir(folder(num))
    spec = getattr(p, "spec", p)
    return run_pbi((folder(num) / "solution.txt").read_text(encoding="utf-8"), spec.tables, folder(num) / "data" / test, spec.checker.pbi, timeout_s=10)


def data(num: int, test: str) -> dict[str, pd.DataFrame]:
    return {f.stem: pd.read_csv(f, parse_dates=[c for c in pd.read_csv(f, nrows=0).columns if c in ("order_date", "ship_date", "month_start", "valid_from", "valid_to", "date", "count_date")])
            for f in (folder(num) / "data" / test).glob("*.csv")}


def sales(d: dict[str, pd.DataFrame], date: str = "order_date", completed: bool = True) -> pd.DataFrame:
    o = d["fact_orders"].merge(d["dim_customer"][["customer_id", "region"]], on="customer_id").merge(d["dim_product"][["product_id", "category"]], on="product_id")
    if completed:
        o = o[o.status == "Completed"]
    return o.assign(y=o[date].dt.year, m=o[date].dt.month)


def close(got: Any, want: Any) -> bool:
    if got is None or pd.isna(got) or want is None or pd.isna(want):
        return bool((got is None or pd.isna(got)) and (want is None or pd.isna(want)))
    return abs(float(got) - float(want)) <= 1e-6 * max(1.0, abs(float(want)))


def same(num: int, test: str, want: dict[str, Any]) -> None:
    got = answer(num, test)
    key = got.columns[0]
    assert len(got)
    for col, series in want.items():
        for k, v in zip(got[key], got[col]):
            assert close(v, series.get(k)), (num, col, k, v, series.get(k))
        assert {k for k, v in series.items() if not pd.isna(v)} <= set(got[key]), (num, col)


@pytest.mark.parametrize("test", ["visible", "hidden_1"])
@pytest.mark.parametrize("num", [207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217])
def test_reference_answer_matches_pandas(num: int, test: str) -> None:  # noqa: PLR0915
    d = data(num, test)
    s = sales(d)
    if num == 207:
        r = s[s.y == 2026].groupby("m").sales_amount.sum()
        t = d["fact_target"]
        t = t[t.month_start.dt.year == 2026].groupby(t.month_start.dt.month).target_amount.sum()
        want = {"Revenue": r, "Target": t, "Achievement %": r / t}
    elif num == 208:
        r = s[s.y == 2025].groupby("region").sales_amount.sum()
        t = d["fact_target"]
        t = t[t.month_start.dt.year == 2025].groupby("region").target_amount.sum()
        want = {"Revenue": r, "Target": t, "Achievement %": r / t}
    elif num == 209:
        x = sales(d, "ship_date")
        want = {"Revenue": s[s.y == 2025].groupby("m").sales_amount.sum(), "Shipped Revenue": x[x.y == 2025].groupby("m").sales_amount.sum()}
    elif num == 210:
        r = s.merge(d["bridge_customer_tag"], on="customer_id").merge(d["dim_tag"], on="tag_id").groupby("tag_name").sales_amount.sum()
        want = {"Tagged Revenue": r, "Tag Share %": r / s.sales_amount.sum()}
    elif num == 211:
        j = s.merge(d["cost_history"], on="product_id")
        j = j[(j.valid_from <= j.order_date) & (j.valid_to >= j.order_date)]
        assert len(j) == len(s)
        r = s.groupby("category").sales_amount.sum()
        want = {"Margin % (Current Cost)": 1 - s.groupby("category").cost_amount.sum() / r,
                "Margin % (Cost at Order)": 1 - (j.quantity * j.unit_cost).groupby(j.category).sum() / r}
    elif num == 212:
        g = s[s.y == 2025].groupby(["category", "m"]).sales_amount.sum().groupby("category")
        want = {"Avg Monthly Revenue": g.mean(), "Best Month Revenue": g.max()}
    elif num == 213:
        a = sales(d, completed=False)
        gross = a.quantity * a.unit_price
        want = {"Simple Avg Discount %": a.groupby("category").discount_pct.mean() / 100,
                "Weighted Discount %": (gross * a.discount_pct / 100).groupby(a.category).sum() / gross.groupby(a.category).sum()}
    elif num == 214:
        r = s[s.y == 2026].groupby("category").sales_amount.sum()
        f = r[["Electronics", "Fashion"]]
        want = {"Revenue": pd.concat([r, pd.Series({"Total": r.sum()})]), "Focus Revenue": pd.concat([f, pd.Series({"Total": f.sum()})])}
    elif num == 215:
        r = s[s.y == 2025].groupby("category").sales_amount.sum()
        b = (r - 100_000_000).clip(lower=0) * 0.02
        want = {"Revenue": pd.concat([r, pd.Series({"Total": r.sum()})]), "Bonus": pd.concat([b, pd.Series({"Total": b.sum()})])}
    elif num == 216:
        r = s.groupby(["y", "m"]).sales_amount.sum()
        cur = r[2026]
        prev = pd.Series({m: r[2025][12] if m == 1 else cur[m - 1] for m in range(1, 8)})
        want = {"Revenue": cur, "Revenue PM": prev, "MoM %": cur / prev - 1}
    else:
        c = s[s.y == 2025].groupby(["region", "customer_id"]).sales_amount.sum().reset_index()
        avg = c.groupby("region").sales_amount.mean()
        above = c[c.sales_amount > c.region.map(avg)].groupby("region").size()
        want = {"Avg Revenue per Customer": avg, "Customers above Avg": above}
    same(num, test, want)


@pytest.mark.parametrize("test", ["visible", "hidden_1"])
@pytest.mark.parametrize("num", [n for n in range(218, 237) if n not in (228, 234)])
def test_topics_4_to_7_match_pandas(num: int, test: str) -> None:  # noqa: PLR0912, PLR0915
    d = data(num, test)
    o = sales(d, completed=False).merge(d["dim_product"][["product_id", "product_name"]], on="product_id").merge(d["dim_channel"], on="channel_id")
    s = o[o.status == "Completed"]
    y25, y26 = s[s.y == 2025], s[s.y == 2026]
    months = s.groupby(s.order_date.dt.to_period("M")).sales_amount.sum()
    by_month = lambda x, year: pd.Series({p.month: v for p, v in x.items() if p.year == year})  # noqa: E731
    first = s.groupby("customer_id").order_date.min()
    cust = d["dim_customer"].set_index("customer_id")
    if num == 218:
        r = y25.groupby("product_name").sales_amount.sum()
        want = {"Revenue": r, "Product Rank": r.rank(ascending=False, method="min")}
    elif num == 219:
        r = y25.groupby("region").sales_amount.sum()
        top = y25.groupby(["region", "product_name"]).sales_amount.sum().groupby("region").apply(lambda x: x.nlargest(5).sum())
        want = {"Revenue": r, "Top 5 Revenue": top, "Top 5 Share %": top / r}
    elif num == 220:
        r = y25.groupby("product_name").sales_amount.sum().sort_values(ascending=False)
        want = {"Revenue": r, "Cumulative %": r.cumsum() / r.sum()}
        got = answer(num, test)
        assert [("A" if v <= 0.8 else "B" if v <= 0.95 else "C") for v in got["Cumulative %"]] == list(got["Class"])
    elif num == 221:
        want = {"Buyers": y25.groupby("m").customer_id.nunique(), "New Customers": by_month(first.groupby(first.dt.to_period("M")).size(), 2025)}
    elif num == 222:
        now, before = set(y25.customer_id), set(s[s.y == 2024].customer_id)
        count = lambda ids: cust.loc[sorted(ids)].groupby("region").size()  # noqa: E731
        want = {"Kept Customers": count(now & before), "Lost Customers": count(before - now)}
    elif num == 223:
        n = s.groupby("customer_id").size().reindex(cust.index).fillna(0)
        days = (pd.Timestamp(2026, 6, 30) - s.groupby("customer_id").order_date.max()).dt.days.reindex(cust.index)
        group = pd.Series(["No order" if k == 0 else "Occasional" if k < 5 else "Loyal" if x <= 120 else "At risk" for k, x in zip(n, days)], index=cust.index)
        want = {"Customers": group.value_counts(), "Revenue": s.groupby(s.customer_id.map(group)).sales_amount.sum()}
    elif num == 224:
        label = (first.dt.year.astype(str) + "-Q" + first.dt.quarter.astype(str)).reindex(cust.index).fillna("No order")
        later = s[s.order_date > s.customer_id.map(first)].groupby("customer_id").order_date.min()
        back = ((later - first).dt.days <= 90).reindex(cust.index, fill_value=False)
        want = {"Cohort Size": label.value_counts(), "Back in 90 Days %": back.groupby(label).mean().drop("No order")}
    elif num == 225:
        fy = pd.Series({m: s[(s.order_date >= pd.Timestamp(2025 if m >= 7 else 2024, 7, 1)) & (s.order_date < pd.Timestamp(2025, m, 1) + pd.DateOffset(months=1))].sales_amount.sum() for m in range(1, 13)})
        want = {"Revenue": by_month(months, 2025), "Revenue FYTD": fy}
    elif num == 226:
        want = {"Revenue": by_month(months, 2026), "Revenue 3M Avg": by_month(months.rolling(3).mean(), 2026)}
    elif num == 227:
        year = months.rolling(12).sum()
        want = {"Revenue 12M": by_month(year, 2026), "Revenue 12M Growth %": by_month(year / year.shift(12) - 1, 2026)}
    elif num == 229:
        cut = o.order_date.max() - pd.DateOffset(years=1)
        now, before = y26.groupby("channel_name").sales_amount.sum(), y25[y25.order_date <= cut].groupby("channel_name").sales_amount.sum()
        want = {"Revenue": now, "Revenue LY to Date": before, "YoY %": now / before - 1}
    elif num == 230:
        day = s.groupby("order_date").sales_amount.sum()
        june = [pd.Timestamp(2026, 6, i) for i in range(1, 31)]
        got = answer(num, test)
        assert len(got) == 30
        for col, back_days in (("Revenue", 0), ("Revenue 52W Ago", 364)):
            for x, v in zip(june, got[col]):
                assert close(v, day.get(x - pd.Timedelta(days=back_days))), (num, x, col)
        return
    elif num == 231:
        st = d["fact_stock"][d["fact_stock"].count_date.dt.year == 2026]
        t = st.groupby("count_date").stock_units.sum()
        want = {"Closing Stock": pd.Series({"Q1": t[t.index.month <= 3].iloc[-1], "Q2": t.iloc[-1], "Total": t.iloc[-1]})}
    elif num == 232:
        r = y25[y25.category.isin(["Beauty", "Electronics", "Fashion"])].groupby("category").sales_amount.sum()
        r = pd.concat([r, pd.Series({"Total": r.sum()})])
        want = {"Revenue": r, "Share of Selection %": r / r["Total"]}
    elif num == 233:
        r = y25.sales_amount.sum()
        want = {"Selected Metric": pd.Series({"Revenue": r, "Orders": len(y25), "Average Order Value": r / len(y25), "Total": r})}
    elif num == 235:
        avg = s.groupby("customer_id").sales_amount.mean()
        size = (s.sales_amount > 2 * s.customer_id.map(avg)).map({True: "Large", False: "Normal"})
        want = {"Orders": size.value_counts(), "Revenue": s.groupby(size).sales_amount.sum()}
    else:
        r = y25.groupby("region").sales_amount.sum()
        a = d["user_access"]
        v = a.region.map(r).groupby(a.email).sum()
        want = {"Visible Revenue": v, "Visible Share %": v / r.sum()}
    same(num, test, want)


@pytest.mark.parametrize("test", ["visible", "hidden_1"])
def test_running_total_and_headline(test: str) -> None:
    s = sales(data(228, test))
    q = s.groupby(["y", s.order_date.dt.quarter]).sales_amount.sum()
    got = answer(228, test)
    assert [int(v) for v in got["Revenue"]] == q.tolist() and [int(v) for v in got["Revenue to Date"]] == q.cumsum().tolist()
    d = data(234, test)
    s, t = sales(d), d["fact_target"]
    r = s[(s.y == 2025) & (s.order_date.dt.quarter == 3)].groupby("region").sales_amount.sum()
    t = t[(t.month_start.dt.year == 2025) & (t.month_start.dt.quarter == 3)].groupby("region").target_amount.sum()
    status = {k: "No target" if k not in t else "On target" if r[k] >= t[k] else "Close" if r[k] >= 0.95 * t[k] else "Behind" for k in r.index}
    got = answer(234, test)
    assert dict(zip(got["region"], got["Status"])) == status
    assert dict(zip(got["region"], got["Headline"])) == {k: f"{k}: no target" if k not in t else f"{k}: {r[k] / t[k] * 100:.1f}% of target" for k in r.index}


@pytest.mark.parametrize("test", ["visible", "hidden_1"])
@pytest.mark.parametrize("num", [237, 238, 239, 240])
def test_capstone_matches_pandas(num: int, test: str) -> None:
    d = data(num, test)
    s = sales(d)
    now, before = s[s.y == 2026], s[(s.y == 2025) & (s.m <= 6)]
    r, r0 = now.groupby("region").sales_amount.sum(), before.groupby("region").sales_amount.sum()
    total = lambda x: pd.concat([x, pd.Series({"Total": x.sum()})])  # noqa: E731
    if num == 239:
        st = d["fact_stock"]
        stock = total(st[st.count_date == st.count_date.max()].set_index("category").stock_units)
        units = total(s[(s.order_date >= pd.Timestamp(2025, 7, 1)) & (s.order_date <= pd.Timestamp(2026, 6, 30))].groupby("category").quantity.sum() / 12)
        months = stock / units
        same(num, test, {"Closing Stock": stock, "Avg Monthly Units": units, "Months of Cover": months})
        got = answer(num, test)
        assert dict(zip(got["category"], got["Purchasing"])) == {k: "Stop buying" if v > 24 else "Buy less" if v > 12 else "Keep buying" for k, v in months.items()}
        return
    stays, was = set(now.customer_id), set(before.customer_id)
    lost = before[~before.customer_id.isin(stays)].groupby("region").sales_amount.sum()
    if num == 238:
        gained = now[~now.customer_id.isin(was)].groupby("region").sales_amount.sum()
        kept = now[now.customer_id.isin(was)].groupby("region").sales_amount.sum() - before[before.customer_id.isin(stays)].groupby("region").sales_amount.sum()
        same(num, test, {"Change": total(r - r0), "Lost": total(-lost), "Gained": total(gained), "Kept": total(kept)})
        return
    t = d["fact_target"]
    t = t[(t.month_start.dt.year == 2026) & (t.month_start.dt.month <= 6)].groupby("region").target_amount.sum()
    if num == 237:
        same(num, test, {"Revenue": total(r), "Target to Date": total(t), "Achievement %": total(r[t.index]) / total(t), "Growth %": total(r) / total(r0) - 1})
        return
    gap = (t - r[t.index]).clip(lower=0)
    need = gap / lost[t.index]
    same(num, test, {"Gap to Target": total(gap), "Win-back Needed %": need})
    got = answer(num, test)
    say = {k: "Assign a region" if k not in t else "Stay on plan" if gap[k] == 0 else "Win back customers" if need[k] <= 0.1 else "Win back and find new customers" for k in r.index}
    assert {k: v for k, v in zip(got["region"], got["Recommendation"]) if k != "Total"} == say
    assert not isinstance(got["Recommendation"].iloc[-1], str)


# ------------------------------------------------------------------------------- other ways to write them
@cache
def expected(num: int) -> Any:
    p = load_problem_dir(folder(num))
    return p, compute_expected(p)


def verdict(num: int, code: str) -> Verdict:
    p, exp = expected(num)
    return next((r.verdict for r in grade_local(p, code, expected=exp) if r.verdict is not Verdict.AC), Verdict.AC)


R = 'Revenue = CALCULATE ( SUM ( fact_orders[sales_amount] ), fact_orders[status] = "Completed" )\n'
T = "Target = SUM ( fact_target[target_amount] )\n"
A = "Achievement % = DIVIDE ( [Revenue], [Target] )\n"
SOLD = "Avg Revenue per Customer = AVERAGEX ( VALUES ( fact_orders[customer_id] ), [Revenue] )\n"
H1 = "Revenue LY to Date = CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[year] = 2025, dim_date[month] <= 6 )\n"
TD = "Target to Date = CALCULATE ( SUM ( fact_target[target_amount] ), dim_date[month] <= 6, fact_target[region] IN VALUES ( dim_customer[region] ) )\n"
CLOSE = "Closing Stock = VAR d = MAX ( fact_stock[count_date] ) RETURN CALCULATE ( SUM ( fact_stock[stock_units] ), fact_stock[count_date] = d, fact_stock[category] IN VALUES ( dim_product[category] ) )\n"
ACCEPTED = [
    (237, R + H1 + TD + "Achievement % = DIVIDE ( CALCULATE ( [Revenue], KEEPFILTERS ( TREATAS ( VALUES ( fact_target[region] ), dim_customer[region] ) ) ), [Target to Date] )\nGrowth % = [Revenue] / [Revenue LY to Date] - 1"),
    (237, R + H1 + TD + 'Achievement % = DIVIDE ( CALCULATE ( [Revenue], KEEPFILTERS ( dim_customer[region] <> "Unknown" ) ), [Target to Date] )\nGrowth % = DIVIDE ( [Revenue], [Revenue LY to Date] ) - 1'),
    (238, R + H1 + "Change = [Revenue] - [Revenue LY to Date]\n"
     "Lost = SUMX ( dim_customer, IF ( ISBLANK ( [Revenue] ), -[Revenue LY to Date] ) )\n"
     "Gained = SUMX ( dim_customer, IF ( ISBLANK ( [Revenue LY to Date] ), [Revenue] ) )\n"
     "Kept = SUMX ( dim_customer, IF ( NOT ISBLANK ( [Revenue] ) && NOT ISBLANK ( [Revenue LY to Date] ), [Revenue] - [Revenue LY to Date] ) )"),
    (238, R + H1 + "Change = [Revenue] - [Revenue LY to Date]\n"
     'Lost = VAR c = ADDCOLUMNS ( VALUES ( dim_customer[customer_id] ), "@a", [Revenue], "@b", [Revenue LY to Date] ) RETURN - SUMX ( FILTER ( c, ISBLANK ( [@a] ) ), [@b] )\n'
     'Gained = VAR c = ADDCOLUMNS ( VALUES ( dim_customer[customer_id] ), "@a", [Revenue], "@b", [Revenue LY to Date] ) RETURN SUMX ( FILTER ( c, ISBLANK ( [@b] ) ), [@a] )\n'
     "Kept = [Change] - [Lost] - [Gained]"),
    (239, CLOSE + 'Avg Monthly Units = CALCULATE ( SUM ( fact_orders[quantity] ), fact_orders[status] = "Completed", DATESBETWEEN ( dim_date[date], DATE ( 2025, 7, 1 ), DATE ( 2026, 6, 30 ) ) ) / 12\n'
     'Months of Cover = [Closing Stock] / [Avg Monthly Units]\nPurchasing = IF ( [Months of Cover] > 24, "Stop buying", IF ( [Months of Cover] > 12, "Buy less", "Keep buying" ) )'),
    (240, R + H1 + TD + "Lost Revenue = SUMX ( FILTER ( dim_customer, ISBLANK ( [Revenue] ) ), [Revenue LY to Date] )\n"
     "Gap to Target = SUMX ( FILTER ( VALUES ( dim_customer[region] ), [Target to Date] > 0 ), IF ( [Target to Date] > [Revenue], [Target to Date] - [Revenue], 0 ) )\n"
     "Win-back Needed % = IF ( ISINSCOPE ( dim_customer[region] ) && NOT ISBLANK ( [Gap to Target] ), [Gap to Target] / [Lost Revenue] )\n"
     'Recommendation = IF ( ISINSCOPE ( dim_customer[region] ), IF ( ISBLANK ( [Gap to Target] ), "Assign a region", IF ( [Gap to Target] = 0, "Stay on plan", IF ( [Win-back Needed %] <= 0.1, "Win back customers", "Win back and find new customers" ) ) ) )'),
    (207, R + T + "Achievement % = [Revenue] / [Target]"),
    (208, R + A + "Target = CALCULATE ( SUM ( fact_target[target_amount] ), fact_target[region] IN VALUES ( dim_customer[region] ) )"),
    (208, R + A + "Target = CALCULATE ( SUM ( fact_target[target_amount] ), FILTER ( ALL ( fact_target[region] ), fact_target[region] = SELECTEDVALUE ( dim_customer[region] ) ) )"),
    (208, R + A + "Target = VAR r = SELECTEDVALUE ( dim_customer[region] ) RETURN CALCULATE ( SUM ( fact_target[target_amount] ), fact_target[region] = r )"),
    (208, R + A + "Target = CALCULATE ( SUM ( fact_target[target_amount] ), INTERSECT ( ALL ( fact_target[region] ), VALUES ( dim_customer[region] ) ) )"),
    (209, R + "Shipped Revenue = CALCULATE ( SUM ( fact_orders[sales_amount] ), fact_orders[status] = \"Completed\", USERELATIONSHIP ( dim_date[date], fact_orders[ship_date] ) )"),
    (210, R + "Tagged Revenue = CALCULATE ( [Revenue], CROSSFILTER ( bridge_customer_tag[customer_id], dim_customer[customer_id], BOTH ) )\nTag Share % = DIVIDE ( [Tagged Revenue], [Revenue] )"),
    (210, R + "Tagged Revenue = SUMX ( VALUES ( bridge_customer_tag[customer_id] ), CALCULATE ( [Revenue], TREATAS ( { SELECTEDVALUE ( bridge_customer_tag[customer_id] ) }, dim_customer[customer_id] ) ) )\nTag Share % = DIVIDE ( [Tagged Revenue], [Revenue] )"),
    (210, R + "Tagged Revenue = CALCULATE ( [Revenue], TREATAS ( VALUES ( bridge_customer_tag[customer_id] ), fact_orders[customer_id] ) )\nTag Share % = DIVIDE ( [Tagged Revenue], [Revenue] )"),
    (210, R + "Tagged Revenue = CALCULATE ( [Revenue], SUMMARIZE ( bridge_customer_tag, dim_customer[customer_id] ) )\nTag Share % = DIVIDE ( [Tagged Revenue], [Revenue] )"),
    (212, R + "Avg Monthly Revenue = AVERAGEX ( VALUES ( dim_date[month_start] ), [Revenue] )\nBest Month Revenue = MAXX ( VALUES ( dim_date[month_name] ), [Revenue] )"),
    (212, R + 'Avg Monthly Revenue = AVERAGEX ( ADDCOLUMNS ( VALUES ( dim_date[month] ), "@r", [Revenue] ), [@r] )\nBest Month Revenue = MAXX ( SUMMARIZE ( fact_orders, dim_date[month] ), [Revenue] )'),
    (213, "fact_orders[gross] = fact_orders[quantity] * fact_orders[unit_price]\nSimple Avg Discount % = AVERAGEX ( fact_orders, fact_orders[discount_pct] / 100 )\n"
          "Weighted Discount % = 1 - DIVIDE ( SUM ( fact_orders[sales_amount] ), SUM ( fact_orders[gross] ) )"),
    (214, R + 'Focus Revenue = CALCULATE ( [Revenue], FILTER ( VALUES ( dim_product[category] ), dim_product[category] IN { "Electronics", "Fashion" } ) )'),
    (214, R + 'Focus Revenue = SUMX ( FILTER ( VALUES ( dim_product[category] ), dim_product[category] = "Electronics" || dim_product[category] = "Fashion" ), [Revenue] )'),
    (215, R + "Bonus = SUMX ( VALUES ( dim_product[category] ), IF ( [Revenue] > 100000000, ( [Revenue] - 100000000 ) * 2 / 100 ) )"),
    (215, R + "Bonus = SUMX ( DISTINCT ( dim_product[category] ), VAR r = [Revenue] RETURN IF ( r > 100000000, ( r - 100000000 ) * 0.02, 0 ) )"),
    (216, R + "Revenue PM = CALCULATE ( [Revenue], PREVIOUSMONTH ( dim_date[date] ) )\nMoM % = IF ( ISBLANK ( [Revenue] ), BLANK (), DIVIDE ( [Revenue] - [Revenue PM], [Revenue PM] ) )"),
    (217, R + SOLD + "Customers above Avg = VAR a = [Avg Revenue per Customer] RETURN SUMX ( VALUES ( fact_orders[customer_id] ), IF ( [Revenue] > a, 1 ) )"),
    (217, R + SOLD + "Customers above Avg = VAR a = [Avg Revenue per Customer] RETURN COUNTROWS ( FILTER ( VALUES ( dim_customer[customer_id] ), [Revenue] > a ) )"),
    (218, R + "Product Rank = RANKX ( ALL ( dim_product ), [Revenue], , DESC, DENSE )"),
    (218, R + "Product Rank = RANKX ( FILTER ( ALL ( dim_product ), [Revenue] > 0 ), [Revenue] )"),
    (218, R + "Product Rank = VAR r = [Revenue] RETURN COUNTROWS ( FILTER ( ALL ( dim_product[product_name] ), [Revenue] > r ) ) + 1"),
    (219, R + "Top 5 Revenue = SUMX ( TOPN ( 5, VALUES ( dim_product[product_name] ), [Revenue] ), [Revenue] )\nTop 5 Share % = DIVIDE ( [Top 5 Revenue], [Revenue] )"),
    (220, R + "Cumulative % = VAR r = [Revenue] RETURN DIVIDE ( SUMX ( FILTER ( ALL ( dim_product[product_name] ), [Revenue] >= r ), [Revenue] ), CALCULATE ( [Revenue], ALL ( dim_product ) ) )\n"
          'Class = IF ( [Cumulative %] <= 0.8, "A", IF ( [Cumulative %] <= 0.95, "B", "C" ) )'),
    (221, 'Buyers = CALCULATE ( DISTINCTCOUNT ( fact_orders[customer_id] ), fact_orders[status] = "Completed" )\nNew Customers =\nVAR s = MIN ( dim_date[date] )\n'
          'VAR now = CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), fact_orders[status] = "Completed" )\n'
          'VAR past = CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), fact_orders[status] = "Completed", ALL ( dim_date ), dim_date[date] < s )\nRETURN COUNTROWS ( EXCEPT ( now, past ) )'),
    (221, 'Buyers = CALCULATE ( DISTINCTCOUNT ( fact_orders[customer_id] ), fact_orders[status] = "Completed" )\n'
          'dim_customer[first] = CALCULATE ( MIN ( fact_orders[order_date] ), fact_orders[status] = "Completed" )\n'
          "New Customers = COUNTROWS ( FILTER ( dim_customer, dim_customer[first] >= MIN ( dim_date[date] ) && dim_customer[first] <= MAX ( dim_date[date] ) ) )"),
    (222, R + "Kept Customers = COUNTROWS ( FILTER ( VALUES ( dim_customer[customer_id] ), [Revenue] > 0 && CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) ) > 0 ) )\n"
          "Lost Customers = COUNTROWS ( FILTER ( VALUES ( dim_customer[customer_id] ), ISBLANK ( [Revenue] ) && CALCULATE ( [Revenue], PREVIOUSYEAR ( dim_date[date] ) ) > 0 ) )"),
    (223, R + "Customers = COUNT ( dim_customer[customer_id] )\ndim_customer[customer_group] =\nVAR n = CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = \"Completed\" )\n"
          'VAR d = CALCULATE ( MAX ( fact_orders[order_date] ), fact_orders[status] = "Completed" )\n'
          'RETURN IF ( n = 0, "No order", IF ( n < 5, "Occasional", IF ( d >= DATE ( 2026, 6, 30 ) - 120, "Loyal", "At risk" ) ) )'),
    (225, R + 'Revenue FYTD = TOTALYTD ( [Revenue], dim_date[date], "06-30" )'),
    (225, R + 'Revenue FYTD = TOTALYTD ( [Revenue], dim_date[date], "6/30" )'),
    (226, R + "Revenue 3M Avg = IF ( [Revenue] > 0, DIVIDE ( CALCULATE ( [Revenue], DATESBETWEEN ( dim_date[date], EDATE ( MIN ( dim_date[month_start] ), -2 ), EOMONTH ( MAX ( dim_date[date] ), 0 ) ) ), 3 ) )"),
    (226, R + "Revenue 3M Avg = IF ( NOT ISBLANK ( [Revenue] ), ( [Revenue] + CALCULATE ( [Revenue], DATEADD ( dim_date[date], -1, MONTH ) ) + CALCULATE ( [Revenue], DATEADD ( dim_date[date], -2, MONTH ) ) ) / 3 )"),
    (228, R + "Revenue to Date = VAR d = MAX ( dim_date[date] ) RETURN IF ( [Revenue] > 0, CALCULATE ( [Revenue], FILTER ( ALL ( dim_date ), dim_date[date] <= d ) ) )"),
    (229, R + "Revenue LY to Date = VAR d = CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) ) RETURN CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ), dim_date[date] <= EDATE ( d, -12 ) )\n"
          "YoY % = DIVIDE ( [Revenue], [Revenue LY to Date] ) - 1"),
    (230, R + "Revenue 52W Ago = VAR d = MAX ( dim_date[date] ) - 364 RETURN CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] = d )"),
    (231, "Closing Stock = VAR d = MAX ( fact_stock[count_date] ) RETURN CALCULATE ( SUM ( fact_stock[stock_units] ), fact_stock[count_date] = d )"),
    (232, R + "Share of Selection % = [Revenue] / CALCULATE ( [Revenue], ALLSELECTED ( dim_product ) )"),
    (232, R + "Share of Selection % = [Revenue] / CALCULATE ( [Revenue], ALLSELECTED () )"),
    (233, R + 'Orders = CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = "Completed" )\nAverage Order Value = DIVIDE ( [Revenue], [Orders] )\n'
          'Selected Metric = VAR m = SELECTEDVALUE ( metric_list[metric_name] ) RETURN SWITCH ( m, "Orders", [Orders], "Average Order Value", [Average Order Value], [Revenue] )'),
    (235, R + 'Orders = CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = "Completed" )\ndim_customer[average_order] = AVERAGEX ( FILTER ( RELATEDTABLE ( fact_orders ), fact_orders[status] = "Completed" ), fact_orders[sales_amount] )\n'
          'fact_orders[order_size] = IF ( fact_orders[sales_amount] > RELATED ( dim_customer[average_order] ) * 2, "Large", "Normal" )'),
    (236, R + "Visible Revenue = CALCULATE ( [Revenue], dim_customer[region] IN VALUES ( user_access[region] ) )\nVisible Share % = DIVIDE ( [Visible Revenue], [Revenue] )"),
    (236, R + "Visible Revenue = SUMX ( VALUES ( user_access[region] ), VAR r = user_access[region] RETURN CALCULATE ( [Revenue], dim_customer[region] = r ) )\nVisible Share % = DIVIDE ( [Visible Revenue], [Revenue] )"),
]
REJECTED = [
    (226, R + "Revenue 3M Avg = IF ( [Revenue] > 0, DIVIDE ( CALCULATE ( [Revenue], DATESINPERIOD ( dim_date[date], MAX ( dim_date[date] ), -3, MONTH ) ), 3 ) )"),
    (209, R + "Shipped Revenue = CALCULATE ( [Revenue], ALL ( dim_date ) )"),
    (210, R + "Tagged Revenue = CALCULATE ( [Revenue], ALL ( bridge_customer_tag ) )\nTag Share % = DIVIDE ( [Tagged Revenue], [Revenue] )"),
    (215, R + "Bonus = SUMX ( fact_orders, MAX ( [Revenue] - 100000000, 0 ) * 0.02 )"),
]


@pytest.mark.parametrize(("num", "code"), ACCEPTED, ids=[f"{n}-{i}" for i, (n, _c) in enumerate(ACCEPTED)])
def test_equivalent_answer_is_accepted(num: int, code: str) -> None:
    assert verdict(num, code) is Verdict.AC


@pytest.mark.parametrize(("num", "code"), REJECTED, ids=[f"{n}-{i}" for i, (n, _c) in enumerate(REJECTED)])
def test_wrong_answer_is_rejected(num: int, code: str) -> None:
    assert verdict(num, code) in (Verdict.WA, Verdict.TLE)
