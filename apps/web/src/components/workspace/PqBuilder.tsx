// apps/web/src/components/workspace/PqBuilder.tsx
// Power Query step builder (Power BI course, decision 2026-12-16): replaces the code editor of a pbi problem in
// "pq" mode. Learners add steps like in the Power Query Editor ribbon; the code is JSON {"steps": [...]}, replayed by
// packages/grader/grader/powerquery.py (Run shows the resulting table, Submit grades it).
"use client";

import { useMemo } from "react";
import { ArrowDown, ArrowUp, Plus, Trash2 } from "lucide-react";
import clsx from "clsx";
import { useI18n, type Key } from "@/lib/i18n";

export type Step = Record<string, unknown> & { op: string };
type Schema = Record<string, Record<string, string>>;

export const PQ_OPS = [
  "choose_columns",
  "remove_columns",
  "rename_column",
  "change_type",
  "filter_rows",
  "replace_values",
  "trim",
  "clean",
  "lowercase",
  "uppercase",
  "capitalize_each_word",
  "remove_duplicates",
  "fill_down",
  "split_column",
  "add_custom_column",
  "add_conditional_column",
  "merge_queries",
  "append_queries",
  "group_by",
] as const;

const CONDITIONS = [
  "equals",
  "not_equals",
  "contains",
  "not_contains",
  "begins_with",
  "ends_with",
  "greater_than",
  "greater_or_equal",
  "less_than",
  "less_or_equal",
  "is_null",
  "is_not_null",
];
const TYPES = ["text", "whole_number", "decimal", "date"];
const JOINS = ["left_outer", "inner", "left_anti", "right_outer", "full_outer"];
const AGGS = ["sum", "average", "min", "max", "count_rows", "count_distinct"];
const MULTI_COLUMN_OPS = new Set([
  "choose_columns",
  "remove_columns",
  "trim",
  "clean",
  "lowercase",
  "uppercase",
  "capitalize_each_word",
  "remove_duplicates",
  "fill_down",
]);

export function parseSteps(code: string): Step[] {
  try {
    const data = JSON.parse(code || "{}");
    const steps = Array.isArray(data) ? data : data?.steps;
    return Array.isArray(steps) ? steps.filter((s) => s && typeof s === "object" && typeof s.op === "string") : [];
  } catch {
    return [];
  }
}

function serialize(steps: Step[]): string {
  return JSON.stringify({ steps }, null, 2);
}

const arr = (v: unknown): string[] => (Array.isArray(v) ? v.map(String) : typeof v === "string" && v ? [v] : []);

/** Columns available after each step (best effort, mirrors the grader): index i = columns before step i. */
function columnsAfter(steps: Step[], schema: Schema): string[][] {
  const out: string[][] = [];
  let cols: string[] = [];
  for (const s of steps) {
    out.push(cols);
    const c = String(s.column ?? "");
    switch (s.op) {
      case "source":
        cols = Object.keys(schema[String(s.table)] ?? {});
        break;
      case "choose_columns":
        cols = arr(s.columns).filter((x) => cols.includes(x));
        break;
      case "remove_columns":
        cols = cols.filter((x) => !arr(s.columns).includes(x));
        break;
      case "rename_column":
        cols = cols.map((x) => (x === c && s.new_name ? String(s.new_name) : x));
        break;
      case "split_column": {
        const i = cols.indexOf(c);
        if (i >= 0) cols = [...cols.slice(0, i), `${c}.1`, `${c}.2`, ...(s.at === "each" ? [`${c}.3`] : []), ...cols.slice(i + 1)];
        break;
      }
      case "add_custom_column":
      case "add_conditional_column":
        if (s.name) cols = [...cols, String(s.name)];
        break;
      case "merge_queries": {
        const pre = s.prefix ? `${s.table}.` : "";
        cols = [...cols, ...arr(s.expand).map((x) => pre + x)];
        break;
      }
      case "append_queries":
        for (const t of arr(s.tables)) for (const x of Object.keys(schema[t] ?? {})) if (!cols.includes(x)) cols = [...cols, x];
        break;
      case "group_by":
        cols = [...arr(s.columns), ...((s.aggregations as { name?: string }[] | undefined) ?? []).map((a) => String(a.name ?? ""))];
        break;
    }
  }
  out.push(cols);
  return out;
}

