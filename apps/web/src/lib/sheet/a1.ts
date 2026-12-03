// apps/web/src/lib/sheet/a1.ts
// A1 references for the Excel workspace: parse / format cells and ranges, shift relative references
// when a formula is copied or filled down (Excel semantics: `$` anchors a column or a row).
// Mirror of packages/grader/grader/excel/template.py (parse_cell, parse_range).

export type Cell = { r: number; c: number }; // 0-based
export type Range = { r1: number; c1: number; r2: number; c2: number }; // 0-based, inclusive

const CELL_RE = /^([A-Z]{1,3})([1-9][0-9]{0,6})$/;

export function colLetters(index: number): string {
  let n = index + 1;
  let out = "";
  while (n > 0) {
    const rem = (n - 1) % 26;
    out = String.fromCharCode(65 + rem) + out;
    n = Math.floor((n - 1) / 26);
  }
  return out;
}

export function colIndex(letters: string): number {
  let n = 0;
  for (const ch of letters.toUpperCase()) n = n * 26 + (ch.charCodeAt(0) - 64);
  return n - 1;
}

export function parseCell(ref: string): Cell | null {
  const m = CELL_RE.exec(ref.trim().toUpperCase());
  return m ? { r: Number(m[2]) - 1, c: colIndex(m[1]) } : null;
}

export function cellRef(r: number, c: number): string {
  return `${colLetters(c)}${r + 1}`;
}

export function parseRange(ref: string): Range | null {
  const [a, b] = ref.trim().toUpperCase().split(":");
  const start = parseCell(a ?? "");
  const end = parseCell(b ?? a ?? "");
  if (!start || !end || end.r < start.r || end.c < start.c) return null;
  return { r1: start.r, c1: start.c, r2: end.r, c2: end.c };
}

export function inRange(r: number, c: number, rng: Range): boolean {
  return r >= rng.r1 && r <= rng.r2 && c >= rng.c1 && c <= rng.c2;
}

export function normRange(a: Cell, b: Cell): Range {
  return { r1: Math.min(a.r, b.r), c1: Math.min(a.c, b.c), r2: Math.max(a.r, b.r), c2: Math.max(a.c, b.c) };
}

// A reference token outside string literals: optional sheet prefix, then A1 / $A$1 or a column range A:A.
// Not preceded by a letter/digit/underscore/dot (so LOG10 or my_name never match), not followed by "(".
const REF_RE = /(^|[^A-Za-z0-9_.$"])((?:[A-Za-z_][A-Za-z0-9_]*!)?)(\$?)([A-Za-z]{1,3})(\$?)([1-9][0-9]{0,6})(?![A-Za-z0-9_(!])/g;

/** Shift the relative parts of every A1 reference by (dRow, dCol), like Excel's copy / fill. */
export function shiftFormula(formula: string, dRow: number, dCol: number): string {
  if (!formula.startsWith("=") || (dRow === 0 && dCol === 0)) return formula;
  // Split on string literals ("..." with "" escapes) and only touch the parts outside them.
  const parts = formula.split(/("(?:[^"]|"")*")/);
  return parts
    .map((part, i) => {
      if (i % 2 === 1) return part; // inside a string literal
      return part.replace(REF_RE, (_m, pre: string, sheet: string, colAbs: string, col: string, rowAbs: string, row: string) => {
        let c = colIndex(col);
        let r = Number(row) - 1;
        if (!colAbs) c += dCol;
        if (!rowAbs) r += dRow;
        if (c < 0 || r < 0) return `${pre}${sheet}#REF!`;
        return `${pre}${sheet}${colAbs}${colLetters(c)}${rowAbs}${r + 1}`;
      });
    })
    .join("");
}

/** A reference found in a formula: [start, end) in the text, optional sheet, the cells it covers. */
export type RefToken = { start: number; end: number; text: string; sheet: string | null; range: Range };

const CELL_PART = "\\$?[A-Za-z]{1,3}\\$?[1-9][0-9]{0,6}";
const COL_PART = "\\$?[A-Za-z]{1,3}";
const TOKEN_RE = new RegExp(
  `(^|[^A-Za-z0-9_.$"!])(?:([A-Za-z_][A-Za-z0-9_]*)!)?(?:(${CELL_PART})(?::(${CELL_PART}))?|(${COL_PART}):(${COL_PART}))(?![A-Za-z0-9_(!])`,
  "g",
);
export const MAX_ROW = 1_000_000;

function cellOf(text: string): Cell | null {
  return parseCell(text.replace(/\$/g, ""));
}

/** Every A1 reference outside string literals (A1, $A$1, A1:B9, orders!D:D, orders!$B$2). */
export function findRefs(formula: string): RefToken[] {
  if (!formula.startsWith("=")) return [];
  const out: RefToken[] = [];
  let offset = 0;
  for (const [i, part] of formula.split(/("(?:[^"]|"")*")/).entries()) {
    if (i % 2 === 0) {
      TOKEN_RE.lastIndex = 0;
      let m: RegExpExecArray | null;
      while ((m = TOKEN_RE.exec(part)) !== null) {
        const pre = m[1] ?? "";
        const start = offset + m.index + pre.length;
        const text = m[0].slice(pre.length);
        let range: Range | null = null;
        if (m[3]) {
          const a = cellOf(m[3]);
          const b = m[4] ? cellOf(m[4]) : a;
          if (a && b) range = normRange(a, b);
        } else if (m[5] && m[6]) {
          const c1 = colIndex(m[5].replace("$", ""));
          const c2 = colIndex(m[6].replace("$", ""));
          range = { r1: 0, c1: Math.min(c1, c2), r2: MAX_ROW, c2: Math.max(c1, c2) };
        }
        if (range) out.push({ start, end: start + text.length, text, sheet: m[2] ?? null, range });
      }
    }
    offset += part.length;
  }
  return out;
}

/** F4: A1 -> $A$1 -> A$1 -> $A1 -> A1 for every cell of a reference (sheet prefix kept). */
export function cycleAbsolute(refText: string): string {
  const bang = refText.lastIndexOf("!");
  const prefix = bang >= 0 ? refText.slice(0, bang + 1) : "";
  const body = bang >= 0 ? refText.slice(bang + 1) : refText;
  const next = (cell: string) => {
    const m = /^(\$?)([A-Za-z]{1,3})(\$?)(\d*)$/.exec(cell);
    if (!m) return cell;
    const [, ca, col, ra, row] = m;
    if (!row) return ca ? col : `$${col}`; // column range part: D <-> $D
    const state = `${ca ? 1 : 0}${ra ? 1 : 0}`;
    const order: Record<string, string> = { "00": "11", "11": "01", "01": "10", "10": "00" };
    const [nc, nr] = order[state].split("");
    return `${nc === "1" ? "$" : ""}${col}${nr === "1" ? "$" : ""}${row}`;
  };
  return prefix + body.split(":").map(next).join(":");
}
