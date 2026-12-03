// apps/web/src/components/lessons/TableJoinDiagram.tsx
// Lesson diagram for a ```tablejoin fenced block: two small tables side by side, the primary key / foreign key
// columns badged, and every key value painted the same colour in both tables so the link reads at a glance.
//
// Block format (cells separated by "|", "*" marks the PK column, ">" a FK column, "---" separates the tables):
//   customers | customer_id* | city
//   C07 | HCMC
//   ---
//   orders | order_id* | customer_id> | amount
//   1001 | C07 | 250000
"use client";

import { ArrowLeft, ArrowUp, KeyRound, Link2 } from "lucide-react";

type Col = { name: string; pk: boolean; fk: boolean };
type Table = { name: string; cols: Col[]; rows: string[][] };

const SWATCHES = ["#974c86", "#2f80c9", "#2e9d63", "#d99a1e", "#d15b8c", "#7d8592"];

function parseTable(block: string): Table | null {
  const lines = block.split("\n").map((l) => l.trim()).filter(Boolean);
  if (lines.length === 0) return null;
  const [name, ...head] = lines[0].split("|").map((c) => c.trim());
  const cols = head.map((h) => ({ name: h.replace(/[*>]$/, ""), pk: h.endsWith("*"), fk: h.endsWith(">") }));
  const rows = lines.slice(1).map((l) => l.split("|").map((c) => c.trim()));
  return { name, cols, rows };
}

export function parseTableJoin(src: string): { left: Table; right: Table; key: string } | null {
  const parts = src.split(/\n\s*---\s*\n/);
  if (parts.length !== 2) return null;
  const left = parseTable(parts[0]);
  const right = parseTable(parts[1]);
  if (!left || !right) return null;
  const fk = right.cols.find((c) => c.fk && left.cols.some((l) => l.pk && l.name === c.name));
  if (!fk) return null;
  return { left, right, key: fk.name };
}

function KeyBadge({ col }: { col: Col }) {
  if (col.pk)
    return (
      <span className="ml-1.5 inline-flex items-center gap-0.5 rounded bg-amber-100 px-1 py-px text-[9.5px] font-bold text-amber-700">
        <KeyRound className="h-2.5 w-2.5" aria-hidden="true" />
        PK
      </span>
    );
  if (col.fk)
    return (
      <span className="ml-1.5 inline-flex items-center gap-0.5 rounded bg-sky-100 px-1 py-px text-[9.5px] font-bold text-sky-700">
        <Link2 className="h-2.5 w-2.5" aria-hidden="true" />
        FK
      </span>
    );
  return null;
}

function TableCard({ table, keyName, colorOf }: { table: Table; keyName: string; colorOf: (v: string) => string }) {
  const keyIdx = table.cols.findIndex((c) => c.name === keyName);
  return (
    <div className="min-w-0 flex-1 overflow-hidden rounded-xl border border-stone-200 bg-white shadow-sm">
      <div className="border-b border-stone-200 bg-stone-50 px-3 py-2 font-mono text-[13px] font-bold text-stone-800">{table.name}</div>
      <div className="overflow-x-auto">
        <table className="w-full border-collapse text-[12.5px]">
          <thead>
            <tr>
              {table.cols.map((c, i) => (
                <th
                  key={c.name}
                  className={`whitespace-nowrap border-b border-stone-200 px-3 py-1.5 text-left font-mono font-semibold ${i === keyIdx ? "text-stone-900" : "text-stone-500"}`}
                >
                  {c.name}
                  <KeyBadge col={c} />
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {table.rows.map((r, ri) => (
              <tr key={ri} className="border-b border-stone-100 last:border-0">
                {r.map((cell, ci) => {
                  const color = ci === keyIdx ? colorOf(cell) : null;
                  return (
                    <td key={ci} className="whitespace-nowrap px-3 py-1.5 font-mono text-stone-700">
                      {color ? (
                        <span
                          className="rounded-md px-1.5 py-0.5 font-bold"
                          style={{ color, background: `${color}1f`, boxShadow: `inset 0 0 0 1px ${color}55` }}
                        >
                          {cell}
                        </span>
                      ) : (
                        cell
                      )}
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export function TableJoinDiagram({ src }: { src: string }) {
  const spec = parseTableJoin(src);
  if (!spec) return <pre className="text-xs text-rose-600">tablejoin: {src}</pre>;
  const { left, right, key } = spec;
  const pkIdx = left.cols.findIndex((c) => c.name === key);
  const values = left.rows.map((r) => r[pkIdx]);
  const colorOf = (v: string) => {
    const i = values.indexOf(v);
    return SWATCHES[(i < 0 ? values.length : i) % SWATCHES.length];
  };
  return (
    <figure className="not-prose my-5 flex flex-col items-stretch gap-2 rounded-2xl border border-stone-200 bg-stone-50/60 p-3 sm:p-4 lg:flex-row lg:items-center lg:gap-3">
      <TableCard table={left} keyName={key} colorOf={colorOf} />
      <div className="flex flex-none flex-row items-center justify-center gap-2 py-1 text-stone-500 lg:flex-col lg:gap-1 lg:px-1">
        <ArrowUp className="h-4 w-4 lg:hidden" aria-hidden="true" />
        <ArrowLeft className="hidden h-4 w-4 lg:block" aria-hidden="true" />
        <span className="rounded-full bg-white px-2 py-0.5 font-mono text-[11px] font-bold text-stone-700 ring-1 ring-stone-200">{key}</span>
        <span className="text-[10.5px] font-semibold">FK → PK</span>
      </div>
      <TableCard table={right} keyName={key} colorOf={colorOf} />
    </figure>
  );
}