const inputCls =
  "w-full rounded-md border border-stone-300 bg-white px-2 py-1 text-[13px] text-stone-900 outline-none focus:border-brand-400 focus:ring-1 focus:ring-brand-300";

function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <label className="block min-w-0 flex-1">
      <span className="mb-0.5 block text-[11px] font-semibold uppercase tracking-wide text-stone-500">{label}</span>
      {children}
    </label>
  );
}

function Select({ value, options, onChange, labels }: { value: string; options: string[]; onChange: (v: string) => void; labels?: (v: string) => string }) {
  return (
    <select className={inputCls} value={value} onChange={(e) => onChange(e.target.value)}>
      <option value="">—</option>
      {options.map((o) => (
        <option key={o} value={o}>
          {labels ? labels(o) : o}
        </option>
      ))}
    </select>
  );
}

function Checks({ value, options, onChange }: { value: string[]; options: string[]; onChange: (v: string[]) => void }) {
  return (
    <div className="flex flex-wrap gap-1.5">
      {options.map((o) => {
        const on = value.includes(o);
        return (
          <button
            key={o}
            type="button"
            onClick={() => onChange(on ? value.filter((x) => x !== o) : [...value, o])}
            className={clsx(
              "rounded-md px-2 py-0.5 font-mono text-[12px] ring-1 transition",
              on ? "bg-brand-600 text-white ring-brand-600" : "bg-white text-stone-700 ring-stone-300 hover:ring-brand-400",
            )}
          >
            {o}
          </button>
        );
      })}
    </div>
  );
}

