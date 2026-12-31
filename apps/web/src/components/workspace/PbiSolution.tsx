// apps/web/src/components/workspace/PbiSolution.tsx
// Power BI answers in a readable form (owner request 2026-12-24: never show the JSON behind the step builder).
//   Power Query: the numbered steps, named like the ribbon of Power BI, with where to click and what to fill in.
//   DAX: one card per measure or calculated column.
// Input is the editorial markdown of scripts/authoring/gen_pbi_fundamentals.py; anything it cannot parse falls back
// to the plain markdown.
"use client";

import { Fragment, type ReactNode } from "react";
import { AlertTriangle, Calculator, Code2, Columns3, ListChecks } from "lucide-react";
import { CodeBlock } from "@/components/CodeBlock";
import { Markdown } from "@/components/Markdown";
import { useI18n, type Key } from "@/lib/i18n";
import { parseSteps, type Step } from "./PqBuilder";

/** Where the step lives in Power Query Editor (menu names stay in English, like the product). */
const RIBBON: Record<string, string> = {
  source: "Home > New Source",
  choose_columns: "Home > Choose Columns",
  remove_columns: "Home > Remove Columns",
  rename_column: "Transform > Rename",
  change_type: "Transform > Data Type",
  filter_rows: "Column header > Filter",
  replace_values: "Transform > Replace Values",
  trim: "Transform > Format > Trim",
  clean: "Transform > Format > Clean",
  lowercase: "Transform > Format > lowercase",
  uppercase: "Transform > Format > UPPERCASE",
  capitalize_each_word: "Transform > Format > Capitalize Each Word",
  remove_duplicates: "Home > Remove Rows > Remove Duplicates",
  fill_down: "Transform > Fill > Down",
  split_column: "Home > Split Column > By Delimiter",
  add_custom_column: "Add Column > Custom Column",
  add_conditional_column: "Add Column > Conditional Column",
  merge_queries: "Home > Merge Queries",
  append_queries: "Home > Append Queries",
  group_by: "Transform > Group By",
  unpivot_columns: "Transform > Unpivot Columns",
  unpivot_other_columns: "Transform > Unpivot Columns > Unpivot Other Columns",
  pivot_column: "Transform > Pivot Column",
};

const list = (v: unknown): string[] => (Array.isArray(v) ? v.map(String) : v === null || v === undefined || v === "" ? [] : [String(v)]);
const records = (v: unknown): Record<string, unknown>[] => (Array.isArray(v) ? (v as Record<string, unknown>[]) : []);

function Chip({ children }: { children: ReactNode }) {
  return <span className="inline-block break-all rounded-md bg-brand-50 px-2 py-0.5 font-mono text-[12.5px] text-brand-800 ring-1 ring-brand-100">{children}</span>;
}

function Chips({ items }: { items: string[] }) {
  return (
    <span className="flex flex-wrap gap-1.5">
      {items.map((x) => (
        <Chip key={x}>{x}</Chip>
      ))}
    </span>
  );
}

