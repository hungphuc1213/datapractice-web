// apps/web/src/components/workspace/ExcelSolution.tsx
// Solution tab for Excel problems: a hint ladder instead of a wall of text.
//   1. Steps of the approach, revealed one at a time ("Next hint").
//   2. The formulas as fill patterns ("type in B2, fill down to B11") instead of 20 raw cells.
//   3. Functions used, with syntax.
//   4. Common mistakes, each linked to the test case that catches it (test n = requirement n).
// Input is the editorial markdown written by scripts/authoring/excel_authoring.py (EN or VI headings);
// anything it cannot parse falls back to the plain markdown.
"use client";

import { useMemo, useState } from "react";
import clsx from "clsx";
import { AlertTriangle, ArrowDownToLine, Check, ChevronRight, Copy, FunctionSquare, ListChecks, Sigma, Sparkles } from "lucide-react";
import { Markdown } from "@/components/Markdown";
import { cellRef, parseCell, shiftFormula } from "@/lib/sheet/a1";
import { parseAnswer, type Answer } from "@/lib/sheet/workbook";
import { functionHelp, functionsIn } from "@/lib/sheet/functionHelp";
import { useI18n } from "@/lib/i18n";

export type FillGroup = { from: string; to: string; formula: string; direction: "down" | "right" | "single" };

type ParsedEditorial = { steps: string[]; answer: Answer; answerJson: string; mistakes: { what: string; why: string }[] };