function StepForm({
  step,
  cols,
  schema,
  set,
}: {
  step: Step;
  cols: string[];
  schema: Schema;
  set: (patch: Record<string, unknown>) => void;
}) {
  const { t } = useI18n();
  const tables = Object.keys(schema);
  const L = (k: string) => t(`pq.f.${k}` as Key);
  const cond = (v: string) => t(`pq.cond.${v}` as Key);
  const s = step;
  const str = (k: string) => (s[k] === null || s[k] === undefined ? "" : String(s[k]));
  if (s.op === "source")
    return (
      <Field label={L("table")}>
        <Select value={str("table")} options={tables} onChange={(v) => set({ table: v })} />
      </Field>
    );
  if (MULTI_COLUMN_OPS.has(s.op))
    return (
      <Field label={s.op === "remove_duplicates" ? L("dedupeColumns") : L("columns")}>
        <Checks value={arr(s.columns)} options={cols} onChange={(v) => set({ columns: v })} />
      </Field>
    );
  switch (s.op) {
    case "rename_column":
      return (
        <div className="flex gap-2">
          <Field label={L("column")}>
            <Select value={str("column")} options={cols} onChange={(v) => set({ column: v })} />
          </Field>
          <Field label={L("newName")}>
            <input className={inputCls} value={str("new_name")} onChange={(e) => set({ new_name: e.target.value })} />
          </Field>
        </div>
      );
    case "change_type":
      return (
        <div className="flex gap-2">
          <Field label={L("column")}>
            <Select value={str("column")} options={cols} onChange={(v) => set({ column: v })} />
          </Field>
          <Field label={L("type")}>
            <Select value={str("type")} options={TYPES} onChange={(v) => set({ type: v })} labels={(v) => t(`pq.type.${v}` as Key)} />
          </Field>
        </div>
      );
    case "filter_rows":
      return (
        <div className="flex flex-wrap gap-2">
          <Field label={L("column")}>
            <Select value={str("column")} options={cols} onChange={(v) => set({ column: v })} />
          </Field>
          <Field label={L("condition")}>
            <Select value={str("condition")} options={CONDITIONS} onChange={(v) => set({ condition: v })} labels={cond} />
          </Field>
          {!["is_null", "is_not_null"].includes(str("condition")) && (
            <Field label={L("value")}>
              <input className={inputCls} value={str("value")} onChange={(e) => set({ value: e.target.value })} />
            </Field>
          )}
        </div>
      );
    case "replace_values": {
      const findNull = s.find === null;
      return (
        <div className="space-y-2">
          <div className="flex flex-wrap gap-2">
            <Field label={L("column")}>
              <Select value={str("column")} options={cols} onChange={(v) => set({ column: v })} />
            </Field>
            <Field label={L("find")}>
              <input className={inputCls} disabled={findNull} value={findNull ? "null" : str("find")} onChange={(e) => set({ find: e.target.value })} />
            </Field>
            <Field label={L("replaceWith")}>
              <input className={inputCls} value={str("replace_with")} onChange={(e) => set({ replace_with: e.target.value })} />
            </Field>
          </div>
          <div className="flex flex-wrap gap-4 text-[13px] text-stone-700">
            <label className="flex items-center gap-1.5">
              <input type="checkbox" checked={findNull} onChange={(e) => set({ find: e.target.checked ? null : "" })} /> {L("findNull")}
            </label>
            <label className="flex items-center gap-1.5">
              <input type="checkbox" checked={!!s.match_entire_cell} onChange={(e) => set({ match_entire_cell: e.target.checked })} /> {L("matchEntire")}
            </label>
          </div>
        </div>
      );
    }
    case "split_column":
      return (
        <div className="flex flex-wrap gap-2">
          <Field label={L("column")}>
            <Select value={str("column")} options={cols} onChange={(v) => set({ column: v })} />
          </Field>
          <Field label={L("delimiter")}>
            <Select value={str("delimiter")} options={[" ", ",", ";", "-", "/", "|"]} onChange={(v) => set({ delimiter: v })} labels={(v) => (v === " " ? t("pq.space") : v)} />
          </Field>
          <Field label={L("at")}>
            <Select value={str("at")} options={["left_most", "right_most", "each"]} onChange={(v) => set({ at: v })} labels={(v) => t(`pq.at.${v}` as Key)} />
          </Field>
        </div>
      );
    case "add_custom_column":
      return (
        <div className="flex flex-wrap gap-2">
          <Field label={L("name")}>
            <input className={inputCls} value={str("name")} onChange={(e) => set({ name: e.target.value })} />
          </Field>
          <Field label={L("formula")}>
            <input className={clsx(inputCls, "font-mono")} placeholder="[list_price] - [unit_cost]" value={str("formula")} onChange={(e) => set({ formula: e.target.value })} />
          </Field>
        </div>
      );
    case "add_conditional_column": {
      const rules = ((s.rules as Record<string, unknown>[] | undefined) ?? []).map((r) => ({ ...r }));
      const setRule = (i: number, patch: Record<string, unknown>) => set({ rules: rules.map((r, j) => (j === i ? { ...r, ...patch } : r)) });
      return (
        <div className="space-y-2">
          <Field label={L("name")}>
            <input className={inputCls} value={str("name")} onChange={(e) => set({ name: e.target.value })} />
          </Field>
          {rules.map((r, i) => (
            <div key={i} className="flex flex-wrap items-end gap-2 rounded-md bg-stone-50 p-2">
              <span className="pb-1 text-[12px] font-bold text-stone-500">{i === 0 ? "If" : "Else if"}</span>
              <Field label={L("column")}>
                <Select value={String(r.column ?? "")} options={cols} onChange={(v) => setRule(i, { column: v })} />
              </Field>
              <Field label={L("condition")}>
                <Select value={String(r.condition ?? "")} options={CONDITIONS} onChange={(v) => setRule(i, { condition: v })} labels={cond} />
              </Field>
              <Field label={L("value")}>
                <input className={inputCls} value={String(r.value ?? "")} onChange={(e) => setRule(i, { value: e.target.value })} />
              </Field>
              <Field label={L("output")}>
                <input className={inputCls} value={String(r.output ?? "")} onChange={(e) => setRule(i, { output: e.target.value })} />
              </Field>
              <button type="button" onClick={() => set({ rules: rules.filter((_, j) => j !== i) })} className="pb-1 text-stone-400 hover:text-rose-600" aria-label={t("pq.remove")}>
                <Trash2 className="h-4 w-4" />
              </button>
            </div>
          ))}
          <div className="flex flex-wrap items-end gap-2">
            <button type="button" onClick={() => set({ rules: [...rules, { column: "", condition: "equals", value: "", output: "" }] })} className="rounded-md px-2 py-1 text-[12px] font-semibold text-brand-700 ring-1 ring-brand-300 hover:bg-brand-50">
              + {L("addRule")}
            </button>
            <Field label={L("else")}>
              <input className={inputCls} value={str("else_output")} onChange={(e) => set({ else_output: e.target.value })} />
            </Field>
          </div>
        </div>
      );
    }
    case "merge_queries": {
      const right = Object.keys(schema[str("table")] ?? {});
      return (
        <div className="space-y-2">
          <div className="flex flex-wrap gap-2">
            <Field label={L("otherTable")}>
              <Select value={str("table")} options={tables} onChange={(v) => set({ table: v })} />
            </Field>
            <Field label={L("join")}>
              <Select value={str("join_kind")} options={JOINS} onChange={(v) => set({ join_kind: v })} labels={(v) => t(`pq.join.${v}` as Key)} />
            </Field>
          </div>
          <div className="flex flex-wrap gap-2">
            <Field label={L("leftKey")}>
              <Select value={arr(s.left_on)[0] ?? ""} options={cols} onChange={(v) => set({ left_on: [v] })} />
            </Field>
            <Field label={L("rightKey")}>
              <Select value={arr(s.right_on)[0] ?? ""} options={right} onChange={(v) => set({ right_on: [v] })} />
            </Field>
          </div>
          <Field label={L("expand")}>
            <Checks value={arr(s.expand)} options={right} onChange={(v) => set({ expand: v })} />
          </Field>
          <label className="flex items-center gap-1.5 text-[13px] text-stone-700">
            <input type="checkbox" checked={!!s.prefix} onChange={(e) => set({ prefix: e.target.checked })} /> {L("prefix")}
          </label>
        </div>
      );
    }
    case "append_queries":
      return (
        <Field label={L("tablesToAppend")}>
          <Checks value={arr(s.tables)} options={tables} onChange={(v) => set({ tables: v })} />
        </Field>
      );
    case "group_by": {
      const aggs = ((s.aggregations as Record<string, unknown>[] | undefined) ?? []).map((a) => ({ ...a }));
      const setAgg = (i: number, patch: Record<string, unknown>) => set({ aggregations: aggs.map((a, j) => (j === i ? { ...a, ...patch } : a)) });
      return (
        <div className="space-y-2">
          <Field label={L("groupBy")}>
            <Checks value={arr(s.columns)} options={cols} onChange={(v) => set({ columns: v })} />
          </Field>
          {aggs.map((a, i) => (
            <div key={i} className="flex flex-wrap items-end gap-2 rounded-md bg-stone-50 p-2">
              <Field label={L("name")}>
                <input className={inputCls} value={String(a.name ?? "")} onChange={(e) => setAgg(i, { name: e.target.value })} />
              </Field>
              <Field label={L("operation")}>
                <Select value={String(a.operation ?? "")} options={AGGS} onChange={(v) => setAgg(i, { operation: v })} labels={(v) => t(`pq.agg.${v}` as Key)} />
              </Field>
              {a.operation !== "count_rows" && (
                <Field label={L("column")}>
                  <Select value={String(a.column ?? "")} options={cols} onChange={(v) => setAgg(i, { column: v })} />
                </Field>
              )}
              <button type="button" onClick={() => set({ aggregations: aggs.filter((_, j) => j !== i) })} className="pb-1 text-stone-400 hover:text-rose-600" aria-label={t("pq.remove")}>
                <Trash2 className="h-4 w-4" />
              </button>
            </div>
          ))}
          <button type="button" onClick={() => set({ aggregations: [...aggs, { name: "", operation: "sum", column: "" }] })} className="rounded-md px-2 py-1 text-[12px] font-semibold text-brand-700 ring-1 ring-brand-300 hover:bg-brand-50">
            + {L("addAggregation")}
          </button>
        </div>
      );
    }
  }
  return null;
}