function MiniTable({ head, rows }: { head: string[]; rows: ReactNode[][] }) {
  return (
    <div className="overflow-x-auto rounded-lg border border-stone-200">
      <table className="w-full text-left text-[13px]">
        <thead className="bg-stone-50 text-[12px] text-stone-500">
          <tr>
            {head.map((h) => (
              <th key={h} className="whitespace-nowrap px-3 py-1.5 font-semibold">
                {h}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={i} className="border-t border-stone-100 text-stone-800">
              {r.map((c, j) => (
                <td key={j} className="px-3 py-1.5">
                  {c}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

/** Steps shown together: replacements in one column, one after the other, read better as one table. */
function grouped(steps: Step[]): { from: number; items: Step[] }[] {
  const out: { from: number; items: Step[] }[] = [];
  steps.forEach((s, i) => {
    const last = out[out.length - 1]?.items;
    if (last && s.op === "replace_values" && last[0].op === "replace_values" && last[0].column === s.column) last.push(s);
    else out.push({ from: i + 1, items: [s] });
  });
  return out;
}

function StepDetails({ items }: { items: Step[] }) {
  const { t } = useI18n();
  const L = (k: string) => t(`pq.f.${k}` as Key);
  const s = items[0];
  const shown = (v: unknown) => (v === null || v === undefined ? "null" : v === "" ? '""' : String(v));
  const condition = (r: Record<string, unknown>) => (
    <>
      {t(`pq.cond.${r.condition}` as Key)} {r.condition === "is_null" || r.condition === "is_not_null" ? null : <Chip>{shown(r.value)}</Chip>}
    </>
  );
  const rows: [string, ReactNode][] = [];
  let table: ReactNode = null;

  if (Array.isArray(s.columns) && s.op !== "group_by") {
    if (s.columns.length) rows.push([L(s.op === "unpivot_columns" ? "unpivot" : s.op === "unpivot_other_columns" ? "unpivotKeep" : "columns"), <Chips key="c" items={list(s.columns)} />]);
    else if (s.op === "remove_duplicates") rows.push([L("columns"), t("pbisol.allColumns")]);
  }
  switch (s.op) {
    case "source":
      rows.push([L("table"), <Chip key="t">{shown(s.table)}</Chip>]);
      break;
    case "rename_column":
      rows.push([L("column"), <Chip key="c">{shown(s.column)}</Chip>], [L("newName"), <Chip key="n">{shown(s.new_name)}</Chip>]);
      break;
    case "change_type":
      rows.push([L("column"), <Chip key="c">{shown(s.column)}</Chip>], [L("type"), t(`pq.type.${s.type}` as Key)]);
      break;
    case "filter_rows":
      rows.push([L("column"), <Chip key="c">{shown(s.column)}</Chip>], [L("condition"), <Fragment key="k">{condition(s)}</Fragment>]);
      break;
    case "replace_values":
      rows.push([L("column"), <Chip key="c">{shown(s.column)}</Chip>]);
      if (items.length === 1) rows.push([L("find"), <Chip key="f">{shown(s.find)}</Chip>], [L("replaceWith"), <Chip key="r">{shown(s.replace_with)}</Chip>]);
      else table = <MiniTable head={[L("find"), L("replaceWith")]} rows={items.map((x) => [shown(x.find), shown(x.replace_with)])} />;
      if (items.some((x) => x.match_entire_cell)) rows.push([t("pbisol.option"), "Match entire cell contents"]);
      break;
    case "split_column":
      rows.push(
        [L("column"), <Chip key="c">{shown(s.column)}</Chip>],
        [L("delimiter"), s.delimiter === " " ? t("pq.space") : <Chip key="d">{shown(s.delimiter)}</Chip>],
        [L("at"), t(`pq.at.${s.at ?? "each"}` as Key)],
      );
      break;
    case "add_custom_column":
      rows.push([L("name"), <Chip key="n">{shown(s.name)}</Chip>], [L("formula"), <Chip key="f">= {shown(s.formula)}</Chip>]);
      break;
    case "add_conditional_column":
      rows.push([L("name"), <Chip key="n">{shown(s.name)}</Chip>]);
      table = (
        <MiniTable
          head={["", L("column"), L("condition"), L("output")]}
          rows={[
            ...records(s.rules).map((r, i) => [
              <b key="b">{i ? "Else if" : "If"}</b>,
              shown(r.column),
              <Fragment key="k">{condition(r)}</Fragment>,
              shown(r.output),
            ]),
            [<b key="b">Else</b>, "", "", shown(s.else_output)],
          ]}
        />
      );
      break;
    case "merge_queries":
      rows.push(
        [L("otherTable"), <Chip key="t">{shown(s.table)}</Chip>],
        [t("pbisol.match"), <Chips key="k" items={list(s.left_on).map((k, i) => `${k} = ${s.table}.${list(s.right_on)[i] ?? k}`)} />],
        [L("join"), t(`pq.join.${s.join_kind ?? "left_outer"}` as Key)],
        [L("expand"), <Chips key="e" items={list(s.expand)} />],
      );
      break;
    case "append_queries":
      rows.push([L("tablesToAppend"), <Chips key="t" items={list(s.tables)} />]);
      break;
    case "pivot_column":
      rows.push(
        [L("pivotNames"), <Chip key="c">{shown(s.column)}</Chip>],
        [L("pivotValues"), <Chip key="v">{shown(s.values_column)}</Chip>],
        [L("operation"), t(`pq.agg.${s.aggregation ?? "sum"}` as Key)],
      );
      break;
    case "group_by":
      rows.push([L("groupBy"), <Chips key="g" items={list(s.columns)} />]);
      table = (
        <MiniTable
          head={[L("name"), L("operation"), L("column")]}
          rows={records(s.aggregations).map((a) => [shown(a.name), t(`pq.agg.${a.operation}` as Key), a.operation === "count_rows" ? "" : shown(a.column)])}
        />
      );
      break;
  }
  return (
    <>
      <dl className="grid gap-x-4 gap-y-1.5 text-[13.5px] sm:grid-cols-[9.5rem_minmax(0,1fr)]">
        {rows.map(([k, v]) => (
          <Fragment key={k}>
            <dt className="text-stone-500">{k}</dt>
            <dd className="min-w-0 text-stone-800">{v}</dd>
          </Fragment>
        ))}
      </dl>
      {table && <div className={rows.length ? "mt-2.5" : ""}>{table}</div>}
    </>
  );
}

function StepList({ steps }: { steps: Step[] }) {
  const { t } = useI18n();
  return (
    <ol className="space-y-2.5">
      {grouped(steps).map(({ from, items }) => (
        <li key={from} className="flex gap-3 rounded-xl border border-stone-200 bg-white p-3.5">
          <span className="grid h-7 min-w-7 shrink-0 place-items-center rounded-full bg-brand-100 px-1.5 text-[12.5px] font-bold text-brand-700">
            {items.length > 1 ? `${from}-${from + items.length - 1}` : from}
          </span>
          <div className="min-w-0 flex-1">
            <div className="mb-2 flex flex-wrap items-baseline justify-between gap-x-3">
              <b className="text-[14.5px] text-stone-900">{t(`pq.op.${items[0].op}` as Key)}</b>
              <span className="text-[12px] text-stone-500">{RIBBON[items[0].op]}</span>
            </div>
            <StepDetails items={items} />
          </div>
        </li>
      ))}
    </ol>
  );
}

type Dax = { name: string; column: boolean; code: string };

/** "Name = formula" blocks; null when the text is not a clean list of definitions (it is shown as it is). */
export function parseDax(code: string): Dax[] | null {
  const out: Dax[] = [];
  let depth = 0; // open "(" of the current formula: a definition only starts when all of them are closed
  for (const line of code.trim().split("\n")) {
    const m =
      depth <= 0 && !/^(VAR|RETURN)\b/i.test(line)
        ? /^((?:'[^']+'|[A-Za-z_]\w*)\[[^\]]+\]|[^\s=\-/(),"[\]][^=,"[\]]*?)\s*=(?!=)/.exec(line)
        : null;
    if (m) {
      out.push({ name: m[1].trim(), column: m[1].includes("["), code: line });
      depth = 0;
    } else if (out.length) out[out.length - 1].code += `\n${line}`;
    else if (line.trim() && !/^\s*(--|\/\/)/.test(line)) return null;
    const plain = (m ? line.slice(m[0].length) : line).replace(/"[^"]*"|\[[^\]]*\]|(--|\/\/).*/g, "");
    for (const c of plain) depth += c === "(" ? 1 : c === ")" ? -1 : 0;
  }
  return out.length ? out.map((d) => ({ ...d, code: d.code.trimEnd() })) : null;
}

const daxCode = (code: string) => (
  <div className="prose max-w-none prose-pre:m-0 prose-pre:rounded-lg prose-pre:bg-ink-800 prose-pre:whitespace-pre-wrap prose-pre:break-words prose-pre:pr-24 prose-pre:text-[13px] prose-pre:leading-relaxed [&_pre_code]:text-stone-100">
    <CodeBlock>
      <code className="language-dax">{code}</code>
    </CodeBlock>
  </div>
);

function DaxList({ code }: { code: string }) {
  const { t } = useI18n();
  const defs = parseDax(code);
  if (!defs) return daxCode(code);
  return (
    <ol className="space-y-2.5">
      {defs.map((d, i) => (
        <li key={i} className="rounded-xl border border-stone-200 bg-white p-3.5">
          <div className="mb-2 flex flex-wrap items-center gap-2">
            {d.column ? <Columns3 className="h-4 w-4 text-brand-600" aria-hidden="true" /> : <Calculator className="h-4 w-4 text-brand-600" aria-hidden="true" />}
            <b className="text-[14.5px] text-stone-900">{d.name}</b>
            <span className="text-[12px] text-stone-500">{t(d.column ? "pbisol.column" : "pbisol.measure")}</span>
          </div>
          {daxCode(d.code)}
        </li>
      ))}
    </ol>
  );
}

/** The learner's own answer or a reference answer: steps for Power Query, cards for DAX. */
export function PbiCode({ code }: { code: string }) {
  const steps = parseSteps(code);
  return steps.length ? <StepList steps={steps} /> : <DaxList code={code} />;
}

export function PbiSolution({ markdown, onLoad }: { markdown: string; onLoad: (code: string) => void }) {
  const { t } = useI18n();
  const fence = /```(json|dax)\n([\s\S]*?)```/.exec(markdown);
  const parts = markdown.split(/^## .*$/m).map((x) => x.trim());
  const at = parts.findIndex((x) => /```(json|dax)\n/.test(x));
  if (!fence || at < 1) return <Markdown>{markdown}</Markdown>;
  const code = fence[2].trim();
  const pq = fence[1] === "json";
  const walkthrough = parts.slice(1, at).join("\n\n");
  const mistakes = parts.slice(at + 1).join("\n\n");
  const title = "mb-3 flex items-center gap-2 text-[15px] font-semibold text-stone-900";
  return (
    <div className="space-y-7">
      {walkthrough && (
        <section>
          <h4 className={title}>
            <ListChecks className="h-4 w-4 text-brand-600" aria-hidden="true" /> {t("pbisol.approach")}
          </h4>
          <Markdown>{walkthrough}</Markdown>
        </section>
      )}
      <section>
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <h4 className={title.replace("mb-3 ", "")}>
            <Calculator className="h-4 w-4 text-brand-600" aria-hidden="true" /> {t(pq ? "pbisol.steps" : "pbisol.formulas")}
          </h4>
          <button
            type="button"
            onClick={() => onLoad(code)}
            className="flex items-center gap-1.5 rounded-lg border border-stone-300 px-3 py-1.5 text-xs font-medium hover:border-brand-400 hover:text-brand-700"
          >
            <Code2 className="h-3.5 w-3.5" /> {t(pq ? "pbisol.load" : "sol.copyRef")}
          </button>
        </div>
        <PbiCode code={code} />
      </section>
      {mistakes && (
        <section>
          <h4 className={title}>
            <AlertTriangle className="h-4 w-4 text-amber-600" aria-hidden="true" /> {t("pbisol.mistakes")}
          </h4>
          <Markdown>{mistakes}</Markdown>
        </section>
      )}
    </div>
  );
}
