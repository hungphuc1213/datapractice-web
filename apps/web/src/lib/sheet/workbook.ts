// apps/web/src/lib/sheet/workbook.ts
// Excel problem model on the web: template.json (Answer sheet layout), the learner's answer
// {"B2": "=..."}, typed data sheets and display formatting. Mirrors packages/grader/grader/excel/template.py
// and grader/runners/excel.py so the live preview computes what the grader computes.
import type { TableData } from "../api/models";
import { cellRef, inRange, parseCell, parseRange, type Range } from "./a1";

export type FixedValue = string | number | boolean;
export type ColumnFormat = {
  format?: "general" | "number" | "percent" | "date" | "text" | "boolean";
  decimals?: number;
  width?: number;
};
export type Template = {
  version?: 1;
  answer_sheet?: "Answer";
  cells: Record<string, FixedValue>;
  editable: string[];
  columns?: Record<string, ColumnFormat>;
};
export type Answer = Record<string, string>;
export type SheetValue = number | string | boolean | null;

export const ANSWER_SHEET = "Answer";
const EXCEL_EPOCH_MS = Date.UTC(1899, 11, 30);
const DAY_MS = 86_400_000;
const TRUE = new Set(["true", "t", "1", "yes", "y"]);

export function parseTemplate(json: string): Template {
  try {
    const t = JSON.parse(json) as Partial<Template>;
    return { cells: t.cells ?? {}, editable: t.editable ?? [], columns: t.columns ?? {}, version: 1, answer_sheet: "Answer" };
  } catch {
    return { cells: {}, editable: [], columns: {} };
  }
}

export function editableRanges(t: Template): Range[] {
  return t.editable.map(parseRange).filter((r): r is Range => r !== null);
}

export function isEditable(ranges: Range[], r: number, c: number): boolean {
  return ranges.some((rng) => inRange(r, c, rng));
}

/** The learner's answer; anything that is not an object of strings is treated as empty. */
export function parseAnswer(code: string): Answer {
  try {
    const data = JSON.parse(code || "{}") as unknown;
    if (!data || typeof data !== "object" || Array.isArray(data)) return {};
    const out: Answer = {};
    for (const [k, v] of Object.entries(data as Record<string, unknown>)) {
      if (k === "bug" || k === "bug_vi") continue;
      const cell = parseCell(k);
      if (cell && (typeof v === "string" || typeof v === "number") && String(v).trim() !== "") out[cellRef(cell.r, cell.c)] = String(v);
    }
    return out;
  } catch {
    return {};
  }
}

/** Stable JSON (row by row, then column) so drafts and submissions diff nicely. */
export function serializeAnswer(answer: Answer): string {
  const keys = Object.keys(answer)
    .map((k) => ({ k, cell: parseCell(k)! }))
    .sort((a, b) => a.cell.r - b.cell.r || a.cell.c - b.cell.c)
    .map((x) => x.k);
  if (keys.length === 0) return "{}";
  return "{\n" + keys.map((k) => `  ${JSON.stringify(k)}: ${JSON.stringify(answer[k])}`).join(",\n") + "\n}";
}

function serial(dateText: string): number | null {
  const m = /^(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{2}):(\d{2})(?::(\d{2})(?:\.(\d+))?)?)?$/.exec(dateText.trim());
  if (!m) return null;
  const ms = Date.UTC(+m[1], +m[2] - 1, +m[3], +(m[4] ?? 0), +(m[5] ?? 0), +(m[6] ?? 0), Number(`0.${m[7] ?? "0"}`) * 1000);
  return (ms - EXCEL_EPOCH_MS) / DAY_MS;
}

/** One CSV cell (as returned by the API) -> sheet value, by the declared column type (grader to_sheet_value). */
export function toSheetValue(raw: string | number | boolean | null, colType: string): SheetValue {
  if (raw === null) return null;
  const type = colType.toUpperCase();
  const text = String(raw);
  if (/^(SMALLINT|INTEGER|BIGINT|INT|INT2|INT4|INT8|REAL|FLOAT|FLOAT4|FLOAT8|DOUBLE|DOUBLE PRECISION|NUMERIC|DECIMAL)/.test(type)) {
    const n = Number(text);
    return Number.isFinite(n) ? n : text;
  }
  if (type.startsWith("BOOL")) return TRUE.has(text.trim().toLowerCase());
  if (type === "DATE" || type === "TIMESTAMP") return serial(text) ?? text;
  return text;
}

/** Data sheet for HyperFormula: header row + typed values. */
export function dataSheet(table: TableData, schema: Record<string, string>): SheetValue[][] {
  const types = table.columns.map((c) => schema[c] ?? "TEXT");
  return [table.columns, ...table.rows.map((row) => row.map((v, i) => toSheetValue(v, types[i])))];
}

/** Size of the Answer grid shown: every fixed / editable / answered cell, plus a margin. */
export function answerSize(t: Template, answer: Answer): { rows: number; cols: number } {
  let rows = 0;
  let cols = 0;
  const see = (r: number, c: number) => {
    rows = Math.max(rows, r + 1);
    cols = Math.max(cols, c + 1);
  };
  for (const ref of [...Object.keys(t.cells), ...Object.keys(answer)]) {
    const cell = parseCell(ref);
    if (cell) see(cell.r, cell.c);
  }
  for (const rng of editableRanges(t)) see(rng.r2, rng.c2);
  return { rows: Math.max(rows + 3, 12), cols: Math.max(cols + 2, 6) };
}

/** 2-D content of the Answer sheet (fixed cells + answer), like grader.runners.excel.answer_rows. */
export function answerGrid(t: Template, answer: Answer, rows: number, cols: number): SheetValue[][] {
  const grid: SheetValue[][] = Array.from({ length: rows }, () => Array<SheetValue>(cols).fill(null));
  const put = (ref: string, v: SheetValue) => {
    const cell = parseCell(ref);
    if (cell && cell.r < rows && cell.c < cols) grid[cell.r][cell.c] = v;
  };
  for (const [ref, v] of Object.entries(t.cells)) put(ref, v);
  for (const [ref, v] of Object.entries(answer)) put(ref, v);
  return grid;
}

function serialToDate(n: number): string {
  const d = new Date(EXCEL_EPOCH_MS + Math.round(n * DAY_MS));
  return d.toISOString().slice(0, 10);
}

/** Display text of a computed value. Errors (#N/A...) come as strings starting with "#". */
export function formatValue(v: SheetValue, fmt?: ColumnFormat): string {
  if (v === null || v === "") return "";
  if (typeof v === "boolean") return v ? "TRUE" : "FALSE";
  if (typeof v === "string") return v;
  const f = fmt?.format ?? "general";
  if (f === "date") return serialToDate(v);
  if (f === "percent") return `${(v * 100).toFixed(fmt?.decimals ?? 0)}%`;
  if (f === "number" && fmt?.decimals !== undefined) {
    return v.toLocaleString("en-US", { minimumFractionDigits: fmt.decimals, maximumFractionDigits: fmt.decimals });
  }
  return Number.isInteger(v) ? String(v) : String(Math.round(v * 1e10) / 1e10);
}
