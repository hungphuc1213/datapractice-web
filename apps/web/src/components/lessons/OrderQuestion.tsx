// apps/web/src/components/lessons/OrderQuestion.tsx
// Drag-and-drop ordering question (decision 2026-11-24): put shuffled items into the right sequence.
// With `code`, items are code lines (Parsons problem) and the learner also sets each line's indentation.
// Keyboard / touch fallback: arrow buttons to move a row, ⇤ / ⇥ to change indentation.
"use client";

import { useState } from "react";
import { ArrowDown, ArrowUp, CheckCircle2, GripVertical, ChevronLeft, ChevronRight, XCircle } from "lucide-react";
import clsx from "clsx";
import type { OrderAnswer, QuizQuestionResult } from "@/lib/api/models";
import { useI18n } from "@/lib/i18n";

const MAX_INDENT = 4;

export function initialOrder(n: number): OrderAnswer {
  return { order: Array.from({ length: n }, (_, i) => i), indents: Array.from({ length: n }, () => 0) };
}

export function OrderQuestion({
  items,
  code,
  value,
  onChange,
  result,
}: {
  items: string[];
  code: boolean;
  value: OrderAnswer;
  onChange: (v: OrderAnswer) => void;
  result?: QuizQuestionResult;
}) {
  const { t } = useI18n();
  const [dragFrom, setDragFrom] = useState<number | null>(null);
  const [over, setOver] = useState<number | null>(null);
  const locked = !!result;
  const indents = value.indents ?? value.order.map(() => 0);
  const rightOrder = Array.isArray(result?.answer) ? (result?.answer as number[]) : null;
  const rightIndents = result?.answer_indents ?? null;

  function move(from: number, to: number) {
    if (locked || from === to || to < 0 || to >= value.order.length) return;
    const order = [...value.order];
    const ind = [...indents];
    const [o] = order.splice(from, 1);
    const [d] = ind.splice(from, 1);
    order.splice(to, 0, o);
    ind.splice(to, 0, d);
    onChange({ order, indents: code ? ind : null });
  }

  function indent(row: number, delta: number) {
    if (locked) return;
    const ind = [...indents];
    ind[row] = Math.max(0, Math.min(MAX_INDENT, ind[row] + delta));
    onChange({ order: value.order, indents: ind });
  }

  return (
    <div>
      {!locked && <p className="mb-2 text-xs text-stone-500">{t(code ? "quiz.orderHintCode" : "quiz.orderHint")}</p>}
      <ol className="grid gap-1.5">
        {value.order.map((shown, row) => {
          const rowOk =
            rightOrder !== null && rightOrder[row] === shown && (!code || !rightIndents || rightIndents[row] === indents[row]);
          return (
            <li
              key={shown}
              draggable={!locked}
              onDragStart={(e) => {
                setDragFrom(row);
                e.dataTransfer.effectAllowed = "move";
              }}
              onDragOver={(e) => {
                if (dragFrom === null) return;
                e.preventDefault();
                setOver(row);
              }}
              onDragLeave={() => setOver((o) => (o === row ? null : o))}
              onDrop={(e) => {
                e.preventDefault();
                if (dragFrom !== null) move(dragFrom, row);
                setDragFrom(null);
                setOver(null);
              }}
              onDragEnd={() => {
                setDragFrom(null);
                setOver(null);
              }}
              className={clsx(
                "flex items-center gap-2 rounded-xl border px-2 py-1.5 text-sm transition",
                locked
                  ? rowOk
                    ? "border-emerald-300 bg-emerald-50"
                    : "border-rose-200 bg-rose-50"
                  : over === row
                    ? "border-brand-400 bg-brand-50"
                    : "border-stone-200 bg-white hover:border-brand-300",
                dragFrom === row && "opacity-50",
                !locked && "cursor-grab active:cursor-grabbing",
              )}
            >
              {locked ? (
                rowOk ? (
                  <CheckCircle2 className="h-4 w-4 shrink-0 text-emerald-600" />
                ) : (
                  <XCircle className="h-4 w-4 shrink-0 text-rose-500" />
                )
              ) : (
                <GripVertical className="h-4 w-4 shrink-0 text-stone-400" />
              )}
              <span
                className={clsx("min-w-0 flex-1 whitespace-pre-wrap break-words", code && "font-mono text-[13px]")}
                style={code ? { paddingLeft: `${indents[row] * 1.5}rem` } : undefined}
              >
                {items[shown]}
              </span>
              {!locked && (
                <span className="flex shrink-0 items-center gap-0.5">
                  {code && (
                    <>
                      <IconButton title={t("quiz.outdent")} onClick={() => indent(row, -1)} disabled={indents[row] === 0}>
                        <ChevronLeft className="h-3.5 w-3.5" />
                      </IconButton>
                      <IconButton title={t("quiz.indent")} onClick={() => indent(row, 1)} disabled={indents[row] >= MAX_INDENT}>
                        <ChevronRight className="h-3.5 w-3.5" />
                      </IconButton>
                    </>
                  )}
                  <IconButton title={t("quiz.moveUp")} onClick={() => move(row, row - 1)} disabled={row === 0}>
                    <ArrowUp className="h-3.5 w-3.5" />
                  </IconButton>
                  <IconButton
                    title={t("quiz.moveDown")}
                    onClick={() => move(row, row + 1)}
                    disabled={row === value.order.length - 1}
                  >
                    <ArrowDown className="h-3.5 w-3.5" />
                  </IconButton>
                </span>
              )}
            </li>
          );
        })}
      </ol>
      {locked && !result?.correct && rightOrder && (
        <div className="mt-2 rounded-lg bg-stone-50 px-3 py-2">
          <p className="mb-1 text-xs font-semibold text-stone-600">{t("quiz.rightOrder")}</p>
          <ol className="list-decimal space-y-0.5 pl-5 text-[13px] text-stone-700">
            {rightOrder.map((shown, row) => (
              <li key={shown} className={clsx(code && "font-mono")}>
                <span style={code && rightIndents ? { paddingLeft: `${rightIndents[row] * 1.5}rem` } : undefined}>
                  {items[shown]}
                </span>
              </li>
            ))}
          </ol>
        </div>
      )}
    </div>
  );
}

function IconButton({
  title,
  onClick,
  disabled,
  children,
}: {
  title: string;
  onClick: () => void;
  disabled?: boolean;
  children: React.ReactNode;
}) {
  return (
    <button
      type="button"
      title={title}
      aria-label={title}
      onClick={onClick}
      disabled={disabled}
      className="rounded-md p-1 text-stone-500 hover:bg-stone-100 hover:text-stone-800 disabled:opacity-30"
    >
      {children}
    </button>
  );
}