function defaults(op: string): Step {
  switch (op) {
    case "filter_rows":
      return { op, column: "", condition: "equals", value: "" };
    case "replace_values":
      return { op, column: "", find: "", replace_with: "", match_entire_cell: true };
    case "split_column":
      return { op, column: "", delimiter: " ", at: "left_most" };
    case "add_conditional_column":
      return { op, name: "", rules: [{ column: "", condition: "less_than", value: "", output: "" }], else_output: "" };
    case "merge_queries":
      return { op, table: "", left_on: [], right_on: [], join_kind: "left_outer", expand: [], prefix: false };
    case "append_queries":
      return { op, tables: [] };
    case "group_by":
      return { op, columns: [], aggregations: [{ name: "", operation: "count_rows" }] };
    default:
      return MULTI_COLUMN_OPS.has(op) ? { op, columns: [] } : { op };
  }
}

export function PqBuilder({ code, onChange, schema }: { code: string; onChange: (code: string) => void; schema: Schema }) {
  const { t } = useI18n();
  const steps = useMemo(() => parseSteps(code), [code]);
  const cols = useMemo(() => columnsAfter(steps, schema), [steps, schema]);
  const update = (next: Step[]) => onChange(serialize(next));
  const list = steps.length ? steps : [{ op: "source", table: Object.keys(schema)[0] ?? "" }];

  return (
    <div className="scroll-thin h-full overflow-y-auto bg-white px-4 py-4">
      <div className="mx-auto max-w-2xl space-y-3">
        <p className="text-[13px] text-stone-500">{t("pq.intro")}</p>
        <ol className="space-y-2">
          {list.map((s, i) => (
            <li key={i} className="rounded-xl border border-stone-200 bg-white p-3 shadow-sm">
              <div className="mb-2 flex items-center gap-2">
                <span className="grid h-6 w-6 shrink-0 place-items-center rounded-full bg-brand-100 text-[12px] font-bold text-brand-700">{i + 1}</span>
                <b className="text-[14px] text-stone-900">{t(`pq.op.${s.op}` as Key)}</b>
                {i > 0 && (
                  <span className="ml-auto flex gap-1">
                    <button type="button" disabled={i === 1} onClick={() => update(list.map((x, j) => (j === i - 1 ? list[i] : j === i ? list[i - 1] : x)))} className="rounded p-1 text-stone-400 hover:bg-stone-100 hover:text-stone-700 disabled:opacity-30" aria-label={t("pq.up")}>
                      <ArrowUp className="h-4 w-4" />
                    </button>
                    <button type="button" disabled={i === list.length - 1} onClick={() => update(list.map((x, j) => (j === i + 1 ? list[i] : j === i ? list[i + 1] : x)))} className="rounded p-1 text-stone-400 hover:bg-stone-100 hover:text-stone-700 disabled:opacity-30" aria-label={t("pq.down")}>
                      <ArrowDown className="h-4 w-4" />
                    </button>
                    <button type="button" onClick={() => update(list.filter((_, j) => j !== i))} className="rounded p-1 text-stone-400 hover:bg-rose-50 hover:text-rose-600" aria-label={t("pq.remove")}>
                      <Trash2 className="h-4 w-4" />
                    </button>
                  </span>
                )}
              </div>
              <StepForm step={s} cols={cols[i] ?? []} schema={schema} set={(patch) => update(list.map((x, j) => (j === i ? { ...x, ...patch } : x)))} />
            </li>
          ))}
        </ol>
        <div className="flex items-center gap-2 rounded-xl border border-dashed border-stone-300 p-3">
          <Plus className="h-4 w-4 text-stone-400" />
          <select
            className={clsx(inputCls, "max-w-xs")}
            value=""
            onChange={(e) => e.target.value && update([...list, defaults(e.target.value)])}
            aria-label={t("pq.add")}
          >
            <option value="">{t("pq.add")}</option>
            {PQ_OPS.map((op) => (
              <option key={op} value={op}>
                {t(`pq.op.${op}` as Key)}
              </option>
            ))}
          </select>
          <span className="ml-auto font-mono text-[11px] text-stone-400">{(cols[list.length] ?? []).length} {t("pq.columns")}</span>
        </div>
      </div>
    </div>
  );
}
