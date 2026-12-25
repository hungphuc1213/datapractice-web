# scripts/authoring/gen_pbi_screens.py
"""Power BI project (.pbip) of the fictional UrbanCart shop, used ONLY to take the real Power BI Desktop
screenshots of the Power BI course (apps/web/public/pbi/*.png).

    python scripts/authoring/gen_pbi_screens.py        # writes build/pbi-screens/UrbanCart.pbip
    open it in Power BI Desktop, press Refresh, then capture the pages

One report page per exercise ("110".."131") and per quiz picture ("q-..."), Model view and the Power Query
queries (raw files, loading disabled) come from the same project. Data: the public (visible) data of the exercises.
"""
from __future__ import annotations

import json
import shutil
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "build" / "pbi-screens"
DATA = OUT / "data"
SCH = "https://developer.microsoft.com/json-schemas/fabric/item/"
DAXP = ROOT / "problems/pbi-dax-basics/pbi-113-total-revenue-measure/data/visible"
PQ = ROOT / "problems/pbi-power-query"

T = {"s": ("string", "type text", "none"), "i": ("int64", "Int64.Type", "none"), "n": ("int64", "Int64.Type", "sum"), "d": ("dateTime", "type date", "none")}
TABLES = {
    "fact_orders": dict(order_id="s", order_date="d", ship_date="d", customer_id="s", product_id="s", channel_id="i", quantity="n",
                        unit_price="n", discount_pct="n", status="s", sales_amount="n", cost_amount="n"),
    "dim_customer": dict(customer_id="s", full_name="s", gender="s", birth_year="i", city="s", region="s", segment="s", signup_date="d"),
    "dim_product": dict(product_id="s", product_name="s", category="s", subcategory="s", brand="s", unit_cost="n", list_price="n"),
    "dim_channel": dict(channel_id="i", channel_name="s"),
    "dim_date": dict(date="d", year="i", quarter="s", month="i", month_name="s"),
    # No relationship on purpose: the "every row shows the same total" quiz picture.
    "customer_list": dict(customer_id="s", full_name="s", region="s"),
}
CALC_COLS = {
    "gross_amount": ("int64", "#,0", "fact_orders[quantity] * fact_orders[unit_price]", "sum"),
    "order_size": ("string", None, 'SWITCH ( TRUE (), fact_orders[sales_amount] >= 5000000, "Large", fact_orders[sales_amount] >= 1000000, "Medium", "Small" )', "none"),
}
N, P1 = "#,0", "0.0%"
MEASURES = {
    "Total Revenue": ("SUM ( fact_orders[sales_amount] )", N),
    "Revenue": ('CALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )', N),
    "Gross Amount": ("SUM ( fact_orders[gross_amount] )", N),
    "Total Orders": ("COUNTROWS ( fact_orders )", N),
    "Customers": ("DISTINCTCOUNT ( fact_orders[customer_id] )", N),
    "Avg Quantity": ("AVERAGE ( fact_orders[quantity] )", "0.00"),
    "AOV": ("DIVIDE ( [Total Revenue], [Total Orders] )", N),
    "Total Cost": ("SUM ( fact_orders[cost_amount] )", N),
    "Margin %": ("DIVIDE ( [Total Revenue] - [Total Cost], [Total Revenue] )", P1),
    "App Revenue": ('CALCULATE ( [Revenue], dim_channel[channel_name] = "App" )', N),
    "Cancelled Orders": ('CALCULATE ( [Total Orders], fact_orders[status] = "Cancelled" )', N),
    "Cancellation Rate": ("DIVIDE ( [Cancelled Orders], [Total Orders] )", P1),
    "Revenue % of Total": ("DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_product ) ) )", P1),
    "Region %": ("DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[region] ) ) )", P1),
    "Channel %": ("DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_channel ) ) )", P1),
    "City %": ("DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[city] ) ) )", P1),
    "Revenue YTD": ("TOTALYTD ( [Revenue], dim_date[date] )", N),
    "Revenue LY": ("CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )", N),
    "Revenue YoY %": ("DIVIDE ( [Revenue] - [Revenue LY], [Revenue LY] )", P1),
    "All Categories": ("CALCULATE ( [Total Revenue], ALL ( dim_product[category] ) )", N),
    "Category Share": ("DIVIDE ( [Total Revenue], [All Categories] )", P1),
    "Completed Orders": ('CALCULATE ( [Total Orders], fact_orders[status] = "Completed" )', N),
    "Completed Cost": ('CALCULATE ( SUM ( fact_orders[cost_amount] ), fact_orders[status] = "Completed" )', N),
    "AOV (Completed)": ("DIVIDE ( [Revenue], [Completed Orders] )", N),
    "Average Order Value": ("DIVIDE ( [Revenue], [Total Orders] )", N),
    "Margin % (Completed)": ("DIVIDE ( [Revenue] - [Completed Cost], [Revenue] )", P1),
    "Revenue All Regions": ("CALCULATE ( [Revenue], ALL ( dim_customer[region] ) )", N),
}
RELS = [("fact_orders.customer_id", "dim_customer.customer_id"), ("fact_orders.product_id", "dim_product.product_id"),
        ("fact_orders.channel_id", "dim_channel.channel_id"), ("fact_orders.order_date", "dim_date.date")]