/** Split the editorial into its sections; null when it does not look like a generated Excel editorial. */
export function parseExcelEditorial(md: string): ParsedEditorial | null {
  const sections = md.split(/^## .*$/m).map((s) => s.trim());
  // sections[0] is the text before the first heading (usually empty)
  const body = sections.slice(1);
  const jsonIdx = body.findIndex((s) => /```json\n/.test(s));
  if (jsonIdx < 1) return null;
  const answerJson = body[jsonIdx].match(/```json\n([\s\S]*?)```/)?.[1]?.trim() ?? "";
  const answer = parseAnswer(answerJson);
  if (Object.keys(answer).length === 0) return null;
  const steps = body[jsonIdx - 1]
    .split("\n")
    .filter((l) => /^\d+\.\s/.test(l))
    .map((l) => l.replace(/^\d+\.\s+/, ""));
  const mistakes = (body[jsonIdx + 1] ?? "")
    .split("\n")
    .filter((l) => l.startsWith("- "))
    .map((l) => {
      const [what, ...rest] = l.slice(2).split(" -> ");
      return { what: what.trim(), why: rest.join(" -> ").trim() };
    });
  return { steps, answer, answerJson, mistakes };
}

/** Group cells whose formulas are the same formula filled down (or right), like a person would type them. */
export function fillGroups(answer: Answer): FillGroup[] {
  const cells = Object.keys(answer)
    .map((ref) => ({ ref, cell: parseCell(ref)! }))
    .sort((a, b) => a.cell.c - b.cell.c || a.cell.r - b.cell.r);
  const used = new Set<string>();
  const groups: FillGroup[] = [];
  for (const { ref, cell } of cells) {
    if (used.has(ref)) continue;
    const formula = answer[ref];
    used.add(ref);
    let end = cell.r;
    while (true) {
      const next = cellRef(end + 1, cell.c);
      if (used.has(next) || answer[next] === undefined) break;
      if (answer[next] !== shiftFormula(formula, end + 1 - cell.r, 0)) break;
      used.add(next);
      end += 1;
    }
    if (end > cell.r) {
      groups.push({ from: ref, to: cellRef(end, cell.c), formula, direction: "down" });
      continue;
    }
    let endC = cell.c;
    while (true) {
      const next = cellRef(cell.r, endC + 1);
      if (used.has(next) || answer[next] === undefined) break;
      if (answer[next] !== shiftFormula(formula, 0, endC + 1 - cell.c)) break;
      used.add(next);
      endC += 1;
    }
    groups.push({ from: ref, to: cellRef(cell.r, endC), formula, direction: endC > cell.c ? "right" : "single" });
  }
  // reading order: by row of the first cell, then column
  return groups.sort((a, b) => {
    const x = parseCell(a.from)!;
    const y = parseCell(b.from)!;
    return x.r - y.r || x.c - y.c;
  });
}

function CopyButton({ text }: { text: string }) {
  const { t } = useI18n();
  const [done, setDone] = useState(false);
  return (
    <button
      onClick={() => {
        void navigator.clipboard?.writeText(text);
        setDone(true);
        window.setTimeout(() => setDone(false), 1200);
      }}
      title={t("xs.copy")}
      className="rounded-md p-1 text-stone-400 hover:bg-stone-100 hover:text-stone-700"
    >
      {done ? <Check className="h-3.5 w-3.5 text-emerald-600" /> : <Copy className="h-3.5 w-3.5" />}
    </button>
  );
}

/** Formula table: one row per fill pattern. Also used for the learner's own accepted answer. */
export function FormulaTable({ answer }: { answer: Answer }) {
  const { t } = useI18n();
  const groups = useMemo(() => fillGroups(answer), [answer]);
  return (
    <div className="overflow-hidden rounded-xl border border-stone-200">
      <table className="w-full text-left text-sm">
        <thead className="bg-stone-50 text-xs uppercase tracking-wider text-stone-500">
          <tr>
            <th className="px-3 py-2 font-semibold">{t("xs.cells")}</th>
            <th className="px-3 py-2 font-semibold">{t("xs.formula")}</th>
            <th className="px-3 py-2 font-semibold">{t("xs.how")}</th>
          </tr>
        </thead>
        <tbody>
          {groups.map((g) => (
            <tr key={g.from} className="border-t border-stone-100 align-top">
              <td className="whitespace-nowrap px-3 py-2 font-mono text-xs font-semibold text-brand-700">
                {g.direction === "single" ? g.from : `${g.from}:${g.to}`}
              </td>
              <td className="px-3 py-2">
                <div className="flex items-start gap-1">
                  <code className="break-all rounded bg-amber-50 px-1.5 py-0.5 font-mono text-[12.5px] text-stone-800">{g.formula}</code>
                  <CopyButton text={g.formula} />
                </div>
              </td>
              <td className="px-3 py-2 text-xs text-stone-600">
                {g.direction === "single"
                  ? t("xs.howSingle", { cell: g.from })
                  : t(g.direction === "down" ? "xs.howDown" : "xs.howRight", { cell: g.from, to: g.to })}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export function ExcelSolution({ markdown, onLoad }: { markdown: string; onLoad: (code: string) => void }) {
  const { t, lang } = useI18n();
  const parsed = useMemo(() => parseExcelEditorial(markdown), [markdown]);
  const [shown, setShown] = useState(1);
  if (!parsed) return <Markdown>{markdown}</Markdown>;

  const { steps, answer, answerJson, mistakes } = parsed;
  const total = steps.length + 1; // last level = the formulas
  const showFormulas = shown >= total;
  const functions = functionsIn(Object.values(answer));

  return (
    <div className="space-y-6">
      {/* Ladder progress */}
      <div className="flex items-center gap-1.5">
        {Array.from({ length: total }, (_, i) => (
          <button
            key={i}
            onClick={() => setShown(Math.max(shown, i + 1))}
            className={clsx(
              "h-1.5 flex-1 rounded-full transition-colors",
              i < shown ? "bg-brand-500" : "bg-stone-200 hover:bg-stone-300",
            )}
            title={i < steps.length ? t("xs.hintN", { n: i + 1 }) : t("xs.formulas")}
          />
        ))}
      </div>

      {/* 1. Steps */}
      <section>
        <h4 className="mb-2 flex items-center gap-2 text-sm font-semibold text-stone-800">
          <ListChecks className="h-4 w-4 text-brand-600" /> {t("xs.steps")}
        </h4>
        <ol className="space-y-2">
          {steps.slice(0, shown).map((s, i) => (
            <li key={i} className="flex gap-3 rounded-xl border border-stone-200 bg-white p-3">
              <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-brand-50 text-xs font-bold text-brand-700">
                {i + 1}
              </span>
              <div className="prose-sm min-w-0 text-sm text-stone-700 [&_code]:rounded [&_code]:bg-stone-100 [&_code]:px-1 [&_p]:m-0">
                <Markdown>{s}</Markdown>
              </div>
            </li>
          ))}
        </ol>
        {!showFormulas && (
          <div className="mt-3 flex flex-wrap gap-2">
            <button
              onClick={() => setShown(shown + 1)}
              className="flex items-center gap-1.5 rounded-lg bg-brand-gradient px-3 py-1.5 text-sm font-semibold text-white hover:brightness-110"
            >
              {shown < steps.length ? t("xs.nextHint") : t("xs.showFormulas")} <ChevronRight className="h-4 w-4" />
            </button>
            <button
              onClick={() => setShown(total)}
              className="rounded-lg border border-stone-300 px-3 py-1.5 text-sm text-stone-600 hover:border-brand-400 hover:text-brand-700"
            >
              {t("xs.showAll")}
            </button>
            <span className="self-center text-xs text-stone-500">{t("xs.tryFirst")}</span>
          </div>
        )}
      </section>

      {/* 2. Formulas */}
      {showFormulas && (
        <section className="space-y-3">
          <div className="flex flex-wrap items-center gap-2">
            <h4 className="flex items-center gap-2 text-sm font-semibold text-stone-800">
              <Sigma className="h-4 w-4 text-brand-600" /> {t("xs.formulas")}
            </h4>
            <button
              onClick={() => onLoad(answerJson)}
              className="ml-auto flex items-center gap-1.5 rounded-lg border border-stone-300 px-3 py-1.5 text-xs font-medium hover:border-brand-400 hover:text-brand-700"
            >
              <ArrowDownToLine className="h-3.5 w-3.5" /> {t("xs.load")}
            </button>
          </div>
          <FormulaTable answer={answer} />
          <p className="text-xs text-stone-500">{t("xs.fillTip")}</p>
        </section>
      )}

      {/* 3. Functions */}
      {showFormulas && functions.length > 0 && (
        <section>
          <h4 className="mb-2 flex items-center gap-2 text-sm font-semibold text-stone-800">
            <FunctionSquare className="h-4 w-4 text-brand-600" /> {t("xs.functions")}
          </h4>
          <div className="grid gap-2 sm:grid-cols-2">
            {functions.map((name) => {
              const h = functionHelp(name, lang);
              return (
                <div key={name} className="rounded-xl border border-stone-200 bg-white p-3">
                  <code className="font-mono text-xs font-semibold text-brand-700">{h?.syntax ?? `${name}(…)`}</code>
                  {h && <p className="mt-1 text-xs text-stone-600">{h.text}</p>}
                </div>
              );
            })}
          </div>
        </section>
      )}

      {/* 4. Mistakes */}
      {mistakes.length > 0 && (
        <section>
          <h4 className="mb-2 flex items-center gap-2 text-sm font-semibold text-stone-800">
            <AlertTriangle className="h-4 w-4 text-amber-500" /> {t("xs.mistakes")}
          </h4>
          <div className="space-y-2">
            {mistakes.map((m, i) => (
              <div key={i} className="rounded-xl border border-amber-200 bg-amber-50/60 p-3 text-sm">
                <div className="mb-1 text-[11px] font-semibold uppercase tracking-wider text-amber-700">
                  {t("xs.caughtBy", { n: i + 1 })}
                </div>
                <div className="font-medium text-stone-800">✗ {m.what}</div>
                {m.why && <div className="mt-0.5 text-stone-600">→ {m.why}</div>}
              </div>
            ))}
          </div>
        </section>
      )}

      <div className="flex items-start gap-2 rounded-xl bg-brand-50/60 p-3 text-sm text-brand-800">
        <Sparkles className="mt-0.5 h-4 w-4 shrink-0" /> {t("xs.redo")}
      </div>
    </div>
  );
}
