# packages/grader/tests/test_pbi.py
"""Power BI course: correct answers written another way must be accepted, classic mistakes must not.

A learner never sees the author's formula, so every exercise is answered here in the ways DAX is commonly written
(SUMX instead of a column, FILTER instead of a boolean filter, VAR / RETURN, DATESYTD instead of TOTALYTD, ...).
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from grader.loader import load_problem_dir
from grader.local import compute_expected, grade_local
from grader.verdict import Verdict

ROOT = Path(__file__).resolve().parents[3] / "problems"
REV = 'Total Revenue = SUM ( fact_orders[sales_amount] )\nRevenue = CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )\n'
ORD = "Total Orders = COUNTROWS ( fact_orders )\n"


EXPECTED: dict[int, dict] = {}


def verdict(num: int, code: str) -> Verdict:
    """First verdict that is not AC over the visible and the hidden test, else AC."""
    folder = next(ROOT.glob(f"pbi-*/pbi-{num}-*"))
    problem = load_problem_dir(folder)
    if num not in EXPECTED:
        EXPECTED[num] = compute_expected(problem)
    results = grade_local(problem, code, expected=EXPECTED[num])
    return next((r.verdict for r in results if r.verdict is not Verdict.AC), Verdict.AC)


ACCEPTED = [
    (110, "Total Revenue = SUMX ( fact_orders, fact_orders[sales_amount] )"),
    (110, "total revenue=sum(fact_orders[sales_amount])"),
    (110, "Total Revenue := SUM('fact_orders'[sales_amount])"),
    (110, "// revenue\nTotal Revenue =\nVAR r = SUM ( fact_orders[sales_amount] )\nRETURN\n    r"),
    (111, 'dim_date[year] = YEAR ( [date] )\ndim_date[quarter] = "Q" & ROUNDUP ( MONTH ( dim_date[date] ) / 3, 0 )\nTotal Revenue = SUM ( fact_orders[sales_amount] )'),
    (111, 'dim_date[year] = YEAR ( dim_date[date] )\ndim_date[quarter] = "Q" & FORMAT ( dim_date[date], "Q" )\nTotal Revenue = SUM ( fact_orders[sales_amount] )'),
    (111, 'dim_date[year] = YEAR ( dim_date[date] )\ndim_date[quarter] = FORMAT ( dim_date[date], "\\QQ" )\nTotal Revenue = SUM ( fact_orders[sales_amount] )'),
    (111, 'dim_date[year] = YEAR ( dim_date[date] )\ndim_date[quarter] = CONCATENATE ( "Q", QUARTER ( dim_date[date] ) )\nTotal Revenue = SUM ( fact_orders[sales_amount] )'),
    (112, "Gross Amount = SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] )"),
    (112, "fact_orders[gross_amount] = [quantity] * [unit_price]\nGross Amount = SUM ( fact_orders[gross_amount] )"),
    (114, "Total Orders = COUNT ( fact_orders[order_id] )\nCustomers = COUNTROWS ( DISTINCT ( fact_orders[customer_id] ) )"),
    (114, "Total Orders = DISTINCTCOUNT ( fact_orders[order_id] )\nCustomers = COUNTROWS ( VALUES ( fact_orders[customer_id] ) )"),
    (114, "Total Orders = COUNTA ( fact_orders[order_id] )\nCustomers = DISTINCTCOUNTNOBLANK ( fact_orders[customer_id] )"),
    (115, "Avg Quantity = AVERAGEX ( fact_orders, fact_orders[quantity] )"),
    (115, "Avg Quantity = DIVIDE ( SUM ( fact_orders[quantity] ), COUNTROWS ( fact_orders ) )"),
    (116, "Total Revenue = SUM(fact_orders[sales_amount])\n" + ORD + "AOV = [Total Revenue] / [Total Orders]"),
    (116, "AOV = AVERAGE ( fact_orders[sales_amount] )"),
    (117, "Margin % = 1 - DIVIDE ( SUM ( fact_orders[cost_amount] ), SUM ( fact_orders[sales_amount] ) )"),
    (118, 'fact_orders[order_size] = IF ( fact_orders[sales_amount] >= 5000000, "Large", IF ( fact_orders[sales_amount] >= 1000000, "Medium", "Small" ) )\n' + ORD + "Total Revenue = SUM ( fact_orders[sales_amount] )"),
    (118, 'fact_orders[order_size] =\nVAR amount = fact_orders[sales_amount]\nRETURN\n    SWITCH ( TRUE (), amount < 1000000, "Small", amount < 5000000, "Medium", "Large" )\n' + ORD + "Total Revenue = SUM ( fact_orders[sales_amount] )"),
    (119, 'Total Revenue = SUM ( fact_orders[sales_amount] )\nRevenue = CALCULATE ( [Total Revenue], FILTER ( fact_orders, fact_orders[status] = "Completed" ) )'),
    (119, 'Total Revenue = SUM ( fact_orders[sales_amount] )\nRevenue = SUMX ( FILTER ( fact_orders, fact_orders[status] = "Completed" ), fact_orders[sales_amount] )'),
    (119, 'Total Revenue = SUM ( fact_orders[sales_amount] )\nRevenue = CALCULATE ( [Total Revenue], KEEPFILTERS ( fact_orders[status] IN { "Completed" } ) )'),
    (119, 'Total Revenue = SUM ( fact_orders[sales_amount] )\nRevenue = CALCULATE ( SUM ( fact_orders[sales_amount] ), FILTER ( ALL ( fact_orders[status] ), fact_orders[status] = "Completed" ) )'),
    (119, 'Total Revenue = SUM ( fact_orders[sales_amount] )\nRevenue = SUMX ( fact_orders, IF ( fact_orders[status] = "Completed", fact_orders[sales_amount] ) )'),
    (120, 'App Revenue = CALCULATE ( SUM ( fact_orders[sales_amount] ), fact_orders[status] = "Completed", dim_channel[channel_name] = "App" )'),
    (120, REV + 'App Revenue = CALCULATE ( [Revenue], FILTER ( dim_channel, dim_channel[channel_name] = "App" ) )'),
    (120, 'App Revenue = CALCULATE ( SUM ( fact_orders[sales_amount] ), FILTER ( fact_orders, fact_orders[status] = "Completed" && RELATED ( dim_channel[channel_name] ) = "App" ) )'),
    (121, 'Cancellation Rate = DIVIDE ( CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = "Cancelled" ), COUNTROWS ( fact_orders ) )'),
    (121, 'Cancellation Rate = DIVIDE ( COUNTROWS ( FILTER ( fact_orders, fact_orders[status] = "Cancelled" ) ), COUNTROWS ( fact_orders ), 0 )'),
    (121, 'Cancellation Rate =\nVAR cancelled = CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = "Cancelled" )\nVAR total = COUNTROWS ( fact_orders )\nRETURN DIVIDE ( cancelled, total )'),
    (121, 'Cancellation Rate = AVERAGEX ( fact_orders, IF ( fact_orders[status] = "Cancelled", 1, 0 ) )'),
    (122, REV + "Revenue % of Total = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_product[category] ) ) )"),
    (122, REV + "Revenue % of Total = DIVIDE ( [Revenue], CALCULATE ( [Revenue], REMOVEFILTERS ( dim_product ) ) )"),
    (122, REV + "Revenue % of Total = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALLSELECTED ( dim_product[category] ) ) )"),
    (122, REV + "Revenue % of Total = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL () ) )"),
    (123, REV + "Region % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], REMOVEFILTERS ( dim_customer[region] ) ) )"),
    (123, REV + "Region % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer ) ) )"),
    (123, REV + "Region % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALLSELECTED () ) )"),
    (123, REV + "Region % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALLEXCEPT ( fact_orders, dim_date[year] ) ) )"),
    (124, REV + "Channel % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_channel[channel_name] ) ) )"),
    (124, REV + "Channel % = VAR a = CALCULATE ( [Revenue], ALLSELECTED ( dim_channel ) ) RETURN DIVIDE ( [Revenue], a )"),
    (125, REV + "Revenue YTD = CALCULATE ( [Revenue], DATESYTD ( dim_date[date] ) )"),
    (125, REV + 'Revenue YTD = TOTALYTD ( [Revenue], dim_date[date], "12-31" )'),
    (125, REV + "Revenue YTD = TOTALYTD ( [Revenue], 'dim_date'[date] )"),
    (126, REV + "Revenue LY = CALCULATE ( [Revenue], DATEADD ( dim_date[date], -1, YEAR ) )"),
    (126, REV + "Revenue LY = CALCULATE ( [Revenue], DATEADD ( dim_date[date], -12, MONTH ) )"),
    (126, REV + "Revenue LY = CALCULATE ( [Revenue], PARALLELPERIOD ( dim_date[date], -12, MONTH ) )"),
    (127, REV + "Revenue YoY % =\nVAR ly = CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )\nRETURN DIVIDE ( [Revenue] - ly, ly )"),
    (127, REV + "Revenue LY = CALCULATE ( [Revenue], PREVIOUSYEAR ( dim_date[date] ) )\nRevenue YoY % = DIVIDE ( [Revenue] - [Revenue LY], [Revenue LY] )"),
    (128, "Total Revenue = SUM ( fact_orders[sales_amount] )\nAll Categories = CALCULATE ( [Total Revenue], REMOVEFILTERS ( dim_product ) )\nCategory Share = [Total Revenue] / [All Categories]"),
    (129, 'Revenue = CALCULATE ( SUM ( fact_orders[sales_amount] ), fact_orders[status] = "Completed" )\nCompleted Orders = CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = "Completed" )\nAOV (Completed) = [Revenue] / [Completed Orders]\nMargin % (Completed) = CALCULATE ( DIVIDE ( SUM ( fact_orders[sales_amount] ) - SUM ( fact_orders[cost_amount] ), SUM ( fact_orders[sales_amount] ) ), fact_orders[status] = "Completed" )'),
    (131, REV + "City % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer ) ) )"),
]

REJECTED = [
    # 2024 has no last year: BLANK - 1 = -1, so Power BI shows -100% on that row as well.
    (127, REV + "Revenue LY = CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )\nRevenue YoY % = DIVIDE ( [Revenue], [Revenue LY] ) - 1"),
    (113, "Total Revenue = 3235677000"),
    (116, "AOV = 1091659"),
    (121, 'Cancellation Rate = DIVIDE ( CALCULATE ( COUNTROWS ( fact_orders ), fact_orders[status] = "Cancelled" ), COUNTROWS ( fact_orders ) ) * 100'),
    (122, REV + "Revenue % of Total = DIVIDE ( [Revenue], [Revenue] )"),
    (123, REV + "Region % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( fact_orders ) ) )"),
    (126, REV + "Revenue LY = CALCULATE ( [Revenue], DATEADD ( dim_date[date], -1, MONTH ) )"),
    (126, REV + "Revenue LY = CALCULATE ( [Revenue], PREVIOUSMONTH ( dim_date[date] ) )"),
    (125, REV + 'Revenue YTD = TOTALYTD ( [Revenue], dim_date[date], "6-30" )'),
    # ALLSELECTED keeps the slicer category = Fashion, so the share would be 100% on every row.
    (128, "Total Revenue = SUM ( fact_orders[sales_amount] )\nAll Categories = CALCULATE ( [Total Revenue], ALLSELECTED ( dim_product[category] ) )\nCategory Share = DIVIDE ( [Total Revenue], [All Categories] )"),
]


@pytest.mark.parametrize(("num", "code"), ACCEPTED, ids=lambda v: str(v)[-60:] if isinstance(v, str) else str(v))
def test_equivalent_dax_is_accepted(num: int, code: str) -> None:
    assert verdict(num, code) is Verdict.AC


@pytest.mark.parametrize(("num", "code"), REJECTED, ids=lambda v: str(v)[-60:] if isinstance(v, str) else str(v))
def test_wrong_dax_is_rejected(num: int, code: str) -> None:
    assert verdict(num, code) is Verdict.WA


def _steps(num: int) -> list[dict]:
    folder = next(ROOT.glob(f"pbi-*/pbi-{num}-*"))
    return json.loads((folder / "solution.txt").read_text(encoding="utf-8"))["steps"]


def test_power_query_steps_in_another_order() -> None:
    steps = _steps(105)  # clean the status before removing duplicates: same rows
    by = {s["op"]: s for s in steps}
    order = ["source", "trim", "capitalize_each_word", "remove_duplicates", "filter_rows", "choose_columns"]
    assert set(order) == set(by)
    assert verdict(105, json.dumps({"steps": [by[o] for o in order]})) is Verdict.AC
    bad = ["source", "filter_rows", "trim", "capitalize_each_word", "remove_duplicates", "choose_columns"]
    assert verdict(105, json.dumps({"steps": [by[o] for o in bad]})) is Verdict.WA


def test_auto_date_hierarchy_gets_a_useful_message() -> None:
    problem = load_problem_dir(next(ROOT.glob("pbi-*/pbi-111-*")))
    code = "dim_date[year] = dim_date[date].[Year]\ndim_date[quarter] = \"Q1\"\nTotal Revenue = SUM ( fact_orders[sales_amount] )"
    result = grade_local(problem, code, tests=["visible"])[0]
    assert result.verdict is Verdict.CE
    assert "YEAR(...)" in str(result.error)