def guid(name: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "urbancart/" + name))


def write(path: Path, content: str | dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content if isinstance(content, str) else json.dumps(content, indent=2), encoding="utf-8", newline="\n")


def csv_m(file: str, folder: Path = DATA) -> str:
    return f'Csv.Document(File.Contents("{folder / file}"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv])'


def source_m(file: str, cols: dict[str, str]) -> list[str]:
    types = ", ".join(f'{{"{c}", {T[t][1]}}}' for c, t in cols.items())
    keep = ", ".join(f'"{c}"' for c in cols)
    return [f"Source = {csv_m(file)}", '#"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true])',
            f'#"Removed Other Columns" = Table.SelectColumns(#"Promoted Headers", {{{keep}}})',
            f'#"Changed Type" = Table.TransformColumnTypes(#"Removed Other Columns", {{{types}}}, "en-US")']


def let(steps: list[str], ind: str) -> str:
    last = steps[-1].split(" = ")[0]
    body = ",\n".join(f"{ind}    {s}" for s in steps)
    return f"{ind}let\n{body}\n{ind}in\n{ind}    {last}"


def model() -> None:
    d = OUT / "UrbanCart.SemanticModel"
    write(d / "definition.pbism", {"version": "4.2", "settings": {}})
    write(d / ".platform", {"$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json",
                            "metadata": {"type": "SemanticModel", "displayName": "UrbanCart"}, "config": {"version": "2.0", "logicalId": guid("model")}})
    write(d / "definition/database.tmdl", "database\n\tcompatibilityLevel: 1600\n")
    refs = "\n".join(f"ref table {t}" for t in TABLES)
    write(d / "definition/model.tmdl", "model Model\n\tculture: en-US\n\tdefaultPowerBIDataSourceVersion: powerBI_V3\n\tsourceQueryCulture: en-US\n"
          f"\nannotation __PBI_TimeIntelligenceEnabled = 0\n\n{refs}\n")
    write(d / "definition/relationships.tmdl", "\n".join(f"relationship {guid(a)}\n\tfromColumn: {a}\n\ttoColumn: {b}\n" for a, b in RELS))
    for t, cols in TABLES.items():
        L = [f"table {t}"] + (["\tdataCategory: Time"] if t == "dim_date" else []) + [""]
        if t == "fact_orders":
            for m, (expr, fmt) in MEASURES.items():
                L += [f"\tmeasure '{m}' = {expr}", f"\t\tformatString: {fmt}", ""]
        for c, k in cols.items():
            dt, _, agg = T[k]
            L += [f"\tcolumn {c}"] + (["\t\tisKey"] if (t, c) == ("dim_date", "date") else []) + [f"\t\tdataType: {dt}"]
            L += (["\t\tformatString: yyyy-mm-dd"] if k == "d" else ["\t\tformatString: #,0"] if k == "n" else ["\t\tformatString: 0"] if k == "i" else [])
            L += [f"\t\tsummarizeBy: {agg}", f"\t\tsourceColumn: {c}", ""]
        if t == "fact_orders":
            for c, (dt, fmt, expr, agg) in CALC_COLS.items():
                L += [f"\tcolumn {c} = {expr}", f"\t\tdataType: {dt}"] + ([f"\t\tformatString: {fmt}"] if fmt else []) + [f"\t\tsummarizeBy: {agg}", ""]
        file = "dim_customer.csv" if t == "customer_list" else f"{t}.csv"
        L += [f"\tpartition {t} = m", "\t\tmode: import", "\t\tsource =", let(source_m(file, cols), "\t\t\t\t"), ""]
        write(d / f"definition/tables/{t}.tmdl", "\n".join(L))
    # Raw files for the Power Query pictures: queries without loading.
    raw = {
        "orders_raw": ("orders_raw.csv", dict(order_id="s", order_date="d", ship_date="d", customer_id="s", product_id="s", channel_id="i", quantity="i", unit_price="i", discount_pct="i", status="s"), []),
        "orders_2025_q4": ("orders_2025_q4.csv", dict(order_id="s", order_date="d", ship_date="d", customer_id="s", product_id="s", channel_id="i", quantity="i", unit_price="i", discount_pct="i", status="s"), []),
        "customers_raw": ("customers_raw.csv", dict(customer_id="s", full_name="s", gender="s", birth_year="i", city="s", segment="s", signup_date="d"), []),
        "products": ("products.csv", dict(product_id="s", product_name="s", category="s", subcategory="s", brand="s", unit_cost="i", list_price="i"), []),
        "orders_one_per_customer": ("orders_raw.csv", dict(order_id="s", order_date="d", customer_id="s", product_id="s", quantity="i", status="s"),
                                    ['#"Removed Duplicates" = Table.Distinct(#"Changed Type", {"customer_id"})']),
        "customers_clean": ("customers_raw.csv", dict(customer_id="s", full_name="s", city="s", segment="s"),
                            ['#"Trimmed Text" = Table.TransformColumns(#"Changed Type", {{"full_name", Text.Trim, type text}})',
                             '#"Capitalized Each Word" = Table.TransformColumns(#"Trimmed Text", {{"full_name", Text.Proper, type text}})',
                             '#"Replaced Value" = Table.ReplaceValue(#"Capitalized Each Word", "Hanoi", "Ha Noi", Replacer.ReplaceValue, {"city"})']),
    }
    L = []
    for q, (file, cols, extra) in raw.items():
        steps = source_m(file, cols)
        del steps[2]
        if len(cols) < 7:
            steps = source_m(file, cols)
        else:
            steps[2] = steps[2].replace("Removed Other Columns", "Promoted Headers")
        L += [f"expression {q} =", let(steps + extra, "\t\t"), f"\tlineageTag: {guid(q)}", "", "\tannotation PBI_ResultType = Table", ""]
    O = '#"Changed Type"'
    keep_dup = ('#"Kept Duplicates" = Table.Sort(Table.Join(#"Changed Type", "order_id", Table.RenameColumns(Table.SelectRows(Table.Group(#"Changed Type", {"order_id"}, '
                '{{"Count", Table.RowCount, Int64.Type}}), each [Count] > 1), {{"order_id", "k"}}), "k"), {{"order_id", Order.Ascending}})')
    derived = {
        "orders_missing_discount": ("orders_raw", ['#"Filtered Rows" = Table.SelectRows(Source, each [discount_pct] = null)']),
        "orders_duplicates": ("orders_raw", [keep_dup.replace(O, "Source"), '#"Removed Columns" = Table.RemoveColumns(#"Kept Duplicates", {"k", "Count"})']),
        "orders_status_check": ("orders_raw", ['#"Grouped Rows" = Table.Group(Source, {"status"}, {{"Count", each Table.RowCount(_), Int64.Type}})']),
        "orders_q4_with_category": ("orders_2025_q4", ['#"Removed Columns" = Table.SelectColumns(Source, {"order_id", "order_date", "product_id", "quantity"})',
                                    '#"Merged Queries" = Table.NestedJoin(#"Removed Columns", {"product_id"}, products, {"product_id"}, "products", JoinKind.LeftOuter)']),
        "orders_all_files": ("orders_raw", ['#"Appended Query" = Table.Combine({Source, orders_2025_q4})']),
    }
    for q, (src, steps) in derived.items():
        L += [f"expression {q} =", let([f"Source = {src}"] + steps, "\t\t"), f"\tlineageTag: {guid(q)}", "", "\tannotation PBI_ResultType = Table", ""]
    L += ["expression orders_from_colleague =", let([f'Source = {csv_m("orders.csv", Path("C:/UrbanCart/reports"))}',
          '#"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true])'], "\t\t"), f"\tlineageTag: {guid('bad')}", "", "\tannotation PBI_ResultType = Table", ""]
    write(d / "definition/expressions.tmdl", "\n".join(L))


    boxes = {"fact_orders": (420, 170, 330), "dim_customer": (30, 20, 250), "dim_product": (30, 330, 250), "dim_channel": (890, 20, 130), "dim_date": (890, 330, 220), "customer_list": (1230, 20, 170)}
    write(d / "diagramLayout.json", {"version": "1.1.0", "diagrams": [{"ordinal": 0, "scrollPosition": {"x": 0, "y": 0}, "nodes": [
        {"location": {"x": x, "y": y}, "nodeIndex": t, "size": {"height": h, "width": 234}, "zIndex": i} for i, (t, (x, y, h)) in enumerate(boxes.items())],
        "name": "All tables", "zoomValue": 75, "pinKeyFieldsToTop": True, "showExtraHeaderInfo": False, "hideKeyFieldsWhenCollapsed": False, "tablesLocked": False}],
        "selectedDiagram": "All tables", "defaultDiagram": "All tables"})


