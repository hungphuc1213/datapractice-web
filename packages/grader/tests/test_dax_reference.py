# packages/grader/tests/test_dax_reference.py
"""The DAX summary page (apps/api/app/dax_reference.py): every formula that is not marked "Power BI Desktop only" runs."""

from __future__ import annotations

import datetime as dt
import importlib.util
import sys
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from grader.dax import Model, Visual, evaluate_visual

ROOT = Path(__file__).resolve().parents[3]


def _load(name: str, path: Path) -> Any:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


REF = _load("dax_reference", ROOT / "apps/api/app/dax_reference.py")
BASE = """Revenue = CALCULATE ( SUM ( fact_orders[sales_amount] ), fact_orders[status] = "Completed" )
Target = SUM ( fact_target[target_amount] )
Achievement % = DIVIDE ( [Revenue], [Target] )
"""
FORMULAS = [(s.slug, f) for s in REF.SECTIONS for f in s.formulas]


@cache
def model() -> Model:
    sys.path.insert(0, str(ROOT / "scripts/authoring"))
    import urbancart2

    t = urbancart2.frames(7, 0.15)
    t["fact_stock"] = pd.DataFrame({"day": [dt.date(2026, m, 28) for m in range(1, 7)], "stock_units": [100, 90, 120, 80, 70, 60]})
    tables = {k: v.astype("object").where(v.notna(), None) for k, v in t.items() if k.startswith(("fact", "dim", "bridge", "cost"))}
    for df in tables.values():
        for c in df.columns:
            if df[c].map(lambda v: isinstance(v, pd.Timestamp)).any():
                df[c] = df[c].map(lambda v: v.date() if isinstance(v, pd.Timestamp) else v)
    rels = [("fact_orders", "customer_id", "dim_customer", "customer_id"), ("fact_orders", "product_id", "dim_product", "product_id"),
            ("fact_orders", "channel_id", "dim_channel", "channel_id"), ("fact_orders", "order_date", "dim_date", "date"),
            ("fact_target", "month_start", "dim_date", "date"), ("fact_stock", "day", "dim_date", "date"),
            ("bridge_customer_tag", "customer_id", "dim_customer", "customer_id"), ("bridge_customer_tag", "tag_id", "dim_tag", "tag_id")]
    return Model(tables, rels, ("dim_date", "date"), [("fact_orders", "ship_date", "dim_date", "date")])


@pytest.mark.parametrize(("slug", "f"), FORMULAS, ids=[f"{s.removeprefix('pbii-')}: {f.name}" for s, f in FORMULAS])
def test_formula(slug: str, f: Any) -> None:
    assert f.name_vi and f.use and f.use_vi and bool(f.note) == bool(f.note_vi)
    if f.desktop:
        return
    names = [ln.split(" =")[0] for ln in f.code.splitlines() if " =" in ln and not ln.startswith((" ", "VAR", "RETURN"))]
    names = [n.strip() for n in names]
    code = BASE if not any(n in ("Target", "Achievement %") for n in names) else BASE.splitlines()[0] + "\n"
    shown = names
    if "[" in names[0]:  # a calculated column: show its sum
        shown, code = ["Check"], code + f"Check = SUM ( {names[0]} )\n"
    out = evaluate_visual(model(), code + f.code, Visual(list(f.rows), shown, dict(f.filters), bool(f.rows)))
    assert len(out), f.name
    for col in shown:
        assert out[col].notna().any(), (f.name, out.to_string())


def test_shape() -> None:
    assert len({f.name for _s, f in FORMULAS}) == len(FORMULAS)
    for s in REF.SECTIONS:
        path = ROOT / "problems" / s.slug / "topic.yaml"
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            assert f'title: "{s.title}"' in text and f'title_vi: "{s.title_vi}"' in text


def value(name: str, measure: str, **over: Any) -> Any:
    f = next(f for _s, f in FORMULAS if f.name == name)
    out = evaluate_visual(model(), BASE + f.code + over.get("extra", ""), Visual(over.get("rows", []), [measure], over.get("filters", dict(f.filters))))
    return out.iloc[0][measure] if not over.get("rows") else out


def test_a_few_results_by_hand() -> None:
    o = model().tables["fact_orders"]
    c = o[o.status == "Completed"]
    y = c.order_date.map(lambda d: d.year)
    m = c.order_date.map(lambda d: d.month)
    assert value("Compare an unfinished year fairly", "Revenue LY to Date") == c[(y == 2025) & (m <= 6)].sales_amount.sum()
    by = c[y == 2025].merge(model().tables["dim_product"], on="product_id").groupby("product_name").sales_amount.sum()
    assert value("Revenue of the top N", "Top 5 Revenue") == by.sort_values().tail(5).sum()
    ids = lambda yy: set(o[o.order_date.map(lambda d: d.year) == yy].customer_id)  # noqa: E731
    assert value("Customers who came back", "Returning Customers") == len(ids(2025) & ids(2024))
    assert value("Lost customers", "Lost Customers") == len(ids(2024) - ids(2025))
    first = c.groupby("customer_id").order_date.min()
    assert value("New customers", "New Customers") == first.map(lambda d: d.year == 2025).sum()
    fy = c[c.order_date.map(lambda d: dt.date(2025, 7, 1) <= d <= dt.date(2025, 9, 30))].sales_amount.sum()
    assert value("Fiscal year to date", "Revenue FYTD", filters={"dim_date[year]": [2025], "dim_date[month]": [9]}) == fy
    avg = c[c.order_date.map(lambda d: dt.date(2025, 3, 1) <= d <= dt.date(2025, 5, 31))].sales_amount.sum() / 3
    assert abs(value("Three-month average", "Revenue 3M Avg", filters={"dim_date[year]": [2025], "dim_date[month]": [5]}) - avg) < 1e-6
    assert value("Stock at the end of the period", "Closing Stock", filters={"dim_date[year]": [2026]}) == 60