# ------------------------------------------------------------------ report
def fld(ref: str) -> dict:
    """'dim_date[year]' = column, 'Revenue' = measure (all measures live in fact_orders)."""
    if "[" in ref:
        t, c = ref[:-1].split("[")
        return {"field": {"Column": {"Expression": {"SourceRef": {"Entity": t}}, "Property": c}}, "queryRef": f"{t}.{c}", "nativeQueryRef": c}
    return {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "fact_orders"}}, "Property": ref}}, "queryRef": f"fact_orders.{ref}", "nativeQueryRef": ref}


def lit(v: object) -> dict:
    return {"expr": {"Literal": {"Value": v}}}


def color(hex_: str) -> dict:
    return {"solid": {"color": lit(f"'{hex_}'")}}


def vis(kind: str, box: tuple, roles: dict[str, list[str]], title: str | None = None, pick: object = None, sort: tuple | None = None, objects: dict | None = None) -> dict:
    x, y, w, h = (round(b * 0.75) for b in box)  # designed on 1280x720, page is 960x540: bigger text in the pictures
    v: dict = {"visualType": kind, "query": {"queryState": {r: {"projections": [fld(f) for f in fs]} for r, fs in roles.items()}}, "drillFilterOtherVisuals": True}
    obj = dict(objects or {})
    if kind in ("tableEx", "pivotTable"):
        for k in ("values", "columnHeaders", "total" if kind == "tableEx" else "rowHeaders", *(("subTotals",) if kind == "pivotTable" else ())):
            obj.setdefault(k, [{"properties": {"fontSize": lit("14D")}}] if k != "subTotals" else [{"properties": {"rowSubtotals": lit("true")}}])
    if kind == "slicer":
        obj["data"] = [{"properties": {"mode": lit("'Basic'")}}]
        if pick is not None:
            t, c = roles["Values"][0][:-1].split("[")
            val = f"{pick}L" if isinstance(pick, int) else f"'{pick}'"
            obj["general"] = [{"properties": {"filter": {"filter": {"Version": 2, "From": [{"Name": "x", "Entity": t, "Type": 0}], "Where": [{"Condition": {"In": {
                "Expressions": [{"Column": {"Expression": {"SourceRef": {"Source": "x"}}, "Property": c}}], "Values": [[{"Literal": {"Value": val}}]]}}}]}}}}]
    if kind.startswith(("clustered", "line")):
        for ax in ("categoryAxis", "valueAxis"):
            props = obj.setdefault(ax, [{"properties": {}}])[0]["properties"]
            props.update(fontSize=lit("12D"), labelColor=color("#252423"))
        if "labels" in obj:
            obj["labels"][0]["properties"].update(fontSize=lit("12D"), color=color("#252423"))
        obj["legend"] = [{"properties": {"fontSize": lit("12D"), "labelColor": color("#252423")}}]
    if kind == "pieChart":
        obj["labels"] = [{"properties": {"fontSize": lit("11D"), "color": color("#252423")}}]
    if kind == "card":
        obj["labels"] = [{"properties": {"labelDisplayUnits": lit("1D"), "fontSize": lit("20D")}}]
        obj["categoryLabels"] = [{"properties": {"fontSize": lit("12D"), "color": color("#252423")}}]
    if kind == "slicer":
        obj["items"] = [{"properties": {"textSize": lit("12D"), "fontColor": color("#252423")}}]
        obj["header"] = [{"properties": {"textSize": lit("12D"), "fontColor": color("#252423")}}]
    if obj:
        v["objects"] = json.loads(json.dumps(obj))
    if sort:
        f = fld(sort[0])
        v["query"]["sortDefinition"] = {"sort": [{"field": f["field"], "direction": sort[1]}], "isDefaultSort": False}
    if title:
        v["visualContainerObjects"] = {"title": [{"properties": {"show": lit("true"), "text": lit(f"'{title}'"), "fontSize": lit("14D"), "fontColor": color("#252423")}}]}
    return {"position": {"x": x, "y": y, "z": 0, "width": w, "height": h, "tabOrder": 0}, "visual": v}


LABELS = {"labels": [{"properties": {"show": lit("true")}}]}
Y, M, REG, CAT, CITY, CH = "dim_date[year]", "dim_date[month]", "dim_customer[region]", "dim_product[category]", "dim_customer[city]", "dim_channel[channel_name]"


def exercise(rows: list[str], values: list[str], filters: dict[str, object] | None = None) -> list[dict]:
    out, x = [], 30
    for f, v in (filters or {}).items():
        out.append(vis("slicer", (x, 30, 220, 260), {"Values": [f]}, pick=v))
        x += 240
    if not rows:
        w = 235
        return out + [vis("card", (x + i * (w + 10), 30, w, 170), {"Values": [m]}) for i, m in enumerate(values)]
    return out + [vis("tableEx", (x, 30, min(1220 - x, 190 * (len(rows) + len(values)) + 40), 660), {"Values": rows + values}, sort=(rows[0], "Ascending"))]


PAGES: dict[str, list[dict]] = {
    "110": exercise([REG], ["Total Revenue"]),
    "111": exercise([Y, "dim_date[quarter]"], ["Total Revenue"]),
    "112": exercise([Y], ["Gross Amount"]),
    "113": exercise([CH], ["Total Revenue"]),
    "114": exercise([Y], ["Total Orders", "Customers"]),
    "115": exercise([CAT], ["Avg Quantity"]),
    "116": exercise([Y], ["AOV"]),
    "117": exercise([CAT], ["Margin %"]),
    "118": exercise(["fact_orders[order_size]"], ["Total Orders", "Total Revenue"]),
    "119": exercise([Y], ["Total Revenue", "Revenue"]),
    "120": exercise([Y], ["App Revenue"]),
    "121": exercise([CH], ["Cancellation Rate"]),
    "122": exercise([CAT], ["Revenue % of Total"]),
    "123": exercise([REG], ["Region %"], {Y: 2025}),
    "124": exercise([CH], ["Channel %"], {Y: 2025}),
    "125": exercise([Y, M], ["Revenue", "Revenue YTD"]),
    "126": exercise([M], ["Revenue", "Revenue LY"], {Y: 2025}),
    "127": exercise([Y], ["Revenue YoY %"]),
    "128": exercise([M], ["Total Revenue", "All Categories", "Category Share"], {Y: 2025, CAT: "Fashion"}),
    "129": exercise([], ["Revenue", "Completed Orders", "AOV (Completed)", "Margin % (Completed)"], {Y: 2025}),
    "130": exercise([M], ["Revenue", "Revenue LY", "Revenue YoY %"], {Y: 2025}),
    "131": exercise([CITY], ["Revenue", "City %"], {Y: 2025}),
    "q-same-total": [vis("tableEx", (30, 30, 620, 420), {"Values": ["customer_list[region]", "Total Revenue"]})],
    "q-months": [vis("clusteredColumnChart", (30, 30, 1220, 640), {"Category": ["dim_date[month_name]"], "Y": ["Revenue"]}, "Revenue by month", sort=("dim_date[month_name]", "Ascending"))],
    "q-size-slicer": [vis("slicer", (30, 30, 260, 260), {"Values": ["fact_orders[order_size]"]}, pick="Large"),
                      vis("clusteredBarChart", (320, 30, 930, 640), {"Category": [CAT], "Y": ["Total Revenue"]}, "Total Revenue by category", objects=LABELS)],
    "q-all-regions": [vis("slicer", (30, 30, 220, 260), {"Values": [Y]}, pick=2025),
                      vis("tableEx", (280, 30, 900, 420), {"Values": [REG, "Revenue", "Revenue All Regions", "Region %"]})],
    "q-ly-blank": [vis("tableEx", (30, 30, 1000, 420), {"Values": [Y, "Revenue", "Revenue LY", "Revenue YoY %"]})],
    "q-line": [vis("lineChart", (30, 30, 1220, 640), {"Category": [M], "Series": [Y], "Y": ["Revenue"]}, "Revenue by month and year", objects={"categoryAxis": [{"properties": {"axisType": lit("'Categorical'")}}]})],
    "q-pie-bar": [vis("pieChart", (20, 30, 610, 640), {"Category": [CITY], "Y": ["Revenue"]}, "A. Revenue by city"),
                  vis("clusteredBarChart", (650, 30, 610, 640), {"Category": [CITY], "Y": ["Revenue"]}, "B. Revenue by city", sort=("Revenue", "Descending"), objects=LABELS)],
    "q-slicers": [vis("slicer", (30, 30, 240, 260), {"Values": [Y]}, pick=2025), vis("slicer", (30, 310, 240, 360), {"Values": [CAT]}, pick="Fashion"),
                  vis("card", (300, 30, 460, 260), {"Values": ["Total Orders"]}), vis("card", (790, 30, 460, 260), {"Values": ["Total Revenue"]}),
                  vis("clusteredColumnChart", (300, 310, 950, 360), {"Category": [CH], "Y": ["Total Orders"]}, "Total Orders by channel", objects=LABELS)],
    "q-interactions": [vis("clusteredColumnChart", (30, 30, 610, 640), {"Category": [REG], "Y": ["Total Revenue"]}, "Total Revenue by region"),
                       vis("card", (680, 80, 570, 230), {"Values": ["Total Orders"]}), vis("clusteredBarChart", (680, 370, 570, 300), {"Category": [CAT], "Y": ["Total Revenue"]}, "Total Revenue by category")],
    "q-cross-filter": [vis("clusteredColumnChart", (30, 80, 700, 590), {"Category": [Y], "Y": ["Total Revenue"]}, "Total Revenue by year", objects={"categoryAxis": [{"properties": {"axisType": lit("'Categorical'")}}]}),
                       vis("card", (780, 80, 460, 260), {"Values": ["Total Orders"]})],
    "q-dashboard": [vis("slicer", (20, 20, 180, 150), {"Values": [Y]}, pick=2025),
                    *[vis("card", (215 + i * 262, 20, 250, 150), {"Values": [m]}) for i, m in enumerate(["Revenue", "Completed Orders", "AOV (Completed)", "Margin % (Completed)"])],
                    vis("lineChart", (20, 190, 1240, 240), {"Category": [M], "Y": ["Revenue", "Revenue LY"]}, "Revenue vs last year by month", objects={"categoryAxis": [{"properties": {"axisType": lit("'Categorical'")}}]}),
                    vis("clusteredBarChart", (20, 450, 610, 250), {"Category": [CITY], "Y": ["Revenue"]}, "Revenue by city", sort=("Revenue", "Descending")),
                    vis("clusteredBarChart", (650, 450, 610, 250), {"Category": [CAT], "Y": ["Revenue"]}, "Revenue by category", sort=("Revenue", "Descending"))],
    "q-aov": [vis("slicer", (30, 30, 220, 220), {"Values": [Y]}, pick=2025),
              *[vis("card", (280 + (i % 2) * 480, 30 + (i // 2) * 240, 460, 220), {"Values": [m]}) for i, m in enumerate(["Revenue", "Total Orders", "Completed Orders", "Average Order Value"])]],
    "q-kpi-bottom": [vis("clusteredBarChart", (30, 20, 610, 440), {"Category": [CITY], "Y": ["Revenue"]}, "Revenue by city"),
                     vis("pieChart", (660, 20, 590, 440), {"Category": [CAT], "Y": ["Revenue"]}, "Revenue by category"),
                     *[vis("card", (30 + i * 410, 500, 390, 180), {"Values": [m]}) for i, m in enumerate(["Revenue", "Completed Orders", "Margin % (Completed)"])]],
}


def report() -> None:
    d = OUT / "UrbanCart.Report"
    write(OUT / "UrbanCart.pbip", {"$schema": "https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json", "version": "1.0",
                                   "artifacts": [{"report": {"path": "UrbanCart.Report"}}], "settings": {"enableAutoRecovery": False}})
    write(d / "definition.pbir", {"$schema": SCH + "report/definitionProperties/2.0.0/schema.json", "version": "4.0", "datasetReference": {"byPath": {"path": "../UrbanCart.SemanticModel"}}})
    write(d / ".platform", {"$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json",
                            "metadata": {"type": "Report", "displayName": "UrbanCart"}, "config": {"version": "2.0", "logicalId": guid("report")}})
    D = SCH + "report/definition/"
    write(d / "definition/version.json", {"$schema": D + "versionMetadata/1.0.0/schema.json", "version": "2.0.0"})
    write(d / "definition/report.json", {"$schema": D + "report/1.0.0/schema.json", "layoutOptimization": "None", "themeCollection": {}})
    write(d / "definition/pages/pages.json", {"$schema": D + "pagesMetadata/1.0.0/schema.json", "pageOrder": list(PAGES), "activePageName": next(iter(PAGES))})
    for name, visuals in PAGES.items():
        write(d / f"definition/pages/{name}/page.json", {"$schema": D + "page/1.0.0/schema.json", "name": name, "displayName": name.removeprefix("q-"), "displayOption": "FitToPage", "height": 540, "width": 960})
        for i, v in enumerate(visuals):
            v["position"].update(z=i * 1000, tabOrder=i * 1000)
            write(d / f"definition/pages/{name}/visuals/v{i + 1}/visual.json", {"$schema": D + "visualContainer/1.0.0/schema.json", "name": f"v{i + 1}", **v})


def main() -> None:
    for sub in ("UrbanCart.Report", "UrbanCart.SemanticModel"):
        if (OUT / sub).exists():
            shutil.rmtree(OUT / sub)
    DATA.mkdir(parents=True, exist_ok=True)
    for f in [*DAXP.glob("*.csv"), *PQ.glob("*/data/visible/*.csv")]:
        shutil.copy(f, DATA / f.name)
    model()
    report()
    print(f"{len(PAGES)} pages -> {OUT / 'UrbanCart.pbip'}")


if __name__ == "__main__":
    main()
